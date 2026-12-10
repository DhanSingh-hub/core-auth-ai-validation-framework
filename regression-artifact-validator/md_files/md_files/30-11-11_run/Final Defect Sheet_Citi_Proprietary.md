# Run Set 30-11-2026: Defect Sheet (Citi Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/citi_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/citi_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-73c07592f8`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `citi_proprietary:main:20261130-222147-b781bb` (status `finalized`)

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

**Main:** [Citi_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Citi_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md>)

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
<tr>
<td align="left" valign="top">

29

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

29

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

Generated from the finalized batch(es) `citi_proprietary@20261130-222147-b781bb`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-024669 → TD-TC-024669.step1.purchase.json, TD-TC-024669.step2.reversal.json<br>TC-024670 → TD-TC-024670.step1.purchase.json, TD-TC-024670.step2.reversal.json<br>TC-024671 → TD-TC-024671.step1.purchase.json, TD-TC-024671.step2.timeout-reversal.json<br>TC-024672 → TD-TC-024672.step1.purchase.json, TD-TC-024672.step2.timeout-reversal.json<br>TC-024677 → TD-TC-024677.step1.purchase.json, TD-TC-024677.step2.reversal.json<br>TC-024678 → TD-TC-024678.step1.purchase.json, TD-TC-024678.step2.timeout-reversal.json<br>TC-024679 → TD-TC-024679.step1.purchase.json, TD-TC-024679.step2.timeout-reversal.json, TD-TC-024679.step3.timeout-reversal.json<br>TC-024680 → TD-TC-024680.step1.purchase.json, TD-TC-024680.step2.timeout-reversal.json<br>TC-024681 → TD-TC-024681.step1.purchase.json, TD-TC-024681.step2.timeout-reversal.json<br>TC-024682 → TD-TC-024682.step1.purchase.json, TD-TC-024682.step2.timeout-reversal.json<br>TC-024683 → TD-TC-024683.step1.purchase.json, TD-TC-024683.step2.timeout-reversal.json, TD-TC-024683.step3.timeout-reversal.json, TD-TC-024683.step4.timeout-reversal.json<br>TC-024684 → TD-TC-024684.step1.purchase.json, TD-TC-024684.step2.reversal.json, TD-TC-024684.step3.totals.json<br>TC-024699 → TD-TC-024699.step1.purchase.json, TD-TC-024699.step2.reversal.json<br>TC-024700 → TD-TC-024700.step1.purchase.json, TD-TC-024700.step2.reversal.json<br>TC-024701 → TD-TC-024701.step1.purchase.json, TD-TC-024701.step2.timeout-reversal.json<br>TC-024702 → TD-TC-024702.step1.purchase.json, TD-TC-024702.step2.timeout-reversal.json<br>TC-024707 → TD-TC-024707.step1.purchase.json, TD-TC-024707.step2.reversal.json<br>TC-024708 → TD-TC-024708.step1.purchase.json, TD-TC-024708.step2.timeout-reversal.json<br>TC-024709 → TD-TC-024709.step1.purchase.json, TD-TC-024709.step2.timeout-reversal.json, TD-TC-024709.step3.timeout-reversal.json<br>TC-024710 → TD-TC-024710.step1.purchase.json, TD-TC-024710.step2.timeout-reversal.json<br>TC-024711 → TD-TC-024711.step1.purchase.json, TD-TC-024711.step2.timeout-reversal.json<br>TC-024712 → TD-TC-024712.step1.purchase.json, TD-TC-024712.step2.timeout-reversal.json<br>TC-024713 → TD-TC-024713.step1.purchase.json, TD-TC-024713.step2.timeout-reversal.json, TD-TC-024713.step3.timeout-reversal.json, TD-TC-024713.step4.timeout-reversal.json<br>TC-024714 → TD-TC-024714.step1.purchase.json, TD-TC-024714.step2.reversal.json, TD-TC-024714.step3.totals.json<br>TC-024729 → TD-TC-024729.step1.purchase.json, TD-TC-024729.step2.reversal.json<br>TC-024730 → TD-TC-024730.step1.purchase.json, TD-TC-024730.step2.reversal.json<br>TC-024731 → TD-TC-024731.step1.purchase.json, TD-TC-024731.step2.timeout-reversal.json<br>TC-024732 → TD-TC-024732.step1.purchase.json, TD-TC-024732.step2.timeout-reversal.json<br>TC-024735 → TD-TC-024735.step1.purchase.json, TD-TC-024735.step2.reversal.json<br>TC-024736 → TD-TC-024736.step1.purchase.json, TD-TC-024736.step2.timeout-reversal.json<br>TC-024737 → TD-TC-024737.step1.purchase.json, TD-TC-024737.step2.timeout-reversal.json, TD-TC-024737.step3.timeout-reversal.json<br>TC-024738 → TD-TC-024738.step1.purchase.json, TD-TC-024738.step2.timeout-reversal.json<br>TC-024739 → TD-TC-024739.step1.purchase.json, TD-TC-024739.step2.timeout-reversal.json<br>TC-024740 → TD-TC-024740.step1.purchase.json, TD-TC-024740.step2.timeout-reversal.json<br>TC-024741 → TD-TC-024741.step1.purchase.json, TD-TC-024741.step2.timeout-reversal.json, TD-TC-024741.step3.timeout-reversal.json, TD-TC-024741.step4.timeout-reversal.json<br>TC-024742 → TD-TC-024742.step1.purchase.json, TD-TC-024742.step2.reversal.json, TD-TC-024742.step3.totals.json<br>TC-024779 → TD-TC-024779.step1.moto-purchase.json, TD-TC-024779.step2.moto-reversal.json<br>TC-024781 → TD-TC-024781.step1.moto-purchase.json, TD-TC-024781.step2.moto-reversal.json<br>TC-024782 → TD-TC-024782.step1.moto-purchase.json, TD-TC-024782.step2.moto-reversal.json<br>TC-024783 → TD-TC-024783.step1.moto-purchase.json, TD-TC-024783.step2.timeout-reversal.json<br>TC-024784 → TD-TC-024784.step1.moto-purchase.json, TD-TC-024784.step2.timeout-reversal.json<br>TC-024786 → TD-TC-024786.step1.moto-purchase.json, TD-TC-024786.step2.moto-reversal.json<br>TC-024787 → TD-TC-024787.step1.moto-purchase.json, TD-TC-024787.step2.timeout-reversal.json<br>TC-024788 → TD-TC-024788.step1.moto-purchase.json, TD-TC-024788.step2.moto-reversal.json, TD-TC-024788.step3.moto-reversal.json<br>TC-024789 → TD-TC-024789.step1.moto-purchase.json, TD-TC-024789.step2.timeout-reversal.json, TD-TC-024789.step3.timeout-reversal.json<br>TC-024790 → TD-TC-024790.step1.moto-purchase.json, TD-TC-024790.step2.timeout-reversal.json<br>TC-024791 → TD-TC-024791.step1.moto-purchase.json, TD-TC-024791.step2.moto-reversal.json, TD-TC-024791.step3.totals.json<br>TC-024796 → TD-TC-024796.step1.moto-purchase.json, TD-TC-024796.step2.moto-reversal.json<br>TC-024797 → TD-TC-024797.step1.moto-purchase.json, TD-TC-024797.step2.moto-reversal.json<br>TC-024798 → TD-TC-024798.step1.moto-purchase.json, TD-TC-024798.step2.timeout-reversal.json<br>TC-024799 → TD-TC-024799.step1.moto-purchase.json, TD-TC-024799.step2.timeout-reversal.json<br>TC-024801 → TD-TC-024801.step1.moto-purchase.json, TD-TC-024801.step2.moto-reversal.json<br>TC-024802 → TD-TC-024802.step1.moto-purchase.json, TD-TC-024802.step2.timeout-reversal.json<br>TC-024803 → TD-TC-024803.step1.moto-purchase.json, TD-TC-024803.step2.moto-reversal.json, TD-TC-024803.step3.moto-reversal.json<br>TC-024804 → TD-TC-024804.step1.moto-purchase.json, TD-TC-024804.step2.timeout-reversal.json, TD-TC-024804.step3.timeout-reversal.json<br>TC-024805 → TD-TC-024805.step1.moto-purchase.json, TD-TC-024805.step2.timeout-reversal.json<br>TC-024806 → TD-TC-024806.step1.moto-purchase.json, TD-TC-024806.step2.moto-reversal.json, TD-TC-024806.step3.totals.json<br>TC-024840 → TD-TC-024840.step1.auth-only.json, TD-TC-024840.step2.completion.json, TD-TC-024840.step3.reversal.json<br>TC-024841 → TD-TC-024841.step1.auth-only.json, TD-TC-024841.step2.completion.json, TD-TC-024841.step3.timeout-reversal.json<br>TC-024853 → TD-TC-024853.step1.auth-only.json, TD-TC-024853.step2.completion.json, TD-TC-024853.step3.reversal.json<br>TC-024854 → TD-TC-024854.step1.auth-only.json, TD-TC-024854.step2.completion.json, TD-TC-024854.step3.timeout-reversal.json<br>TC-024866 → TD-TC-024866.step1.auth-only.json, TD-TC-024866.step2.completion.json, TD-TC-024866.step3.reversal.json<br>TC-024867 → TD-TC-024867.step1.auth-only.json, TD-TC-024867.step2.completion.json, TD-TC-024867.step3.timeout-reversal.json<br>TC-024928 → TD-TC-024928.step1.return.json, TD-TC-024928.step2.void-return.json<br>TC-024929 → TD-TC-024929.step1.return.json, TD-TC-024929.step2.void-return.json<br>TC-024930 → TD-TC-024930.step1.return.json, TD-TC-024930.step2.void-return.json<br>TC-024931 → TD-TC-024931.step1.return.json, TD-TC-024931.step2.void-return.json, TD-TC-024931.step3.void-return.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024937 → TD-TC-024937.step1.return.json, TD-TC-024937.step2.void-return.json<br>TC-024938 → TD-TC-024938.step1.return.json, TD-TC-024938.step2.void-return.json<br>TC-024939 → TD-TC-024939.step1.return.json, TD-TC-024939.step2.void-return.json<br>TC-024940 → TD-TC-024940.step1.return.json, TD-TC-024940.step2.void-return.json, TD-TC-024940.step3.void-return.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024946 → TD-TC-024946.step1.return.json, TD-TC-024946.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024948 → TD-TC-024948.step1.return.json, TD-TC-024948.step2.void-return.json<br>TC-024949 → TD-TC-024949.step1.return.json, TD-TC-024949.step2.void-return.json, TD-TC-024949.step3.void-return.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024997 → TD-TC-024997.step1.purchase.json, TD-TC-024997.step2.reversal.json, TD-TC-024997.step3.reversal.json<br>TC-025000 → TD-TC-025000.step1.purchase.json, TD-TC-025000.step2.reversal.json, TD-TC-025000.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-024669.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3207 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024669** (BR30_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024669.step1.purchase.json`, `TD-TC-024669.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024669.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560943096470838`**<br>• **Card Discretionary Block Data** = **`0732`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024669.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560943096470838`**<br>• **Card Discretionary Block Data** = **`0732`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`5Y5MAS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-024669.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0732` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3207 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-024669.step2.reversal.json line 15](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-024818 → TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json<br>TC-024819 → TD-TC-024819.step1.auth-only.json, TD-TC-024819.step2.totals.json<br>TC-024831 → TD-TC-024831.step1.auth-only.json, TD-TC-024831.step2.completion.json, TD-TC-024831.step3.totals.json<br>TC-024832 → TD-TC-024832.step1.auth-only.json, TD-TC-024832.step2.totals.json<br>TC-024844 → TD-TC-024844.step1.auth-only.json, TD-TC-024844.step2.completion.json, TD-TC-024844.step3.totals.json<br>TC-024845 → TD-TC-024845.step1.auth-only.json, TD-TC-024845.step2.totals.json<br>TC-024857 → TD-TC-024857.step1.auth-only.json, TD-TC-024857.step2.completion.json, TD-TC-024857.step3.totals.json<br>TC-024858 → TD-TC-024858.step1.auth-only.json, TD-TC-024858.step2.totals.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024871 → TD-TC-024871.step1.auth-only.json, TD-TC-024871.step2.totals.json<br>TC-024882 → TD-TC-024882.step1.auth-only.json, TD-TC-024882.step2.completion.json, TD-TC-024882.step3.totals.json<br>TC-024883 → TD-TC-024883.step1.auth-only.json, TD-TC-024883.step2.totals.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024892 → TD-TC-024892.step1.moto-auth-only.json, TD-TC-024892.step2.totals.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024905 → TD-TC-024905.step1.moto-auth-only.json, TD-TC-024905.step2.totals.json<br>TC-024914 → TD-TC-024914.step1.return.json, TD-TC-024914.step2.void-return.json, TD-TC-024914.step3.totals.json<br>TC-024923 → TD-TC-024923.step1.return.json, TD-TC-024923.step2.void-return.json, TD-TC-024923.step3.totals.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024958 → TD-TC-024958.step1.return.json, TD-TC-024958.step2.void-return.json, TD-TC-024958.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024818** (BR30_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024818.step1.auth-only.json`, `TD-TC-024818.step2.completion.json`, `TD-TC-024818.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024818.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5560892423770610`**<br>• **Card Discretionary Block Data** = **`29091013557543770710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`248181`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024818.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560892423770610`**<br>• **Card Discretionary Block Data** = **`2909`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`248181`**<br>• **Approval Number** = **`20AU57`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-024818.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`6M2JU8X7`**<br>• **Software Version** = **`VZ560AK3`**<br>• **Firmware Version** = **`UJ6UK6Z3`**<br>• **Sequence Number** = **`248182`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-024818.step3.totals.json line 5](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-024608 → TD-TC-024608.step1.purchase.json, TD-TC-024608.step2.reversal.json<br>TC-024609 → TD-TC-024609.step1.purchase.json, TD-TC-024609.step2.timeout-reversal.json<br>TC-024610 → TD-TC-024610.step1.purchase.json, TD-TC-024610.step2.timeout-reversal.json<br>TC-024617 → TD-TC-024617.step1.purchase.json, TD-TC-024617.step2.timeout-reversal.json, TD-TC-024617.step3.timeout-reversal.json<br>TC-024618 → TD-TC-024618.step1.purchase.json, TD-TC-024618.step2.timeout-reversal.json<br>TC-024628 → TD-TC-024628.json<br>TC-024639 → TD-TC-024639.step1.purchase.json, TD-TC-024639.step2.reversal.json<br>TC-024640 → TD-TC-024640.step1.purchase.json, TD-TC-024640.step2.reversal.json<br>TC-024641 → TD-TC-024641.step1.purchase.json, TD-TC-024641.step2.timeout-reversal.json<br>TC-024642 → TD-TC-024642.step1.purchase.json, TD-TC-024642.step2.timeout-reversal.json<br>TC-024649 → TD-TC-024649.step1.purchase.json, TD-TC-024649.step2.timeout-reversal.json, TD-TC-024649.step3.timeout-reversal.json<br>TC-024650 → TD-TC-024650.step1.purchase.json, TD-TC-024650.step2.timeout-reversal.json<br>TC-024669 → TD-TC-024669.step1.purchase.json, TD-TC-024669.step2.reversal.json<br>TC-024670 → TD-TC-024670.step1.purchase.json, TD-TC-024670.step2.reversal.json<br>TC-024671 → TD-TC-024671.step1.purchase.json, TD-TC-024671.step2.timeout-reversal.json<br>TC-024672 → TD-TC-024672.step1.purchase.json, TD-TC-024672.step2.timeout-reversal.json<br>TC-024679 → TD-TC-024679.step1.purchase.json, TD-TC-024679.step2.timeout-reversal.json, TD-TC-024679.step3.timeout-reversal.json<br>TC-024680 → TD-TC-024680.step1.purchase.json, TD-TC-024680.step2.timeout-reversal.json<br>TC-024699 → TD-TC-024699.step1.purchase.json, TD-TC-024699.step2.reversal.json<br>TC-024700 → TD-TC-024700.step1.purchase.json, TD-TC-024700.step2.reversal.json<br>TC-024701 → TD-TC-024701.step1.purchase.json, TD-TC-024701.step2.timeout-reversal.json<br>TC-024702 → TD-TC-024702.step1.purchase.json, TD-TC-024702.step2.timeout-reversal.json<br>TC-024709 → TD-TC-024709.step1.purchase.json, TD-TC-024709.step2.timeout-reversal.json, TD-TC-024709.step3.timeout-reversal.json<br>TC-024710 → TD-TC-024710.step1.purchase.json, TD-TC-024710.step2.timeout-reversal.json<br>TC-024729 → TD-TC-024729.step1.purchase.json, TD-TC-024729.step2.reversal.json<br>TC-024730 → TD-TC-024730.step1.purchase.json, TD-TC-024730.step2.reversal.json<br>TC-024731 → TD-TC-024731.step1.purchase.json, TD-TC-024731.step2.timeout-reversal.json<br>TC-024732 → TD-TC-024732.step1.purchase.json, TD-TC-024732.step2.timeout-reversal.json<br>TC-024737 → TD-TC-024737.step1.purchase.json, TD-TC-024737.step2.timeout-reversal.json, TD-TC-024737.step3.timeout-reversal.json<br>TC-024738 → TD-TC-024738.step1.purchase.json, TD-TC-024738.step2.timeout-reversal.json<br>TC-024759 → TD-TC-024759.step1.purchase.json, TD-TC-024759.step2.reversal.json<br>TC-024760 → TD-TC-024760.step1.purchase.json, TD-TC-024760.step2.reversal.json<br>TC-024761 → TD-TC-024761.step1.purchase.json, TD-TC-024761.step2.timeout-reversal.json<br>TC-024762 → TD-TC-024762.step1.purchase.json, TD-TC-024762.step2.timeout-reversal.json<br>TC-024769 → TD-TC-024769.step1.purchase.json, TD-TC-024769.step2.timeout-reversal.json, TD-TC-024769.step3.timeout-reversal.json<br>TC-024770 → TD-TC-024770.step1.purchase.json, TD-TC-024770.step2.timeout-reversal.json<br>TC-024781 → TD-TC-024781.step1.moto-purchase.json, TD-TC-024781.step2.moto-reversal.json<br>TC-024782 → TD-TC-024782.step1.moto-purchase.json, TD-TC-024782.step2.moto-reversal.json<br>TC-024783 → TD-TC-024783.step1.moto-purchase.json, TD-TC-024783.step2.timeout-reversal.json<br>TC-024784 → TD-TC-024784.step1.moto-purchase.json, TD-TC-024784.step2.timeout-reversal.json<br>TC-024788 → TD-TC-024788.step1.moto-purchase.json, TD-TC-024788.step2.moto-reversal.json, TD-TC-024788.step3.moto-reversal.json<br>TC-024789 → TD-TC-024789.step1.moto-purchase.json, TD-TC-024789.step2.timeout-reversal.json, TD-TC-024789.step3.timeout-reversal.json<br>TC-024796 → TD-TC-024796.step1.moto-purchase.json, TD-TC-024796.step2.moto-reversal.json<br>TC-024797 → TD-TC-024797.step1.moto-purchase.json, TD-TC-024797.step2.moto-reversal.json<br>TC-024798 → TD-TC-024798.step1.moto-purchase.json, TD-TC-024798.step2.timeout-reversal.json<br>TC-024799 → TD-TC-024799.step1.moto-purchase.json, TD-TC-024799.step2.timeout-reversal.json<br>TC-024803 → TD-TC-024803.step1.moto-purchase.json, TD-TC-024803.step2.moto-reversal.json, TD-TC-024803.step3.moto-reversal.json<br>TC-024804 → TD-TC-024804.step1.moto-purchase.json, TD-TC-024804.step2.timeout-reversal.json, TD-TC-024804.step3.timeout-reversal.json<br>TC-024811 → TD-TC-024811.step1.auth-only.json, TD-TC-024811.step2.completion.json<br>TC-024812 → TD-TC-024812.step1.auth-only.json, TD-TC-024812.step2.completion.json<br>TC-024821 → TD-TC-024821.step1.auth-only.json, TD-TC-024821.step2.completion.json<br>TC-024824 → TD-TC-024824.step1.auth-only.json, TD-TC-024824.step2.completion.json<br>TC-024825 → TD-TC-024825.step1.auth-only.json, TD-TC-024825.step2.completion.json<br>TC-024834 → TD-TC-024834.step1.auth-only.json, TD-TC-024834.step2.completion.json<br>TC-024837 → TD-TC-024837.step1.auth-only.json, TD-TC-024837.step2.completion.json<br>TC-024838 → TD-TC-024838.step1.auth-only.json, TD-TC-024838.step2.completion.json<br>TC-024847 → TD-TC-024847.step1.auth-only.json, TD-TC-024847.step2.completion.json<br>TC-024850 → TD-TC-024850.step1.auth-only.json, TD-TC-024850.step2.completion.json<br>TC-024851 → TD-TC-024851.step1.auth-only.json, TD-TC-024851.step2.completion.json<br>TC-024860 → TD-TC-024860.step1.auth-only.json, TD-TC-024860.step2.completion.json<br>TC-024863 → TD-TC-024863.step1.auth-only.json, TD-TC-024863.step2.completion.json<br>TC-024864 → TD-TC-024864.step1.auth-only.json, TD-TC-024864.step2.completion.json<br>TC-024872 → TD-TC-024872.step1.auth-only.json, TD-TC-024872.step2.completion.json<br>TC-024875 → TD-TC-024875.step1.auth-only.json, TD-TC-024875.step2.completion.json<br>TC-024876 → TD-TC-024876.step1.auth-only.json, TD-TC-024876.step2.completion.json<br>TC-024885 → TD-TC-024885.step1.auth-only.json, TD-TC-024885.step2.completion.json<br>TC-024888 → TD-TC-024888.step1.moto-auth-only.json, TD-TC-024888.step2.completion.json<br>TC-024889 → TD-TC-024889.step1.moto-auth-only.json, TD-TC-024889.step2.completion.json<br>TC-024894 → TD-TC-024894.step1.moto-auth-only.json, TD-TC-024894.step2.completion.json<br>TC-024896 → TD-TC-024896.json<br>TC-024897 → TD-TC-024897.json<br>TC-024898 → TD-TC-024898.json<br>TC-024899 → TD-TC-024899.json<br>TC-024901 → TD-TC-024901.step1.moto-auth-only.json, TD-TC-024901.step2.completion.json<br>TC-024902 → TD-TC-024902.step1.moto-auth-only.json, TD-TC-024902.step2.completion.json<br>TC-024906 → TD-TC-024906.step1.moto-auth-only.json, TD-TC-024906.step2.completion.json<br>TC-024910 → TD-TC-024910.step1.return.json, TD-TC-024910.step2.void-return.json<br>TC-024911 → TD-TC-024911.step1.return.json, TD-TC-024911.step2.void-return.json<br>TC-024913 → TD-TC-024913.step1.return.json, TD-TC-024913.step2.void-return.json, TD-TC-024913.step3.void-return.json<br>TC-024919 → TD-TC-024919.step1.return.json, TD-TC-024919.step2.void-return.json<br>TC-024920 → TD-TC-024920.step1.return.json, TD-TC-024920.step2.void-return.json<br>TC-024922 → TD-TC-024922.step1.return.json, TD-TC-024922.step2.void-return.json, TD-TC-024922.step3.void-return.json<br>TC-024928 → TD-TC-024928.step1.return.json, TD-TC-024928.step2.void-return.json<br>TC-024929 → TD-TC-024929.step1.return.json, TD-TC-024929.step2.void-return.json<br>TC-024931 → TD-TC-024931.step1.return.json, TD-TC-024931.step2.void-return.json, TD-TC-024931.step3.void-return.json<br>TC-024937 → TD-TC-024937.step1.return.json, TD-TC-024937.step2.void-return.json<br>TC-024938 → TD-TC-024938.step1.return.json, TD-TC-024938.step2.void-return.json<br>TC-024940 → TD-TC-024940.step1.return.json, TD-TC-024940.step2.void-return.json, TD-TC-024940.step3.void-return.json<br>TC-024946 → TD-TC-024946.step1.return.json, TD-TC-024946.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024949 → TD-TC-024949.step1.return.json, TD-TC-024949.step2.void-return.json, TD-TC-024949.step3.void-return.json<br>TC-024954 → TD-TC-024954.step1.return.json, TD-TC-024954.step2.void-return.json<br>TC-024955 → TD-TC-024955.step1.return.json, TD-TC-024955.step2.void-return.json<br>TC-024957 → TD-TC-024957.step1.return.json, TD-TC-024957.step2.void-return.json, TD-TC-024957.step3.void-return.json<br>TC-024991 → TD-TC-024991.step1.purchase.json, TD-TC-024991.step2.reversal.json, TD-TC-024991.step3.reversal.json<br>TC-024994 → TD-TC-024994.step1.purchase.json, TD-TC-024994.step2.reversal.json, TD-TC-024994.step3.reversal.json<br>TC-024997 → TD-TC-024997.step1.purchase.json, TD-TC-024997.step2.reversal.json, TD-TC-024997.step3.reversal.json<br>TC-025000 → TD-TC-025000.step1.purchase.json, TD-TC-025000.step2.reversal.json, TD-TC-025000.step3.reversal.json<br>TC-025003 → TD-TC-025003.step1.purchase.json, TD-TC-025003.step2.reversal.json, TD-TC-025003.step3.reversal.json<br>TC-025020 → TD-TC-025020.json<br>TC-025021 → TD-TC-025021.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-024607.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024608** (BR30_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024608.step1.purchase.json`, `TD-TC-024608.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024608.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5560870129359706`**<br>• **Card Discretionary Block Data** = **`32081019754096187910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024608.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560870129359706`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246081`**<br>• **Approval Number** = **`3PJN0D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-024608.step1.purchase.json line 10](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-024729 → TD-TC-024729.step1.purchase.json, TD-TC-024729.step2.reversal.json<br>TC-024730 → TD-TC-024730.step1.purchase.json, TD-TC-024730.step2.reversal.json<br>TC-024731 → TD-TC-024731.step1.purchase.json, TD-TC-024731.step2.timeout-reversal.json<br>TC-024732 → TD-TC-024732.step1.purchase.json, TD-TC-024732.step2.timeout-reversal.json<br>TC-024737 → TD-TC-024737.step1.purchase.json, TD-TC-024737.step2.timeout-reversal.json, TD-TC-024737.step3.timeout-reversal.json<br>TC-024738 → TD-TC-024738.step1.purchase.json, TD-TC-024738.step2.timeout-reversal.json<br>TC-024796 → TD-TC-024796.step1.moto-purchase.json, TD-TC-024796.step2.moto-reversal.json<br>TC-024797 → TD-TC-024797.step1.moto-purchase.json, TD-TC-024797.step2.moto-reversal.json<br>TC-024798 → TD-TC-024798.step1.moto-purchase.json, TD-TC-024798.step2.timeout-reversal.json<br>TC-024799 → TD-TC-024799.step1.moto-purchase.json, TD-TC-024799.step2.timeout-reversal.json<br>TC-024803 → TD-TC-024803.step1.moto-purchase.json, TD-TC-024803.step2.moto-reversal.json, TD-TC-024803.step3.moto-reversal.json<br>TC-024804 → TD-TC-024804.step1.moto-purchase.json, TD-TC-024804.step2.timeout-reversal.json, TD-TC-024804.step3.timeout-reversal.json<br>TC-024863 → TD-TC-024863.step1.auth-only.json, TD-TC-024863.step2.completion.json<br>TC-024864 → TD-TC-024864.step1.auth-only.json, TD-TC-024864.step2.completion.json<br>TC-024872 → TD-TC-024872.step1.auth-only.json, TD-TC-024872.step2.completion.json<br>TC-024901 → TD-TC-024901.step1.moto-auth-only.json, TD-TC-024901.step2.completion.json<br>TC-024902 → TD-TC-024902.step1.moto-auth-only.json, TD-TC-024902.step2.completion.json<br>TC-024906 → TD-TC-024906.step1.moto-auth-only.json, TD-TC-024906.step2.completion.json<br>TC-024946 → TD-TC-024946.step1.return.json, TD-TC-024946.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024949 → TD-TC-024949.step1.return.json, TD-TC-024949.step2.void-return.json, TD-TC-024949.step3.void-return.json<br>TC-025020 → TD-TC-025020.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024729** (BR30_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024729.step1.purchase.json`, `TD-TC-024729.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024729.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567958429928560`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`247291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-024729.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567958429928560`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`5CXKD5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-024729.step1.purchase.json line 27](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025020 → TD-TC-025020.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025020** (BR30_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-025020.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5533190472821200`**<br>• **Card Discretionary Block Data** = **`0430`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-025020.json line 27](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-025020.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025022 → TD-TC-025022.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025022** (BR30_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-025022.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5533051587532522`**<br>• **Card Discretionary Block Data** = **`32051012612993885310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-025022.json line 24](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-025022.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-024597 → TD-TC-024597.json<br>TC-024598 → TD-TC-024598.json<br>TC-024599 → TD-TC-024599.json<br>TC-024600 → TD-TC-024600.json<br>TC-024601 → TD-TC-024601.json<br>TC-024603 → TD-TC-024603.json<br>TC-024604 → TD-TC-024604.json<br>TC-024605 → TD-TC-024605.json<br>TC-024606 → TD-TC-024606.json<br>TC-024611 → TD-TC-024611.json<br>TC-024613 → TD-TC-024613.json<br>TC-024614 → TD-TC-024614.json<br>TC-024615 → TD-TC-024615.step1.purchase.json, TD-TC-024615.step2.reversal.json<br>TC-024616 → TD-TC-024616.step1.purchase.json, TD-TC-024616.step2.timeout-reversal.json<br>TC-024619 → TD-TC-024619.step1.purchase.json, TD-TC-024619.step2.timeout-reversal.json<br>TC-024620 → TD-TC-024620.step1.purchase.json, TD-TC-024620.step2.timeout-reversal.json<br>TC-024621 → TD-TC-024621.step1.purchase.json, TD-TC-024621.step2.timeout-reversal.json, TD-TC-024621.step3.timeout-reversal.json, TD-TC-024621.step4.timeout-reversal.json<br>TC-024622 → TD-TC-024622.step1.purchase.json, TD-TC-024622.step2.reversal.json, TD-TC-024622.step3.totals.json<br>TC-024623 → TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json<br>TC-024624 → TD-TC-024624.json<br>TC-024625 → TD-TC-024625.json<br>TC-024627 → TD-TC-024627.json<br>TC-024629 → TD-TC-024629.json<br>TC-024630 → TD-TC-024630.json<br>TC-024631 → TD-TC-024631.json<br>TC-024632 → TD-TC-024632.json<br>TC-024633 → TD-TC-024633.json<br>TC-024635 → TD-TC-024635.json<br>TC-024636 → TD-TC-024636.json<br>TC-024637 → TD-TC-024637.json<br>TC-024638 → TD-TC-024638.json<br>TC-024643 → TD-TC-024643.json<br>TC-024645 → TD-TC-024645.json<br>TC-024646 → TD-TC-024646.json<br>TC-024647 → TD-TC-024647.step1.purchase.json, TD-TC-024647.step2.reversal.json<br>TC-024648 → TD-TC-024648.step1.purchase.json, TD-TC-024648.step2.timeout-reversal.json<br>TC-024651 → TD-TC-024651.step1.purchase.json, TD-TC-024651.step2.timeout-reversal.json<br>TC-024652 → TD-TC-024652.step1.purchase.json, TD-TC-024652.step2.timeout-reversal.json<br>TC-024653 → TD-TC-024653.step1.purchase.json, TD-TC-024653.step2.timeout-reversal.json, TD-TC-024653.step3.timeout-reversal.json, TD-TC-024653.step4.timeout-reversal.json<br>TC-024654 → TD-TC-024654.step1.purchase.json, TD-TC-024654.step2.reversal.json, TD-TC-024654.step3.totals.json<br>TC-024655 → TD-TC-024655.step1.purchase.json, TD-TC-024655.step2.totals.json<br>TC-024656 → TD-TC-024656.json<br>TC-024657 → TD-TC-024657.json<br>TC-024659 → TD-TC-024659.json<br>TC-024660 → TD-TC-024660.json<br>TC-024661 → TD-TC-024661.json<br>TC-024662 → TD-TC-024662.json<br>TC-024663 → TD-TC-024663.json<br>TC-024665 → TD-TC-024665.json<br>TC-024666 → TD-TC-024666.json<br>TC-024667 → TD-TC-024667.json<br>TC-024668 → TD-TC-024668.json<br>TC-024673 → TD-TC-024673.json<br>TC-024675 → TD-TC-024675.json<br>TC-024676 → TD-TC-024676.json<br>TC-024677 → TD-TC-024677.step1.purchase.json, TD-TC-024677.step2.reversal.json<br>TC-024678 → TD-TC-024678.step1.purchase.json, TD-TC-024678.step2.timeout-reversal.json<br>TC-024681 → TD-TC-024681.step1.purchase.json, TD-TC-024681.step2.timeout-reversal.json<br>TC-024682 → TD-TC-024682.step1.purchase.json, TD-TC-024682.step2.timeout-reversal.json<br>TC-024683 → TD-TC-024683.step1.purchase.json, TD-TC-024683.step2.timeout-reversal.json, TD-TC-024683.step3.timeout-reversal.json, TD-TC-024683.step4.timeout-reversal.json<br>TC-024684 → TD-TC-024684.step1.purchase.json, TD-TC-024684.step2.reversal.json, TD-TC-024684.step3.totals.json<br>TC-024685 → TD-TC-024685.step1.purchase.json, TD-TC-024685.step2.totals.json<br>TC-024686 → TD-TC-024686.json<br>TC-024687 → TD-TC-024687.json<br>TC-024689 → TD-TC-024689.json<br>TC-024690 → TD-TC-024690.json<br>TC-024691 → TD-TC-024691.json<br>TC-024692 → TD-TC-024692.json<br>TC-024693 → TD-TC-024693.json<br>TC-024695 → TD-TC-024695.json<br>TC-024696 → TD-TC-024696.json<br>TC-024697 → TD-TC-024697.json<br>TC-024698 → TD-TC-024698.json<br>TC-024703 → TD-TC-024703.json<br>TC-024705 → TD-TC-024705.json<br>TC-024706 → TD-TC-024706.json<br>TC-024707 → TD-TC-024707.step1.purchase.json, TD-TC-024707.step2.reversal.json<br>TC-024708 → TD-TC-024708.step1.purchase.json, TD-TC-024708.step2.timeout-reversal.json<br>TC-024711 → TD-TC-024711.step1.purchase.json, TD-TC-024711.step2.timeout-reversal.json<br>TC-024712 → TD-TC-024712.step1.purchase.json, TD-TC-024712.step2.timeout-reversal.json<br>TC-024713 → TD-TC-024713.step1.purchase.json, TD-TC-024713.step2.timeout-reversal.json, TD-TC-024713.step3.timeout-reversal.json, TD-TC-024713.step4.timeout-reversal.json<br>TC-024714 → TD-TC-024714.step1.purchase.json, TD-TC-024714.step2.reversal.json, TD-TC-024714.step3.totals.json<br>TC-024715 → TD-TC-024715.step1.purchase.json, TD-TC-024715.step2.totals.json<br>TC-024716 → TD-TC-024716.json<br>TC-024717 → TD-TC-024717.json<br>TC-024719 → TD-TC-024719.json<br>TC-024720 → TD-TC-024720.json<br>TC-024721 → TD-TC-024721.json<br>TC-024722 → TD-TC-024722.json<br>TC-024723 → TD-TC-024723.json<br>TC-024725 → TD-TC-024725.json<br>TC-024726 → TD-TC-024726.json<br>TC-024727 → TD-TC-024727.json<br>TC-024728 → TD-TC-024728.json<br>TC-024733 → TD-TC-024733.json<br>TC-024734 → TD-TC-024734.json<br>TC-024735 → TD-TC-024735.step1.purchase.json, TD-TC-024735.step2.reversal.json<br>TC-024736 → TD-TC-024736.step1.purchase.json, TD-TC-024736.step2.timeout-reversal.json<br>TC-024739 → TD-TC-024739.step1.purchase.json, TD-TC-024739.step2.timeout-reversal.json<br>TC-024740 → TD-TC-024740.step1.purchase.json, TD-TC-024740.step2.timeout-reversal.json<br>TC-024741 → TD-TC-024741.step1.purchase.json, TD-TC-024741.step2.timeout-reversal.json, TD-TC-024741.step3.timeout-reversal.json, TD-TC-024741.step4.timeout-reversal.json<br>TC-024742 → TD-TC-024742.step1.purchase.json, TD-TC-024742.step2.reversal.json, TD-TC-024742.step3.totals.json<br>TC-024743 → TD-TC-024743.step1.purchase.json, TD-TC-024743.step2.totals.json<br>TC-024744 → TD-TC-024744.json<br>TC-024745 → TD-TC-024745.json<br>TC-024748 → TD-TC-024748.json<br>TC-024749 → TD-TC-024749.json<br>TC-024750 → TD-TC-024750.json<br>TC-024751 → TD-TC-024751.json<br>TC-024752 → TD-TC-024752.json<br>TC-024753 → TD-TC-024753.json<br>TC-024755 → TD-TC-024755.json<br>TC-024756 → TD-TC-024756.json<br>TC-024757 → TD-TC-024757.json<br>TC-024758 → TD-TC-024758.json<br>TC-024763 → TD-TC-024763.json<br>TC-024765 → TD-TC-024765.json<br>TC-024766 → TD-TC-024766.json<br>TC-024767 → TD-TC-024767.step1.purchase.json, TD-TC-024767.step2.reversal.json<br>TC-024768 → TD-TC-024768.step1.purchase.json, TD-TC-024768.step2.timeout-reversal.json<br>TC-024771 → TD-TC-024771.step1.purchase.json, TD-TC-024771.step2.timeout-reversal.json<br>TC-024772 → TD-TC-024772.step1.purchase.json, TD-TC-024772.step2.timeout-reversal.json<br>TC-024773 → TD-TC-024773.step1.purchase.json, TD-TC-024773.step2.timeout-reversal.json, TD-TC-024773.step3.timeout-reversal.json, TD-TC-024773.step4.timeout-reversal.json<br>TC-024774 → TD-TC-024774.step1.purchase.json, TD-TC-024774.step2.reversal.json, TD-TC-024774.step3.totals.json<br>TC-024775 → TD-TC-024775.step1.purchase.json, TD-TC-024775.step2.totals.json<br>TC-024776 → TD-TC-024776.json<br>TC-024777 → TD-TC-024777.json<br>TC-024779 → TD-TC-024779.step1.moto-purchase.json, TD-TC-024779.step2.moto-reversal.json<br>TC-024780 → TD-TC-024780.json<br>TC-024785 → TD-TC-024785.json<br>TC-024786 → TD-TC-024786.step1.moto-purchase.json, TD-TC-024786.step2.moto-reversal.json<br>TC-024787 → TD-TC-024787.step1.moto-purchase.json, TD-TC-024787.step2.timeout-reversal.json<br>TC-024790 → TD-TC-024790.step1.moto-purchase.json, TD-TC-024790.step2.timeout-reversal.json<br>TC-024791 → TD-TC-024791.step1.moto-purchase.json, TD-TC-024791.step2.moto-reversal.json, TD-TC-024791.step3.totals.json<br>TC-024792 → TD-TC-024792.step1.moto-purchase.json, TD-TC-024792.step2.totals.json<br>TC-024795 → TD-TC-024795.json<br>TC-024800 → TD-TC-024800.json<br>TC-024801 → TD-TC-024801.step1.moto-purchase.json, TD-TC-024801.step2.moto-reversal.json<br>TC-024802 → TD-TC-024802.step1.moto-purchase.json, TD-TC-024802.step2.timeout-reversal.json<br>TC-024805 → TD-TC-024805.step1.moto-purchase.json, TD-TC-024805.step2.timeout-reversal.json<br>TC-024806 → TD-TC-024806.step1.moto-purchase.json, TD-TC-024806.step2.moto-reversal.json, TD-TC-024806.step3.totals.json<br>TC-024807 → TD-TC-024807.step1.moto-purchase.json, TD-TC-024807.step2.totals.json<br>TC-024809 → TD-TC-024809.step1.auth-only.json, TD-TC-024809.step2.completion.json<br>TC-024810 → TD-TC-024810.json<br>TC-024813 → TD-TC-024813.step1.auth-only.json, TD-TC-024813.step2.completion.json<br>TC-024814 → TD-TC-024814.step1.auth-only.json, TD-TC-024814.step2.completion.json, TD-TC-024814.step3.reversal.json<br>TC-024815 → TD-TC-024815.step1.auth-only.json, TD-TC-024815.step2.completion.json, TD-TC-024815.step3.timeout-reversal.json<br>TC-024816 → TD-TC-024816.step1.auth-only.json, TD-TC-024816.step2.completion.json<br>TC-024817 → TD-TC-024817.step1.auth-only.json, TD-TC-024817.step2.completion.json<br>TC-024818 → TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json<br>TC-024819 → TD-TC-024819.step1.auth-only.json, TD-TC-024819.step2.totals.json<br>TC-024823 → TD-TC-024823.json<br>TC-024826 → TD-TC-024826.step1.auth-only.json, TD-TC-024826.step2.completion.json<br>TC-024827 → TD-TC-024827.step1.auth-only.json, TD-TC-024827.step2.completion.json, TD-TC-024827.step3.reversal.json<br>TC-024828 → TD-TC-024828.step1.auth-only.json, TD-TC-024828.step2.completion.json, TD-TC-024828.step3.timeout-reversal.json<br>TC-024829 → TD-TC-024829.step1.auth-only.json, TD-TC-024829.step2.completion.json<br>TC-024830 → TD-TC-024830.step1.auth-only.json, TD-TC-024830.step2.completion.json<br>TC-024831 → TD-TC-024831.step1.auth-only.json, TD-TC-024831.step2.completion.json, TD-TC-024831.step3.totals.json<br>TC-024832 → TD-TC-024832.step1.auth-only.json, TD-TC-024832.step2.totals.json<br>TC-024836 → TD-TC-024836.json<br>TC-024839 → TD-TC-024839.step1.auth-only.json, TD-TC-024839.step2.completion.json<br>TC-024840 → TD-TC-024840.step1.auth-only.json, TD-TC-024840.step2.completion.json, TD-TC-024840.step3.reversal.json<br>TC-024841 → TD-TC-024841.step1.auth-only.json, TD-TC-024841.step2.completion.json, TD-TC-024841.step3.timeout-reversal.json<br>TC-024842 → TD-TC-024842.step1.auth-only.json, TD-TC-024842.step2.completion.json<br>TC-024843 → TD-TC-024843.step1.auth-only.json, TD-TC-024843.step2.completion.json<br>TC-024844 → TD-TC-024844.step1.auth-only.json, TD-TC-024844.step2.completion.json, TD-TC-024844.step3.totals.json<br>TC-024845 → TD-TC-024845.step1.auth-only.json, TD-TC-024845.step2.totals.json<br>TC-024849 → TD-TC-024849.json<br>TC-024852 → TD-TC-024852.step1.auth-only.json, TD-TC-024852.step2.completion.json<br>TC-024853 → TD-TC-024853.step1.auth-only.json, TD-TC-024853.step2.completion.json, TD-TC-024853.step3.reversal.json<br>TC-024854 → TD-TC-024854.step1.auth-only.json, TD-TC-024854.step2.completion.json, TD-TC-024854.step3.timeout-reversal.json<br>TC-024855 → TD-TC-024855.step1.auth-only.json, TD-TC-024855.step2.completion.json<br>TC-024856 → TD-TC-024856.step1.auth-only.json, TD-TC-024856.step2.completion.json<br>TC-024857 → TD-TC-024857.step1.auth-only.json, TD-TC-024857.step2.completion.json, TD-TC-024857.step3.totals.json<br>TC-024858 → TD-TC-024858.step1.auth-only.json, TD-TC-024858.step2.totals.json<br>TC-024862 → TD-TC-024862.json<br>TC-024865 → TD-TC-024865.step1.auth-only.json, TD-TC-024865.step2.completion.json<br>TC-024866 → TD-TC-024866.step1.auth-only.json, TD-TC-024866.step2.completion.json, TD-TC-024866.step3.reversal.json<br>TC-024867 → TD-TC-024867.step1.auth-only.json, TD-TC-024867.step2.completion.json, TD-TC-024867.step3.timeout-reversal.json<br>TC-024868 → TD-TC-024868.step1.auth-only.json, TD-TC-024868.step2.completion.json<br>TC-024869 → TD-TC-024869.step1.auth-only.json, TD-TC-024869.step2.completion.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024871 → TD-TC-024871.step1.auth-only.json, TD-TC-024871.step2.totals.json<br>TC-024874 → TD-TC-024874.json<br>TC-024877 → TD-TC-024877.step1.auth-only.json, TD-TC-024877.step2.completion.json<br>TC-024878 → TD-TC-024878.step1.auth-only.json, TD-TC-024878.step2.completion.json, TD-TC-024878.step3.reversal.json<br>TC-024879 → TD-TC-024879.step1.auth-only.json, TD-TC-024879.step2.completion.json, TD-TC-024879.step3.timeout-reversal.json<br>TC-024880 → TD-TC-024880.step1.auth-only.json, TD-TC-024880.step2.completion.json<br>TC-024881 → TD-TC-024881.step1.auth-only.json, TD-TC-024881.step2.completion.json<br>TC-024882 → TD-TC-024882.step1.auth-only.json, TD-TC-024882.step2.completion.json, TD-TC-024882.step3.totals.json<br>TC-024883 → TD-TC-024883.step1.auth-only.json, TD-TC-024883.step2.totals.json<br>TC-024887 → TD-TC-024887.json<br>TC-024890 → TD-TC-024890.step1.moto-auth-only.json, TD-TC-024890.step2.completion.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024892 → TD-TC-024892.step1.moto-auth-only.json, TD-TC-024892.step2.totals.json<br>TC-024900 → TD-TC-024900.json<br>TC-024903 → TD-TC-024903.step1.moto-auth-only.json, TD-TC-024903.step2.completion.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024905 → TD-TC-024905.step1.moto-auth-only.json, TD-TC-024905.step2.totals.json<br>TC-024908 → TD-TC-024908.step1.return.json, TD-TC-024908.step2.void-return.json<br>TC-024909 → TD-TC-024909.json<br>TC-024912 → TD-TC-024912.step1.return.json, TD-TC-024912.step2.void-return.json<br>TC-024914 → TD-TC-024914.step1.return.json, TD-TC-024914.step2.void-return.json, TD-TC-024914.step3.totals.json<br>TC-024915 → TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json<br>TC-024918 → TD-TC-024918.json<br>TC-024921 → TD-TC-024921.step1.return.json, TD-TC-024921.step2.void-return.json<br>TC-024923 → TD-TC-024923.step1.return.json, TD-TC-024923.step2.void-return.json, TD-TC-024923.step3.totals.json<br>TC-024924 → TD-TC-024924.step1.return.json, TD-TC-024924.step2.totals.json<br>TC-024927 → TD-TC-024927.json<br>TC-024930 → TD-TC-024930.step1.return.json, TD-TC-024930.step2.void-return.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024933 → TD-TC-024933.step1.return.json, TD-TC-024933.step2.totals.json<br>TC-024936 → TD-TC-024936.json<br>TC-024939 → TD-TC-024939.step1.return.json, TD-TC-024939.step2.void-return.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024942 → TD-TC-024942.step1.return.json, TD-TC-024942.step2.totals.json<br>TC-024945 → TD-TC-024945.json<br>TC-024948 → TD-TC-024948.step1.return.json, TD-TC-024948.step2.void-return.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024951 → TD-TC-024951.step1.return.json, TD-TC-024951.step2.totals.json<br>TC-024953 → TD-TC-024953.json<br>TC-024956 → TD-TC-024956.step1.return.json, TD-TC-024956.step2.void-return.json<br>TC-024958 → TD-TC-024958.step1.return.json, TD-TC-024958.step2.void-return.json, TD-TC-024958.step3.totals.json<br>TC-024959 → TD-TC-024959.step1.return.json, TD-TC-024959.step2.totals.json<br>TC-024962 → TD-TC-024962.json<br>TC-024963 → TD-TC-024963.step1.account-verification.json, TD-TC-024963.step2.totals.json<br>TC-024966 → TD-TC-024966.json<br>TC-024967 → TD-TC-024967.step1.account-verification.json, TD-TC-024967.step2.totals.json<br>TC-024970 → TD-TC-024970.json<br>TC-024971 → TD-TC-024971.step1.account-verification.json, TD-TC-024971.step2.totals.json<br>TC-024974 → TD-TC-024974.json<br>TC-024975 → TD-TC-024975.step1.account-verification.json, TD-TC-024975.step2.totals.json<br>TC-024978 → TD-TC-024978.json<br>TC-024979 → TD-TC-024979.step1.account-verification.json, TD-TC-024979.step2.totals.json<br>TC-024981 → TD-TC-024981.json<br>TC-024982 → TD-TC-024982.step1.account-verification.json, TD-TC-024982.step2.totals.json<br>TC-024985 → TD-TC-024985.json<br>TC-024986 → TD-TC-024986.json<br>TC-024987 → TD-TC-024987.json<br>TC-024988 → TD-TC-024988.json<br>TC-024989 → TD-TC-024989.json<br>TC-024990 → TD-TC-024990.json<br>TC-024993 → TD-TC-024993.json<br>TC-024996 → TD-TC-024996.json<br>TC-024999 → TD-TC-024999.json<br>TC-025002 → TD-TC-025002.json<br>TC-025005 → TD-TC-025005.json<br>TC-025007 → TD-TC-025007.json<br>TC-025009 → TD-TC-025009.json<br>TC-025011 → TD-TC-025011.json<br>TC-025013 → TD-TC-025013.json<br>TC-025015 → TD-TC-025015.json<br>TC-025016 → TD-TC-025016.json<br>TC-025017 → TD-TC-025017.json<br>TC-025018 → TD-TC-025018.json<br>TC-025019 → TD-TC-025019.json<br>TC-025026 → TD-TC-025026.json<br>TC-025027 → TD-TC-025027.json<br>TC-025028 → TD-TC-025028.json<br>TC-025029 → TD-TC-025029.json<br>TC-025030 → TD-TC-025030.json<br>TC-025031 → TD-TC-025031.json<br>TC-025032 → TD-TC-025032.json<br>TC-025033 → TD-TC-025033.json<br>TC-025034 → TD-TC-025034.json<br>TC-025035 → TD-TC-025035.json<br>TC-025036 → TD-TC-025036.json<br>TC-025037 → TD-TC-025037.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-024596.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024597** (BR30_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024597.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5532508503338707`**<br>• **Card Discretionary Block Data** = **`31091016961832528610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`245971`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-024597.json line 10](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024597.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-024719 → TD-TC-024719.json<br>TC-024720 → TD-TC-024720.json<br>TC-024721 → TD-TC-024721.json<br>TC-024722 → TD-TC-024722.json<br>TC-024723 → TD-TC-024723.json<br>TC-024725 → TD-TC-024725.json<br>TC-024726 → TD-TC-024726.json<br>TC-024727 → TD-TC-024727.json<br>TC-024728 → TD-TC-024728.json<br>TC-024733 → TD-TC-024733.json<br>TC-024734 → TD-TC-024734.json<br>TC-024735 → TD-TC-024735.step1.purchase.json, TD-TC-024735.step2.reversal.json<br>TC-024736 → TD-TC-024736.step1.purchase.json, TD-TC-024736.step2.timeout-reversal.json<br>TC-024739 → TD-TC-024739.step1.purchase.json, TD-TC-024739.step2.timeout-reversal.json<br>TC-024740 → TD-TC-024740.step1.purchase.json, TD-TC-024740.step2.timeout-reversal.json<br>TC-024741 → TD-TC-024741.step1.purchase.json, TD-TC-024741.step2.timeout-reversal.json, TD-TC-024741.step3.timeout-reversal.json, TD-TC-024741.step4.timeout-reversal.json<br>TC-024742 → TD-TC-024742.step1.purchase.json, TD-TC-024742.step2.reversal.json, TD-TC-024742.step3.totals.json<br>TC-024743 → TD-TC-024743.step1.purchase.json, TD-TC-024743.step2.totals.json<br>TC-024744 → TD-TC-024744.json<br>TC-024745 → TD-TC-024745.json<br>TC-024748 → TD-TC-024748.json<br>TC-024795 → TD-TC-024795.json<br>TC-024800 → TD-TC-024800.json<br>TC-024801 → TD-TC-024801.step1.moto-purchase.json, TD-TC-024801.step2.moto-reversal.json<br>TC-024802 → TD-TC-024802.step1.moto-purchase.json, TD-TC-024802.step2.timeout-reversal.json<br>TC-024805 → TD-TC-024805.step1.moto-purchase.json, TD-TC-024805.step2.timeout-reversal.json<br>TC-024806 → TD-TC-024806.step1.moto-purchase.json, TD-TC-024806.step2.moto-reversal.json, TD-TC-024806.step3.totals.json<br>TC-024807 → TD-TC-024807.step1.moto-purchase.json, TD-TC-024807.step2.totals.json<br>TC-024862 → TD-TC-024862.json<br>TC-024865 → TD-TC-024865.step1.auth-only.json, TD-TC-024865.step2.completion.json<br>TC-024866 → TD-TC-024866.step1.auth-only.json, TD-TC-024866.step2.completion.json, TD-TC-024866.step3.reversal.json<br>TC-024867 → TD-TC-024867.step1.auth-only.json, TD-TC-024867.step2.completion.json, TD-TC-024867.step3.timeout-reversal.json<br>TC-024868 → TD-TC-024868.step1.auth-only.json, TD-TC-024868.step2.completion.json<br>TC-024869 → TD-TC-024869.step1.auth-only.json, TD-TC-024869.step2.completion.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024871 → TD-TC-024871.step1.auth-only.json, TD-TC-024871.step2.totals.json<br>TC-024900 → TD-TC-024900.json<br>TC-024903 → TD-TC-024903.step1.moto-auth-only.json, TD-TC-024903.step2.completion.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024905 → TD-TC-024905.step1.moto-auth-only.json, TD-TC-024905.step2.totals.json<br>TC-024945 → TD-TC-024945.json<br>TC-024948 → TD-TC-024948.step1.return.json, TD-TC-024948.step2.void-return.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024951 → TD-TC-024951.step1.return.json, TD-TC-024951.step2.totals.json<br>TC-024978 → TD-TC-024978.json<br>TC-024979 → TD-TC-024979.step1.account-verification.json, TD-TC-024979.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569714321635722`**<br>• **Card Discretionary Block Data** = **`0427`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`247191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-024719.json line 27](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024719.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-024623 → TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json<br>TC-024655 → TD-TC-024655.step1.purchase.json, TD-TC-024655.step2.totals.json<br>TC-024685 → TD-TC-024685.step1.purchase.json, TD-TC-024685.step2.totals.json<br>TC-024715 → TD-TC-024715.step1.purchase.json, TD-TC-024715.step2.totals.json<br>TC-024743 → TD-TC-024743.step1.purchase.json, TD-TC-024743.step2.totals.json<br>TC-024775 → TD-TC-024775.step1.purchase.json, TD-TC-024775.step2.totals.json<br>TC-024792 → TD-TC-024792.step1.moto-purchase.json, TD-TC-024792.step2.totals.json<br>TC-024807 → TD-TC-024807.step1.moto-purchase.json, TD-TC-024807.step2.totals.json<br>TC-024818 → TD-TC-024818.step1.auth-only.json, TD-TC-024818.step2.completion.json, TD-TC-024818.step3.totals.json<br>TC-024819 → TD-TC-024819.step1.auth-only.json, TD-TC-024819.step2.totals.json<br>TC-024831 → TD-TC-024831.step1.auth-only.json, TD-TC-024831.step2.completion.json, TD-TC-024831.step3.totals.json<br>TC-024832 → TD-TC-024832.step1.auth-only.json, TD-TC-024832.step2.totals.json<br>TC-024844 → TD-TC-024844.step1.auth-only.json, TD-TC-024844.step2.completion.json, TD-TC-024844.step3.totals.json<br>TC-024845 → TD-TC-024845.step1.auth-only.json, TD-TC-024845.step2.totals.json<br>TC-024857 → TD-TC-024857.step1.auth-only.json, TD-TC-024857.step2.completion.json, TD-TC-024857.step3.totals.json<br>TC-024858 → TD-TC-024858.step1.auth-only.json, TD-TC-024858.step2.totals.json<br>TC-024870 → TD-TC-024870.step1.auth-only.json, TD-TC-024870.step2.completion.json, TD-TC-024870.step3.totals.json<br>TC-024871 → TD-TC-024871.step1.auth-only.json, TD-TC-024871.step2.totals.json<br>TC-024882 → TD-TC-024882.step1.auth-only.json, TD-TC-024882.step2.completion.json, TD-TC-024882.step3.totals.json<br>TC-024883 → TD-TC-024883.step1.auth-only.json, TD-TC-024883.step2.totals.json<br>TC-024891 → TD-TC-024891.step1.moto-auth-only.json, TD-TC-024891.step2.completion.json, TD-TC-024891.step3.totals.json<br>TC-024892 → TD-TC-024892.step1.moto-auth-only.json, TD-TC-024892.step2.totals.json<br>TC-024904 → TD-TC-024904.step1.moto-auth-only.json, TD-TC-024904.step2.completion.json, TD-TC-024904.step3.totals.json<br>TC-024905 → TD-TC-024905.step1.moto-auth-only.json, TD-TC-024905.step2.totals.json<br>TC-024914 → TD-TC-024914.step1.return.json, TD-TC-024914.step2.void-return.json, TD-TC-024914.step3.totals.json<br>TC-024915 → TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json<br>TC-024923 → TD-TC-024923.step1.return.json, TD-TC-024923.step2.void-return.json, TD-TC-024923.step3.totals.json<br>TC-024924 → TD-TC-024924.step1.return.json, TD-TC-024924.step2.totals.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024933 → TD-TC-024933.step1.return.json, TD-TC-024933.step2.totals.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024942 → TD-TC-024942.step1.return.json, TD-TC-024942.step2.totals.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024951 → TD-TC-024951.step1.return.json, TD-TC-024951.step2.totals.json<br>TC-024958 → TD-TC-024958.step1.return.json, TD-TC-024958.step2.void-return.json, TD-TC-024958.step3.totals.json<br>TC-024959 → TD-TC-024959.step1.return.json, TD-TC-024959.step2.totals.json<br>TC-024963 → TD-TC-024963.step1.account-verification.json, TD-TC-024963.step2.totals.json<br>TC-024967 → TD-TC-024967.step1.account-verification.json, TD-TC-024967.step2.totals.json<br>TC-024971 → TD-TC-024971.step1.account-verification.json, TD-TC-024971.step2.totals.json<br>TC-024975 → TD-TC-024975.step1.account-verification.json, TD-TC-024975.step2.totals.json<br>TC-024979 → TD-TC-024979.step1.account-verification.json, TD-TC-024979.step2.totals.json<br>TC-024982 → TD-TC-024982.step1.account-verification.json, TD-TC-024982.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024623** (BR30_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-024623.step1.purchase.json`, `TD-TC-024623.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024623.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561452837356990`**<br>• **Card Discretionary Block Data** = **`31061015768956586410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024623.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`EJH75KW1`**<br>• **Software Version** = **`FZIA2NG8`**<br>• **Firmware Version** = **`K4ADUNVS`**<br>• **Sequence Number** = **`246232`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-024623.step2.totals.json line 20](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024623.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-024627 → TD-TC-024627.json<br>TC-025027 → TD-TC-025027.json<br>TC-025033 → TD-TC-025033.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024627** (BR30_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-024627.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560960153971136`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-024627.json line 23](<../../../../30_11_11_full_run/citi_proprietary/test_data/TD-TC-024627.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-024615 → TD-TC-024615.step1.purchase.json, TD-TC-024615.step2.reversal.json<br>TC-024616 → TD-TC-024616.step1.purchase.json, TD-TC-024616.step2.timeout-reversal.json<br>TC-024617 → TD-TC-024617.step1.purchase.json, TD-TC-024617.step2.timeout-reversal.json, TD-TC-024617.step3.timeout-reversal.json<br>TC-024619 → TD-TC-024619.step1.purchase.json, TD-TC-024619.step2.timeout-reversal.json<br>TC-024620 → TD-TC-024620.step1.purchase.json, TD-TC-024620.step2.timeout-reversal.json<br>TC-024621 → TD-TC-024621.step1.purchase.json, TD-TC-024621.step2.timeout-reversal.json, TD-TC-024621.step3.timeout-reversal.json, TD-TC-024621.step4.timeout-reversal.json<br>TC-024622 → TD-TC-024622.step1.purchase.json, TD-TC-024622.step2.reversal.json, TD-TC-024622.step3.totals.json<br>TC-024627 → TD-TC-024627.json<br>TC-024647 → TD-TC-024647.step1.purchase.json, TD-TC-024647.step2.reversal.json<br>TC-024648 → TD-TC-024648.step1.purchase.json, TD-TC-024648.step2.timeout-reversal.json<br>TC-024649 → TD-TC-024649.step1.purchase.json, TD-TC-024649.step2.timeout-reversal.json, TD-TC-024649.step3.timeout-reversal.json<br>TC-024651 → TD-TC-024651.step1.purchase.json, TD-TC-024651.step2.timeout-reversal.json<br>TC-024652 → TD-TC-024652.step1.purchase.json, TD-TC-024652.step2.timeout-reversal.json<br>TC-024653 → TD-TC-024653.step1.purchase.json, TD-TC-024653.step2.timeout-reversal.json, TD-TC-024653.step3.timeout-reversal.json, TD-TC-024653.step4.timeout-reversal.json<br>TC-024654 → TD-TC-024654.step1.purchase.json, TD-TC-024654.step2.reversal.json, TD-TC-024654.step3.totals.json<br>TC-024677 → TD-TC-024677.step1.purchase.json, TD-TC-024677.step2.reversal.json<br>TC-024678 → TD-TC-024678.step1.purchase.json, TD-TC-024678.step2.timeout-reversal.json<br>TC-024679 → TD-TC-024679.step1.purchase.json, TD-TC-024679.step2.timeout-reversal.json, TD-TC-024679.step3.timeout-reversal.json<br>TC-024681 → TD-TC-024681.step1.purchase.json, TD-TC-024681.step2.timeout-reversal.json<br>TC-024682 → TD-TC-024682.step1.purchase.json, TD-TC-024682.step2.timeout-reversal.json<br>TC-024683 → TD-TC-024683.step1.purchase.json, TD-TC-024683.step2.timeout-reversal.json, TD-TC-024683.step3.timeout-reversal.json, TD-TC-024683.step4.timeout-reversal.json<br>TC-024684 → TD-TC-024684.step1.purchase.json, TD-TC-024684.step2.reversal.json, TD-TC-024684.step3.totals.json<br>TC-024707 → TD-TC-024707.step1.purchase.json, TD-TC-024707.step2.reversal.json<br>TC-024708 → TD-TC-024708.step1.purchase.json, TD-TC-024708.step2.timeout-reversal.json<br>TC-024709 → TD-TC-024709.step1.purchase.json, TD-TC-024709.step2.timeout-reversal.json, TD-TC-024709.step3.timeout-reversal.json<br>TC-024711 → TD-TC-024711.step1.purchase.json, TD-TC-024711.step2.timeout-reversal.json<br>TC-024712 → TD-TC-024712.step1.purchase.json, TD-TC-024712.step2.timeout-reversal.json<br>TC-024713 → TD-TC-024713.step1.purchase.json, TD-TC-024713.step2.timeout-reversal.json, TD-TC-024713.step3.timeout-reversal.json, TD-TC-024713.step4.timeout-reversal.json<br>TC-024714 → TD-TC-024714.step1.purchase.json, TD-TC-024714.step2.reversal.json, TD-TC-024714.step3.totals.json<br>TC-024735 → TD-TC-024735.step1.purchase.json, TD-TC-024735.step2.reversal.json<br>TC-024736 → TD-TC-024736.step1.purchase.json, TD-TC-024736.step2.timeout-reversal.json<br>TC-024737 → TD-TC-024737.step1.purchase.json, TD-TC-024737.step2.timeout-reversal.json, TD-TC-024737.step3.timeout-reversal.json<br>TC-024739 → TD-TC-024739.step1.purchase.json, TD-TC-024739.step2.timeout-reversal.json<br>TC-024740 → TD-TC-024740.step1.purchase.json, TD-TC-024740.step2.timeout-reversal.json<br>TC-024741 → TD-TC-024741.step1.purchase.json, TD-TC-024741.step2.timeout-reversal.json, TD-TC-024741.step3.timeout-reversal.json, TD-TC-024741.step4.timeout-reversal.json<br>TC-024742 → TD-TC-024742.step1.purchase.json, TD-TC-024742.step2.reversal.json, TD-TC-024742.step3.totals.json<br>TC-024767 → TD-TC-024767.step1.purchase.json, TD-TC-024767.step2.reversal.json<br>TC-024768 → TD-TC-024768.step1.purchase.json, TD-TC-024768.step2.timeout-reversal.json<br>TC-024769 → TD-TC-024769.step1.purchase.json, TD-TC-024769.step2.timeout-reversal.json, TD-TC-024769.step3.timeout-reversal.json<br>TC-024771 → TD-TC-024771.step1.purchase.json, TD-TC-024771.step2.timeout-reversal.json<br>TC-024772 → TD-TC-024772.step1.purchase.json, TD-TC-024772.step2.timeout-reversal.json<br>TC-024773 → TD-TC-024773.step1.purchase.json, TD-TC-024773.step2.timeout-reversal.json, TD-TC-024773.step3.timeout-reversal.json, TD-TC-024773.step4.timeout-reversal.json<br>TC-024774 → TD-TC-024774.step1.purchase.json, TD-TC-024774.step2.reversal.json, TD-TC-024774.step3.totals.json<br>TC-024779 → TD-TC-024779.step1.moto-purchase.json, TD-TC-024779.step2.moto-reversal.json<br>TC-024786 → TD-TC-024786.step1.moto-purchase.json, TD-TC-024786.step2.moto-reversal.json<br>TC-024787 → TD-TC-024787.step1.moto-purchase.json, TD-TC-024787.step2.timeout-reversal.json<br>TC-024788 → TD-TC-024788.step1.moto-purchase.json, TD-TC-024788.step2.moto-reversal.json, TD-TC-024788.step3.moto-reversal.json<br>TC-024789 → TD-TC-024789.step1.moto-purchase.json, TD-TC-024789.step2.timeout-reversal.json, TD-TC-024789.step3.timeout-reversal.json<br>TC-024790 → TD-TC-024790.step1.moto-purchase.json, TD-TC-024790.step2.timeout-reversal.json<br>TC-024791 → TD-TC-024791.step1.moto-purchase.json, TD-TC-024791.step2.moto-reversal.json, TD-TC-024791.step3.totals.json<br>TC-024801 → TD-TC-024801.step1.moto-purchase.json, TD-TC-024801.step2.moto-reversal.json<br>TC-024802 → TD-TC-024802.step1.moto-purchase.json, TD-TC-024802.step2.timeout-reversal.json<br>TC-024803 → TD-TC-024803.step1.moto-purchase.json, TD-TC-024803.step2.moto-reversal.json, TD-TC-024803.step3.moto-reversal.json<br>TC-024804 → TD-TC-024804.step1.moto-purchase.json, TD-TC-024804.step2.timeout-reversal.json, TD-TC-024804.step3.timeout-reversal.json<br>TC-024805 → TD-TC-024805.step1.moto-purchase.json, TD-TC-024805.step2.timeout-reversal.json<br>TC-024806 → TD-TC-024806.step1.moto-purchase.json, TD-TC-024806.step2.moto-reversal.json, TD-TC-024806.step3.totals.json<br>TC-024814 → TD-TC-024814.step1.auth-only.json, TD-TC-024814.step2.completion.json, TD-TC-024814.step3.reversal.json<br>TC-024815 → TD-TC-024815.step1.auth-only.json, TD-TC-024815.step2.completion.json, TD-TC-024815.step3.timeout-reversal.json<br>TC-024827 → TD-TC-024827.step1.auth-only.json, TD-TC-024827.step2.completion.json, TD-TC-024827.step3.reversal.json<br>TC-024828 → TD-TC-024828.step1.auth-only.json, TD-TC-024828.step2.completion.json, TD-TC-024828.step3.timeout-reversal.json<br>TC-024840 → TD-TC-024840.step1.auth-only.json, TD-TC-024840.step2.completion.json, TD-TC-024840.step3.reversal.json<br>TC-024841 → TD-TC-024841.step1.auth-only.json, TD-TC-024841.step2.completion.json, TD-TC-024841.step3.timeout-reversal.json<br>TC-024853 → TD-TC-024853.step1.auth-only.json, TD-TC-024853.step2.completion.json, TD-TC-024853.step3.reversal.json<br>TC-024854 → TD-TC-024854.step1.auth-only.json, TD-TC-024854.step2.completion.json, TD-TC-024854.step3.timeout-reversal.json<br>TC-024866 → TD-TC-024866.step1.auth-only.json, TD-TC-024866.step2.completion.json, TD-TC-024866.step3.reversal.json<br>TC-024867 → TD-TC-024867.step1.auth-only.json, TD-TC-024867.step2.completion.json, TD-TC-024867.step3.timeout-reversal.json<br>TC-024878 → TD-TC-024878.step1.auth-only.json, TD-TC-024878.step2.completion.json, TD-TC-024878.step3.reversal.json<br>TC-024879 → TD-TC-024879.step1.auth-only.json, TD-TC-024879.step2.completion.json, TD-TC-024879.step3.timeout-reversal.json<br>TC-024908 → TD-TC-024908.step1.return.json, TD-TC-024908.step2.void-return.json<br>TC-024909 → TD-TC-024909.json<br>TC-024910 → TD-TC-024910.step1.return.json, TD-TC-024910.step2.void-return.json<br>TC-024911 → TD-TC-024911.step1.return.json, TD-TC-024911.step2.void-return.json<br>TC-024912 → TD-TC-024912.step1.return.json, TD-TC-024912.step2.void-return.json<br>TC-024913 → TD-TC-024913.step1.return.json, TD-TC-024913.step2.void-return.json, TD-TC-024913.step3.void-return.json<br>TC-024914 → TD-TC-024914.step1.return.json, TD-TC-024914.step2.void-return.json, TD-TC-024914.step3.totals.json<br>TC-024915 → TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json<br>TC-024918 → TD-TC-024918.json<br>TC-024919 → TD-TC-024919.step1.return.json, TD-TC-024919.step2.void-return.json<br>TC-024920 → TD-TC-024920.step1.return.json, TD-TC-024920.step2.void-return.json<br>TC-024921 → TD-TC-024921.step1.return.json, TD-TC-024921.step2.void-return.json<br>TC-024922 → TD-TC-024922.step1.return.json, TD-TC-024922.step2.void-return.json, TD-TC-024922.step3.void-return.json<br>TC-024923 → TD-TC-024923.step1.return.json, TD-TC-024923.step2.void-return.json, TD-TC-024923.step3.totals.json<br>TC-024924 → TD-TC-024924.step1.return.json, TD-TC-024924.step2.totals.json<br>TC-024927 → TD-TC-024927.json<br>TC-024928 → TD-TC-024928.step1.return.json, TD-TC-024928.step2.void-return.json<br>TC-024929 → TD-TC-024929.step1.return.json, TD-TC-024929.step2.void-return.json<br>TC-024930 → TD-TC-024930.step1.return.json, TD-TC-024930.step2.void-return.json<br>TC-024931 → TD-TC-024931.step1.return.json, TD-TC-024931.step2.void-return.json, TD-TC-024931.step3.void-return.json<br>TC-024932 → TD-TC-024932.step1.return.json, TD-TC-024932.step2.void-return.json, TD-TC-024932.step3.totals.json<br>TC-024933 → TD-TC-024933.step1.return.json, TD-TC-024933.step2.totals.json<br>TC-024936 → TD-TC-024936.json<br>TC-024937 → TD-TC-024937.step1.return.json, TD-TC-024937.step2.void-return.json<br>TC-024938 → TD-TC-024938.step1.return.json, TD-TC-024938.step2.void-return.json<br>TC-024939 → TD-TC-024939.step1.return.json, TD-TC-024939.step2.void-return.json<br>TC-024940 → TD-TC-024940.step1.return.json, TD-TC-024940.step2.void-return.json, TD-TC-024940.step3.void-return.json<br>TC-024941 → TD-TC-024941.step1.return.json, TD-TC-024941.step2.void-return.json, TD-TC-024941.step3.totals.json<br>TC-024942 → TD-TC-024942.step1.return.json, TD-TC-024942.step2.totals.json<br>TC-024945 → TD-TC-024945.json<br>TC-024946 → TD-TC-024946.step1.return.json, TD-TC-024946.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024948 → TD-TC-024948.step1.return.json, TD-TC-024948.step2.void-return.json<br>TC-024949 → TD-TC-024949.step1.return.json, TD-TC-024949.step2.void-return.json, TD-TC-024949.step3.void-return.json<br>TC-024950 → TD-TC-024950.step1.return.json, TD-TC-024950.step2.void-return.json, TD-TC-024950.step3.totals.json<br>TC-024951 → TD-TC-024951.step1.return.json, TD-TC-024951.step2.totals.json<br>TC-024953 → TD-TC-024953.json<br>TC-024954 → TD-TC-024954.step1.return.json, TD-TC-024954.step2.void-return.json<br>TC-024955 → TD-TC-024955.step1.return.json, TD-TC-024955.step2.void-return.json<br>TC-024956 → TD-TC-024956.step1.return.json, TD-TC-024956.step2.void-return.json<br>TC-024957 → TD-TC-024957.step1.return.json, TD-TC-024957.step2.void-return.json, TD-TC-024957.step3.void-return.json<br>TC-024958 → TD-TC-024958.step1.return.json, TD-TC-024958.step2.void-return.json, TD-TC-024958.step3.totals.json<br>TC-024959 → TD-TC-024959.step1.return.json, TD-TC-024959.step2.totals.json<br>TC-024962 → TD-TC-024962.json<br>TC-024963 → TD-TC-024963.step1.account-verification.json, TD-TC-024963.step2.totals.json<br>TC-024966 → TD-TC-024966.json<br>TC-024967 → TD-TC-024967.step1.account-verification.json, TD-TC-024967.step2.totals.json<br>TC-024970 → TD-TC-024970.json<br>TC-024971 → TD-TC-024971.step1.account-verification.json, TD-TC-024971.step2.totals.json<br>TC-024974 → TD-TC-024974.json<br>TC-024975 → TD-TC-024975.step1.account-verification.json, TD-TC-024975.step2.totals.json<br>TC-024978 → TD-TC-024978.json<br>TC-024979 → TD-TC-024979.step1.account-verification.json, TD-TC-024979.step2.totals.json<br>TC-024981 → TD-TC-024981.json<br>TC-024982 → TD-TC-024982.step1.account-verification.json, TD-TC-024982.step2.totals.json<br>TC-024991 → TD-TC-024991.step1.purchase.json, TD-TC-024991.step2.reversal.json, TD-TC-024991.step3.reversal.json<br>TC-024994 → TD-TC-024994.step1.purchase.json, TD-TC-024994.step2.reversal.json, TD-TC-024994.step3.reversal.json<br>TC-024997 → TD-TC-024997.step1.purchase.json, TD-TC-024997.step2.reversal.json, TD-TC-024997.step3.reversal.json<br>TC-025000 → TD-TC-025000.step1.purchase.json, TD-TC-025000.step2.reversal.json, TD-TC-025000.step3.reversal.json<br>TC-025003 → TD-TC-025003.step1.purchase.json, TD-TC-025003.step2.reversal.json, TD-TC-025003.step3.reversal.json<br>TC-025015 → TD-TC-025015.json<br>TC-025016 → TD-TC-025016.json<br>TC-025017 → TD-TC-025017.json<br>TC-025018 → TD-TC-025018.json<br>TC-025019 → TD-TC-025019.json<br>TC-025027 → TD-TC-025027.json<br>TC-025033 → TD-TC-025033.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-024596.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024615** (BR30_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-024615.step1.purchase.json`, `TD-TC-024615.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024615.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532577884820039`**<br>• **Card Discretionary Block Data** = **`29051018124195416710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024615.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532577884820039`**<br>• **Card Discretionary Block Data** = **`2905`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`246151`**<br>• **Approval Number** = **`88R8E6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/citi_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-024597 → TD-TC-024597.json<br>TC-024603 → TD-TC-024603.json<br>TC-024611 → TD-TC-024611.json<br>TC-024629 → TD-TC-024629.json<br>TC-024635 → TD-TC-024635.json<br>TC-024643 → TD-TC-024643.json<br>TC-024659 → TD-TC-024659.json<br>TC-024665 → TD-TC-024665.json<br>TC-024673 → TD-TC-024673.json<br>TC-024689 → TD-TC-024689.json<br>TC-024695 → TD-TC-024695.json<br>TC-024703 → TD-TC-024703.json<br>TC-024719 → TD-TC-024719.json<br>TC-024725 → TD-TC-024725.json<br>TC-024733 → TD-TC-024733.json<br>TC-024749 → TD-TC-024749.json<br>TC-024755 → TD-TC-024755.json<br>TC-024763 → TD-TC-024763.json<br>TC-025020 → TD-TC-025020.json<br>TC-025021 → TD-TC-025021.json<br>TC-025022 → TD-TC-025022.json<br>TC-025023 → TD-TC-025023.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024597** (BR30_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024597.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532508503338707`**<br>• **Card Discretionary Block Data** = **`31091016961832528610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`245971`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/citi_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-024614`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TC-024614/024646/024676: each is a single request with a provisional Table 082 value; a single original cannot show uniqueness per terminal or retention across a series.<br><br>**Action:** unique per original and repeated on subsequent IA transactions<br><br>**Recorded review:** `7ce82101`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024614** (BR30_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-024614.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `0138 / 8440 / 9509` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TC-024614/024646/024676: each is a single request with a provisional Table 082 value; a single original cannot show uniqueness per terminal or retention across a series. ⚠️<br><br>**Step 4: Action.** unique per original and repeated on subsequent IA transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 034.**<br><br>Worklist main A7 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/18. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 034 in the response per the rule<br><br>**Recorded review:** `ad4ca68b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 034`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/18. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 034 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 038.**<br><br>Worklist main A8 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/22. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 038 in the response per the rule<br><br>**Recorded review:** `683008a3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 038`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/22. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 039.**<br><br>Worklist main A9 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 039 in the response per the rule<br><br>**Recorded review:** `e0ad7ccb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 044.**<br><br>Worklist main A10 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/25. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 044 in the response per the rule<br><br>**Recorded review:** `64de55b2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 044`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/25. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 045.**<br><br>Worklist main A11 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 045 in the response per the rule<br><br>**Recorded review:** `aebd0425`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 046.**<br><br>Worklist main A12 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/28. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 046 in the response per the rule<br><br>**Recorded review:** `0c8ed75b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 046`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/28. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 047.**<br><br>Worklist main A13 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/30. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 047 in the response per the rule<br><br>**Recorded review:** `286f49b2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 047`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-024719/024720/024721; no I-049/30` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TC-024719/024720/024721: Table 049 carries only sub-table 02 (C), no I-049/30. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-024607`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps: Card Type 050 is a valid Appendix E 2b code (Valero Energy Corporation Proprietary), so 020 Credit is not required by the rule; which card type a Citi proprietary card uses is not decided by ATL105.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `c7946eea`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024607** (BR30_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024607.step1.purchase.json`, `TD-TC-024607.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (Card Type 050)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps: Card Type 050 is a valid Appendix E 2b code (Valero Energy Corporation Proprietary), so 020 Credit is not required by the rule; which card type a Citi proprietary card uses is not decided by ATL105. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-024596`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened both steps: Card Type 050 is in Appendix E 2b, so the rule does not require 020 Credit; whether 050 (Valero) is the right card type for this Citi proprietary card is a BUYPASS setup question.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `2bdbdb8f`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (Card Type 050)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened both steps: Card Type 050 is in Appendix E 2b, so the rule does not require 020 Credit; whether 050 (Valero) is the right card type for this Citi proprietary card is a BUYPASS setup question. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-024888`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case open item says the spec does not state this completion code.<br><br>**Action:** completion code to confirm (6 or 0)<br><br>**Recorded review:** `f6506c08`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024888** (BR30_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024888.step1.moto-auth-only.json`, `TD-TC-024888.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → PromptCode.TransactionType`<br><br>**Step 2: What the test data sends / setup.** `6 (6050) after Mail/Phone Authorization Only B050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case open item says the spec does not state this completion code. ⚠️<br><br>**Step 4: Action.** completion code to confirm (6 or 0)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-024596`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04).<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `de198c88`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024596** (BR30_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024596.step1.purchase.json`, `TD-TC-024596.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response → response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-024719`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-024719.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `7b4e9adf`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024719** (BR30_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024719.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0427 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-024719.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-024818`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: the totals send only a PR bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** AO bucket after the completed Authorization Only (to confirm)<br><br>**Recorded review:** `f382dfac`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024818** (BR30_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024818.step1.auth-only.json`, `TD-TC-024818.step2.completion.json`, `TD-TC-024818.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `PR only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: the totals send only a PR bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completed Authorization Only (to confirm)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-024915`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated.<br><br>**Action:** negative net amount (representation not stated)<br><br>**Recorded review:** `100ead50`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024915** (BR30_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-024915.step1.return.json`, `TD-TC-024915.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated. ⚠️<br><br>**Step 4: Action.** negative net amount (representation not stated)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-024610 → TD-TC-024610.step1.purchase.json, TD-TC-024610.step2.timeout-reversal.json<br>TC-024640 → TD-TC-024640.step1.purchase.json, TD-TC-024640.step2.reversal.json<br>TC-024642 → TD-TC-024642.step1.purchase.json, TD-TC-024642.step2.timeout-reversal.json<br>TC-024670 → TD-TC-024670.step1.purchase.json, TD-TC-024670.step2.reversal.json<br>TC-024672 → TD-TC-024672.step1.purchase.json, TD-TC-024672.step2.timeout-reversal.json<br>TC-024700 → TD-TC-024700.step1.purchase.json, TD-TC-024700.step2.reversal.json<br>TC-024702 → TD-TC-024702.step1.purchase.json, TD-TC-024702.step2.timeout-reversal.json<br>TC-024730 → TD-TC-024730.step1.purchase.json, TD-TC-024730.step2.reversal.json<br>TC-024732 → TD-TC-024732.step1.purchase.json, TD-TC-024732.step2.timeout-reversal.json<br>TC-024760 → TD-TC-024760.step1.purchase.json, TD-TC-024760.step2.reversal.json<br>TC-024762 → TD-TC-024762.step1.purchase.json, TD-TC-024762.step2.timeout-reversal.json<br>TC-024782 → TD-TC-024782.step1.moto-purchase.json, TD-TC-024782.step2.moto-reversal.json<br>TC-024784 → TD-TC-024784.step1.moto-purchase.json, TD-TC-024784.step2.timeout-reversal.json<br>TC-024797 → TD-TC-024797.step1.moto-purchase.json, TD-TC-024797.step2.moto-reversal.json<br>TC-024799 → TD-TC-024799.step1.moto-purchase.json, TD-TC-024799.step2.timeout-reversal.json<br>TC-024812 → TD-TC-024812.step1.auth-only.json, TD-TC-024812.step2.completion.json<br>TC-024825 → TD-TC-024825.step1.auth-only.json, TD-TC-024825.step2.completion.json<br>TC-024838 → TD-TC-024838.step1.auth-only.json, TD-TC-024838.step2.completion.json<br>TC-024851 → TD-TC-024851.step1.auth-only.json, TD-TC-024851.step2.completion.json<br>TC-024864 → TD-TC-024864.step1.auth-only.json, TD-TC-024864.step2.completion.json<br>TC-024876 → TD-TC-024876.step1.auth-only.json, TD-TC-024876.step2.completion.json<br>TC-024889 → TD-TC-024889.step1.moto-auth-only.json, TD-TC-024889.step2.completion.json<br>TC-024902 → TD-TC-024902.step1.moto-auth-only.json, TD-TC-024902.step2.completion.json<br>TC-024911 → TD-TC-024911.step1.return.json, TD-TC-024911.step2.void-return.json<br>TC-024920 → TD-TC-024920.step1.return.json, TD-TC-024920.step2.void-return.json<br>TC-024929 → TD-TC-024929.step1.return.json, TD-TC-024929.step2.void-return.json<br>TC-024938 → TD-TC-024938.step1.return.json, TD-TC-024938.step2.void-return.json<br>TC-024947 → TD-TC-024947.step1.return.json, TD-TC-024947.step2.void-return.json<br>TC-024955 → TD-TC-024955.step1.return.json, TD-TC-024955.step2.void-return.json<br>TC-025021 → TD-TC-025021.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024610** (BR30_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024610.step1.purchase.json`, `TD-TC-024610.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024610.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-024608`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br><br>**Conclusion:** second real terminal<br><br>**Recorded review:** `df927110`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/citi_proprietary/Citi_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024608** (BR30_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024608.step1.purchase.json`, `TD-TC-024608.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal

</td>
</tr>
</tbody>
</table>
