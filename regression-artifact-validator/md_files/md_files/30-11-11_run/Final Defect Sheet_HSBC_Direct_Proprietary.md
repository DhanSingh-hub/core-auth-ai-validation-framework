# Run Set 30-11-2026: Defect Sheet (HSBC Direct Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-354508f78a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `hsbc_direct_proprietary:main:20261201-153858-804840` (status `finalized`)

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

**Main:** [HSBC_Direct_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-41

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

42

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (28 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-41

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

42

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `hsbc_direct_proprietary@20261201-153858-804840`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-026732 → TD-TC-026732.step1.purchase.json, TD-TC-026732.step2.reversal.json<br>TC-026733 → TD-TC-026733.step1.purchase.json, TD-TC-026733.step2.reversal.json<br>TC-026734 → TD-TC-026734.step1.purchase.json, TD-TC-026734.step2.timeout-reversal.json<br>TC-026735 → TD-TC-026735.step1.purchase.json, TD-TC-026735.step2.timeout-reversal.json<br>TC-026740 → TD-TC-026740.step1.purchase.json, TD-TC-026740.step2.reversal.json<br>TC-026741 → TD-TC-026741.step1.purchase.json, TD-TC-026741.step2.timeout-reversal.json<br>TC-026742 → TD-TC-026742.step1.purchase.json, TD-TC-026742.step2.timeout-reversal.json, TD-TC-026742.step3.timeout-reversal.json<br>TC-026743 → TD-TC-026743.step1.purchase.json, TD-TC-026743.step2.timeout-reversal.json<br>TC-026744 → TD-TC-026744.step1.purchase.json, TD-TC-026744.step2.timeout-reversal.json<br>TC-026745 → TD-TC-026745.step1.purchase.json, TD-TC-026745.step2.timeout-reversal.json<br>TC-026746 → TD-TC-026746.step1.purchase.json, TD-TC-026746.step2.timeout-reversal.json, TD-TC-026746.step3.timeout-reversal.json, TD-TC-026746.step4.timeout-reversal.json<br>TC-026747 → TD-TC-026747.step1.purchase.json, TD-TC-026747.step2.reversal.json, TD-TC-026747.step3.totals.json<br>TC-026762 → TD-TC-026762.step1.purchase.json, TD-TC-026762.step2.reversal.json<br>TC-026763 → TD-TC-026763.step1.purchase.json, TD-TC-026763.step2.reversal.json<br>TC-026764 → TD-TC-026764.step1.purchase.json, TD-TC-026764.step2.timeout-reversal.json<br>TC-026765 → TD-TC-026765.step1.purchase.json, TD-TC-026765.step2.timeout-reversal.json<br>TC-026770 → TD-TC-026770.step1.purchase.json, TD-TC-026770.step2.reversal.json<br>TC-026771 → TD-TC-026771.step1.purchase.json, TD-TC-026771.step2.timeout-reversal.json<br>TC-026772 → TD-TC-026772.step1.purchase.json, TD-TC-026772.step2.timeout-reversal.json, TD-TC-026772.step3.timeout-reversal.json<br>TC-026773 → TD-TC-026773.step1.purchase.json, TD-TC-026773.step2.timeout-reversal.json<br>TC-026774 → TD-TC-026774.step1.purchase.json, TD-TC-026774.step2.timeout-reversal.json<br>TC-026775 → TD-TC-026775.step1.purchase.json, TD-TC-026775.step2.timeout-reversal.json<br>TC-026776 → TD-TC-026776.step1.purchase.json, TD-TC-026776.step2.timeout-reversal.json, TD-TC-026776.step3.timeout-reversal.json, TD-TC-026776.step4.timeout-reversal.json<br>TC-026777 → TD-TC-026777.step1.purchase.json, TD-TC-026777.step2.reversal.json, TD-TC-026777.step3.totals.json<br>TC-026792 → TD-TC-026792.step1.purchase.json, TD-TC-026792.step2.reversal.json<br>TC-026793 → TD-TC-026793.step1.purchase.json, TD-TC-026793.step2.reversal.json<br>TC-026794 → TD-TC-026794.step1.purchase.json, TD-TC-026794.step2.timeout-reversal.json<br>TC-026795 → TD-TC-026795.step1.purchase.json, TD-TC-026795.step2.timeout-reversal.json<br>TC-026798 → TD-TC-026798.step1.purchase.json, TD-TC-026798.step2.reversal.json<br>TC-026799 → TD-TC-026799.step1.purchase.json, TD-TC-026799.step2.timeout-reversal.json<br>TC-026800 → TD-TC-026800.step1.purchase.json, TD-TC-026800.step2.timeout-reversal.json, TD-TC-026800.step3.timeout-reversal.json<br>TC-026801 → TD-TC-026801.step1.purchase.json, TD-TC-026801.step2.timeout-reversal.json<br>TC-026802 → TD-TC-026802.step1.purchase.json, TD-TC-026802.step2.timeout-reversal.json<br>TC-026803 → TD-TC-026803.step1.purchase.json, TD-TC-026803.step2.timeout-reversal.json<br>TC-026804 → TD-TC-026804.step1.purchase.json, TD-TC-026804.step2.timeout-reversal.json, TD-TC-026804.step3.timeout-reversal.json, TD-TC-026804.step4.timeout-reversal.json<br>TC-026805 → TD-TC-026805.step1.purchase.json, TD-TC-026805.step2.reversal.json, TD-TC-026805.step3.totals.json<br>TC-026842 → TD-TC-026842.step1.moto-purchase.json, TD-TC-026842.step2.moto-reversal.json<br>TC-026844 → TD-TC-026844.step1.moto-purchase.json, TD-TC-026844.step2.moto-reversal.json<br>TC-026845 → TD-TC-026845.step1.moto-purchase.json, TD-TC-026845.step2.moto-reversal.json<br>TC-026846 → TD-TC-026846.step1.moto-purchase.json, TD-TC-026846.step2.timeout-reversal.json<br>TC-026847 → TD-TC-026847.step1.moto-purchase.json, TD-TC-026847.step2.timeout-reversal.json<br>TC-026849 → TD-TC-026849.step1.moto-purchase.json, TD-TC-026849.step2.moto-reversal.json<br>TC-026850 → TD-TC-026850.step1.moto-purchase.json, TD-TC-026850.step2.timeout-reversal.json<br>TC-026851 → TD-TC-026851.step1.moto-purchase.json, TD-TC-026851.step2.moto-reversal.json, TD-TC-026851.step3.moto-reversal.json<br>TC-026852 → TD-TC-026852.step1.moto-purchase.json, TD-TC-026852.step2.timeout-reversal.json, TD-TC-026852.step3.timeout-reversal.json<br>TC-026853 → TD-TC-026853.step1.moto-purchase.json, TD-TC-026853.step2.timeout-reversal.json<br>TC-026854 → TD-TC-026854.step1.moto-purchase.json, TD-TC-026854.step2.moto-reversal.json, TD-TC-026854.step3.totals.json<br>TC-026859 → TD-TC-026859.step1.moto-purchase.json, TD-TC-026859.step2.moto-reversal.json<br>TC-026860 → TD-TC-026860.step1.moto-purchase.json, TD-TC-026860.step2.moto-reversal.json<br>TC-026861 → TD-TC-026861.step1.moto-purchase.json, TD-TC-026861.step2.timeout-reversal.json<br>TC-026862 → TD-TC-026862.step1.moto-purchase.json, TD-TC-026862.step2.timeout-reversal.json<br>TC-026864 → TD-TC-026864.step1.moto-purchase.json, TD-TC-026864.step2.moto-reversal.json<br>TC-026865 → TD-TC-026865.step1.moto-purchase.json, TD-TC-026865.step2.timeout-reversal.json<br>TC-026866 → TD-TC-026866.step1.moto-purchase.json, TD-TC-026866.step2.moto-reversal.json, TD-TC-026866.step3.moto-reversal.json<br>TC-026867 → TD-TC-026867.step1.moto-purchase.json, TD-TC-026867.step2.timeout-reversal.json, TD-TC-026867.step3.timeout-reversal.json<br>TC-026868 → TD-TC-026868.step1.moto-purchase.json, TD-TC-026868.step2.timeout-reversal.json<br>TC-026869 → TD-TC-026869.step1.moto-purchase.json, TD-TC-026869.step2.moto-reversal.json, TD-TC-026869.step3.totals.json<br>TC-026903 → TD-TC-026903.step1.auth-only.json, TD-TC-026903.step2.completion.json, TD-TC-026903.step3.reversal.json<br>TC-026904 → TD-TC-026904.step1.auth-only.json, TD-TC-026904.step2.completion.json, TD-TC-026904.step3.timeout-reversal.json<br>TC-026916 → TD-TC-026916.step1.auth-only.json, TD-TC-026916.step2.completion.json, TD-TC-026916.step3.reversal.json<br>TC-026917 → TD-TC-026917.step1.auth-only.json, TD-TC-026917.step2.completion.json, TD-TC-026917.step3.timeout-reversal.json<br>TC-026929 → TD-TC-026929.step1.auth-only.json, TD-TC-026929.step2.completion.json, TD-TC-026929.step3.reversal.json<br>TC-026930 → TD-TC-026930.step1.auth-only.json, TD-TC-026930.step2.completion.json, TD-TC-026930.step3.timeout-reversal.json<br>TC-026991 → TD-TC-026991.step1.return.json, TD-TC-026991.step2.void-return.json<br>TC-026992 → TD-TC-026992.step1.return.json, TD-TC-026992.step2.void-return.json<br>TC-026993 → TD-TC-026993.step1.return.json, TD-TC-026993.step2.void-return.json<br>TC-026994 → TD-TC-026994.step1.return.json, TD-TC-026994.step2.void-return.json, TD-TC-026994.step3.void-return.json<br>TC-026995 → TD-TC-026995.step1.return.json, TD-TC-026995.step2.void-return.json, TD-TC-026995.step3.totals.json<br>TC-027000 → TD-TC-027000.step1.return.json, TD-TC-027000.step2.void-return.json<br>TC-027001 → TD-TC-027001.step1.return.json, TD-TC-027001.step2.void-return.json<br>TC-027002 → TD-TC-027002.step1.return.json, TD-TC-027002.step2.void-return.json<br>TC-027003 → TD-TC-027003.step1.return.json, TD-TC-027003.step2.void-return.json, TD-TC-027003.step3.void-return.json<br>TC-027004 → TD-TC-027004.step1.return.json, TD-TC-027004.step2.void-return.json, TD-TC-027004.step3.totals.json<br>TC-027009 → TD-TC-027009.step1.return.json, TD-TC-027009.step2.void-return.json<br>TC-027010 → TD-TC-027010.step1.return.json, TD-TC-027010.step2.void-return.json<br>TC-027011 → TD-TC-027011.step1.return.json, TD-TC-027011.step2.void-return.json<br>TC-027012 → TD-TC-027012.step1.return.json, TD-TC-027012.step2.void-return.json, TD-TC-027012.step3.void-return.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027060 → TD-TC-027060.step1.purchase.json, TD-TC-027060.step2.reversal.json, TD-TC-027060.step3.reversal.json<br>TC-027063 → TD-TC-027063.step1.purchase.json, TD-TC-027063.step2.reversal.json, TD-TC-027063.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-026732.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (3009)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026732** (BR35_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026732.step1.purchase.json`, `TD-TC-026732.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026732.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569052975148746`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`267321`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026732.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5569052975148746`**<br>• **Card Discretionary Block Data** = **`0930`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`E3GVFU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-026732.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0930' (September 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3009'; the file repeats '0930', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0930` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3009` - the expiry as YYMM (the original's MMYY `0930` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (3009)<br><br>**Check by hand:** step 2, [TD-TC-026732.step2.reversal.json line 15](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026732.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026881 → TD-TC-026881.step1.auth-only.json, TD-TC-026881.step2.completion.json, TD-TC-026881.step3.totals.json<br>TC-026882 → TD-TC-026882.step1.auth-only.json, TD-TC-026882.step2.totals.json<br>TC-026894 → TD-TC-026894.step1.auth-only.json, TD-TC-026894.step2.completion.json, TD-TC-026894.step3.totals.json<br>TC-026895 → TD-TC-026895.step1.auth-only.json, TD-TC-026895.step2.totals.json<br>TC-026907 → TD-TC-026907.step1.auth-only.json, TD-TC-026907.step2.completion.json, TD-TC-026907.step3.totals.json<br>TC-026908 → TD-TC-026908.step1.auth-only.json, TD-TC-026908.step2.totals.json<br>TC-026920 → TD-TC-026920.step1.auth-only.json, TD-TC-026920.step2.completion.json, TD-TC-026920.step3.totals.json<br>TC-026921 → TD-TC-026921.step1.auth-only.json, TD-TC-026921.step2.totals.json<br>TC-026933 → TD-TC-026933.step1.auth-only.json, TD-TC-026933.step2.completion.json, TD-TC-026933.step3.totals.json<br>TC-026934 → TD-TC-026934.step1.auth-only.json, TD-TC-026934.step2.totals.json<br>TC-026945 → TD-TC-026945.step1.auth-only.json, TD-TC-026945.step2.completion.json, TD-TC-026945.step3.totals.json<br>TC-026946 → TD-TC-026946.step1.auth-only.json, TD-TC-026946.step2.totals.json<br>TC-026954 → TD-TC-026954.step1.moto-auth-only.json, TD-TC-026954.step2.completion.json, TD-TC-026954.step3.totals.json<br>TC-026955 → TD-TC-026955.step1.moto-auth-only.json, TD-TC-026955.step2.totals.json<br>TC-026967 → TD-TC-026967.step1.moto-auth-only.json, TD-TC-026967.step2.completion.json, TD-TC-026967.step3.totals.json<br>TC-026968 → TD-TC-026968.step1.moto-auth-only.json, TD-TC-026968.step2.totals.json<br>TC-026977 → TD-TC-026977.step1.return.json, TD-TC-026977.step2.void-return.json, TD-TC-026977.step3.totals.json<br>TC-026986 → TD-TC-026986.step1.return.json, TD-TC-026986.step2.void-return.json, TD-TC-026986.step3.totals.json<br>TC-026995 → TD-TC-026995.step1.return.json, TD-TC-026995.step2.void-return.json, TD-TC-026995.step3.totals.json<br>TC-027004 → TD-TC-027004.step1.return.json, TD-TC-027004.step2.void-return.json, TD-TC-027004.step3.totals.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027021 → TD-TC-027021.step1.return.json, TD-TC-027021.step2.void-return.json, TD-TC-027021.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026881** (BR35_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-026881.step1.auth-only.json`, `TD-TC-026881.step2.completion.json`, `TD-TC-026881.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026881.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5560940611400464`**<br>• **Card Discretionary Block Data** = **`30011018045090866610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`268811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026881.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560940611400464`**<br>• **Card Discretionary Block Data** = **`3001`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`268811`**<br>• **Approval Number** = **`FHS0GY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-026881.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`YID7QJ0B`**<br>• **Software Version** = **`Z6CDEBNP`**<br>• **Firmware Version** = **`UM4KUGMC`**<br>• **Sequence Number** = **`268812`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-026881.step3.totals.json line 5](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026881.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-026671 → TD-TC-026671.step1.purchase.json, TD-TC-026671.step2.reversal.json<br>TC-026672 → TD-TC-026672.step1.purchase.json, TD-TC-026672.step2.timeout-reversal.json<br>TC-026673 → TD-TC-026673.step1.purchase.json, TD-TC-026673.step2.timeout-reversal.json<br>TC-026680 → TD-TC-026680.step1.purchase.json, TD-TC-026680.step2.timeout-reversal.json, TD-TC-026680.step3.timeout-reversal.json<br>TC-026681 → TD-TC-026681.step1.purchase.json, TD-TC-026681.step2.timeout-reversal.json<br>TC-026691 → TD-TC-026691.json<br>TC-026702 → TD-TC-026702.step1.purchase.json, TD-TC-026702.step2.reversal.json<br>TC-026703 → TD-TC-026703.step1.purchase.json, TD-TC-026703.step2.reversal.json<br>TC-026704 → TD-TC-026704.step1.purchase.json, TD-TC-026704.step2.timeout-reversal.json<br>TC-026705 → TD-TC-026705.step1.purchase.json, TD-TC-026705.step2.timeout-reversal.json<br>TC-026712 → TD-TC-026712.step1.purchase.json, TD-TC-026712.step2.timeout-reversal.json, TD-TC-026712.step3.timeout-reversal.json<br>TC-026713 → TD-TC-026713.step1.purchase.json, TD-TC-026713.step2.timeout-reversal.json<br>TC-026732 → TD-TC-026732.step1.purchase.json, TD-TC-026732.step2.reversal.json<br>TC-026733 → TD-TC-026733.step1.purchase.json, TD-TC-026733.step2.reversal.json<br>TC-026734 → TD-TC-026734.step1.purchase.json, TD-TC-026734.step2.timeout-reversal.json<br>TC-026735 → TD-TC-026735.step1.purchase.json, TD-TC-026735.step2.timeout-reversal.json<br>TC-026742 → TD-TC-026742.step1.purchase.json, TD-TC-026742.step2.timeout-reversal.json, TD-TC-026742.step3.timeout-reversal.json<br>TC-026743 → TD-TC-026743.step1.purchase.json, TD-TC-026743.step2.timeout-reversal.json<br>TC-026762 → TD-TC-026762.step1.purchase.json, TD-TC-026762.step2.reversal.json<br>TC-026763 → TD-TC-026763.step1.purchase.json, TD-TC-026763.step2.reversal.json<br>TC-026764 → TD-TC-026764.step1.purchase.json, TD-TC-026764.step2.timeout-reversal.json<br>TC-026765 → TD-TC-026765.step1.purchase.json, TD-TC-026765.step2.timeout-reversal.json<br>TC-026772 → TD-TC-026772.step1.purchase.json, TD-TC-026772.step2.timeout-reversal.json, TD-TC-026772.step3.timeout-reversal.json<br>TC-026773 → TD-TC-026773.step1.purchase.json, TD-TC-026773.step2.timeout-reversal.json<br>TC-026792 → TD-TC-026792.step1.purchase.json, TD-TC-026792.step2.reversal.json<br>TC-026793 → TD-TC-026793.step1.purchase.json, TD-TC-026793.step2.reversal.json<br>TC-026794 → TD-TC-026794.step1.purchase.json, TD-TC-026794.step2.timeout-reversal.json<br>TC-026795 → TD-TC-026795.step1.purchase.json, TD-TC-026795.step2.timeout-reversal.json<br>TC-026800 → TD-TC-026800.step1.purchase.json, TD-TC-026800.step2.timeout-reversal.json, TD-TC-026800.step3.timeout-reversal.json<br>TC-026801 → TD-TC-026801.step1.purchase.json, TD-TC-026801.step2.timeout-reversal.json<br>TC-026822 → TD-TC-026822.step1.purchase.json, TD-TC-026822.step2.reversal.json<br>TC-026823 → TD-TC-026823.step1.purchase.json, TD-TC-026823.step2.reversal.json<br>TC-026824 → TD-TC-026824.step1.purchase.json, TD-TC-026824.step2.timeout-reversal.json<br>TC-026825 → TD-TC-026825.step1.purchase.json, TD-TC-026825.step2.timeout-reversal.json<br>TC-026832 → TD-TC-026832.step1.purchase.json, TD-TC-026832.step2.timeout-reversal.json, TD-TC-026832.step3.timeout-reversal.json<br>TC-026833 → TD-TC-026833.step1.purchase.json, TD-TC-026833.step2.timeout-reversal.json<br>TC-026844 → TD-TC-026844.step1.moto-purchase.json, TD-TC-026844.step2.moto-reversal.json<br>TC-026845 → TD-TC-026845.step1.moto-purchase.json, TD-TC-026845.step2.moto-reversal.json<br>TC-026846 → TD-TC-026846.step1.moto-purchase.json, TD-TC-026846.step2.timeout-reversal.json<br>TC-026847 → TD-TC-026847.step1.moto-purchase.json, TD-TC-026847.step2.timeout-reversal.json<br>TC-026851 → TD-TC-026851.step1.moto-purchase.json, TD-TC-026851.step2.moto-reversal.json, TD-TC-026851.step3.moto-reversal.json<br>TC-026852 → TD-TC-026852.step1.moto-purchase.json, TD-TC-026852.step2.timeout-reversal.json, TD-TC-026852.step3.timeout-reversal.json<br>TC-026859 → TD-TC-026859.step1.moto-purchase.json, TD-TC-026859.step2.moto-reversal.json<br>TC-026860 → TD-TC-026860.step1.moto-purchase.json, TD-TC-026860.step2.moto-reversal.json<br>TC-026861 → TD-TC-026861.step1.moto-purchase.json, TD-TC-026861.step2.timeout-reversal.json<br>TC-026862 → TD-TC-026862.step1.moto-purchase.json, TD-TC-026862.step2.timeout-reversal.json<br>TC-026866 → TD-TC-026866.step1.moto-purchase.json, TD-TC-026866.step2.moto-reversal.json, TD-TC-026866.step3.moto-reversal.json<br>TC-026867 → TD-TC-026867.step1.moto-purchase.json, TD-TC-026867.step2.timeout-reversal.json, TD-TC-026867.step3.timeout-reversal.json<br>TC-026874 → TD-TC-026874.step1.auth-only.json, TD-TC-026874.step2.completion.json<br>TC-026875 → TD-TC-026875.step1.auth-only.json, TD-TC-026875.step2.completion.json<br>TC-026884 → TD-TC-026884.step1.auth-only.json, TD-TC-026884.step2.completion.json<br>TC-026887 → TD-TC-026887.step1.auth-only.json, TD-TC-026887.step2.completion.json<br>TC-026888 → TD-TC-026888.step1.auth-only.json, TD-TC-026888.step2.completion.json<br>TC-026897 → TD-TC-026897.step1.auth-only.json, TD-TC-026897.step2.completion.json<br>TC-026900 → TD-TC-026900.step1.auth-only.json, TD-TC-026900.step2.completion.json<br>TC-026901 → TD-TC-026901.step1.auth-only.json, TD-TC-026901.step2.completion.json<br>TC-026910 → TD-TC-026910.step1.auth-only.json, TD-TC-026910.step2.completion.json<br>TC-026913 → TD-TC-026913.step1.auth-only.json, TD-TC-026913.step2.completion.json<br>TC-026914 → TD-TC-026914.step1.auth-only.json, TD-TC-026914.step2.completion.json<br>TC-026923 → TD-TC-026923.step1.auth-only.json, TD-TC-026923.step2.completion.json<br>TC-026926 → TD-TC-026926.step1.auth-only.json, TD-TC-026926.step2.completion.json<br>TC-026927 → TD-TC-026927.step1.auth-only.json, TD-TC-026927.step2.completion.json<br>TC-026935 → TD-TC-026935.step1.auth-only.json, TD-TC-026935.step2.completion.json<br>TC-026938 → TD-TC-026938.step1.auth-only.json, TD-TC-026938.step2.completion.json<br>TC-026939 → TD-TC-026939.step1.auth-only.json, TD-TC-026939.step2.completion.json<br>TC-026948 → TD-TC-026948.step1.auth-only.json, TD-TC-026948.step2.completion.json<br>TC-026951 → TD-TC-026951.step1.moto-auth-only.json, TD-TC-026951.step2.completion.json<br>TC-026952 → TD-TC-026952.step1.moto-auth-only.json, TD-TC-026952.step2.completion.json<br>TC-026957 → TD-TC-026957.step1.moto-auth-only.json, TD-TC-026957.step2.completion.json<br>TC-026959 → TD-TC-026959.json<br>TC-026960 → TD-TC-026960.json<br>TC-026961 → TD-TC-026961.json<br>TC-026962 → TD-TC-026962.json<br>TC-026964 → TD-TC-026964.step1.moto-auth-only.json, TD-TC-026964.step2.completion.json<br>TC-026965 → TD-TC-026965.step1.moto-auth-only.json, TD-TC-026965.step2.completion.json<br>TC-026969 → TD-TC-026969.step1.moto-auth-only.json, TD-TC-026969.step2.completion.json<br>TC-026973 → TD-TC-026973.step1.return.json, TD-TC-026973.step2.void-return.json<br>TC-026974 → TD-TC-026974.step1.return.json, TD-TC-026974.step2.void-return.json<br>TC-026976 → TD-TC-026976.step1.return.json, TD-TC-026976.step2.void-return.json, TD-TC-026976.step3.void-return.json<br>TC-026982 → TD-TC-026982.step1.return.json, TD-TC-026982.step2.void-return.json<br>TC-026983 → TD-TC-026983.step1.return.json, TD-TC-026983.step2.void-return.json<br>TC-026985 → TD-TC-026985.step1.return.json, TD-TC-026985.step2.void-return.json, TD-TC-026985.step3.void-return.json<br>TC-026991 → TD-TC-026991.step1.return.json, TD-TC-026991.step2.void-return.json<br>TC-026992 → TD-TC-026992.step1.return.json, TD-TC-026992.step2.void-return.json<br>TC-026994 → TD-TC-026994.step1.return.json, TD-TC-026994.step2.void-return.json, TD-TC-026994.step3.void-return.json<br>TC-027000 → TD-TC-027000.step1.return.json, TD-TC-027000.step2.void-return.json<br>TC-027001 → TD-TC-027001.step1.return.json, TD-TC-027001.step2.void-return.json<br>TC-027003 → TD-TC-027003.step1.return.json, TD-TC-027003.step2.void-return.json, TD-TC-027003.step3.void-return.json<br>TC-027009 → TD-TC-027009.step1.return.json, TD-TC-027009.step2.void-return.json<br>TC-027010 → TD-TC-027010.step1.return.json, TD-TC-027010.step2.void-return.json<br>TC-027012 → TD-TC-027012.step1.return.json, TD-TC-027012.step2.void-return.json, TD-TC-027012.step3.void-return.json<br>TC-027017 → TD-TC-027017.step1.return.json, TD-TC-027017.step2.void-return.json<br>TC-027018 → TD-TC-027018.step1.return.json, TD-TC-027018.step2.void-return.json<br>TC-027020 → TD-TC-027020.step1.return.json, TD-TC-027020.step2.void-return.json, TD-TC-027020.step3.void-return.json<br>TC-027054 → TD-TC-027054.step1.purchase.json, TD-TC-027054.step2.reversal.json, TD-TC-027054.step3.reversal.json<br>TC-027057 → TD-TC-027057.step1.purchase.json, TD-TC-027057.step2.reversal.json, TD-TC-027057.step3.reversal.json<br>TC-027060 → TD-TC-027060.step1.purchase.json, TD-TC-027060.step2.reversal.json, TD-TC-027060.step3.reversal.json<br>TC-027063 → TD-TC-027063.step1.purchase.json, TD-TC-027063.step2.reversal.json, TD-TC-027063.step3.reversal.json<br>TC-027066 → TD-TC-027066.step1.purchase.json, TD-TC-027066.step2.reversal.json, TD-TC-027066.step3.reversal.json<br>TC-027083 → TD-TC-027083.json<br>TC-027084 → TD-TC-027084.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026670.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026671** (BR35_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026671.step1.purchase.json`, `TD-TC-026671.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026671.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5533694048324110`**<br>• **Card Discretionary Block Data** = **`27011017361321702110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026671.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533694048324110`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266711`**<br>• **Approval Number** = **`9XP3IZ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-026671.step1.purchase.json line 10](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026671.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026792 → TD-TC-026792.step1.purchase.json, TD-TC-026792.step2.reversal.json<br>TC-026793 → TD-TC-026793.step1.purchase.json, TD-TC-026793.step2.reversal.json<br>TC-026794 → TD-TC-026794.step1.purchase.json, TD-TC-026794.step2.timeout-reversal.json<br>TC-026795 → TD-TC-026795.step1.purchase.json, TD-TC-026795.step2.timeout-reversal.json<br>TC-026800 → TD-TC-026800.step1.purchase.json, TD-TC-026800.step2.timeout-reversal.json, TD-TC-026800.step3.timeout-reversal.json<br>TC-026801 → TD-TC-026801.step1.purchase.json, TD-TC-026801.step2.timeout-reversal.json<br>TC-026859 → TD-TC-026859.step1.moto-purchase.json, TD-TC-026859.step2.moto-reversal.json<br>TC-026860 → TD-TC-026860.step1.moto-purchase.json, TD-TC-026860.step2.moto-reversal.json<br>TC-026861 → TD-TC-026861.step1.moto-purchase.json, TD-TC-026861.step2.timeout-reversal.json<br>TC-026862 → TD-TC-026862.step1.moto-purchase.json, TD-TC-026862.step2.timeout-reversal.json<br>TC-026866 → TD-TC-026866.step1.moto-purchase.json, TD-TC-026866.step2.moto-reversal.json, TD-TC-026866.step3.moto-reversal.json<br>TC-026867 → TD-TC-026867.step1.moto-purchase.json, TD-TC-026867.step2.timeout-reversal.json, TD-TC-026867.step3.timeout-reversal.json<br>TC-026926 → TD-TC-026926.step1.auth-only.json, TD-TC-026926.step2.completion.json<br>TC-026927 → TD-TC-026927.step1.auth-only.json, TD-TC-026927.step2.completion.json<br>TC-026935 → TD-TC-026935.step1.auth-only.json, TD-TC-026935.step2.completion.json<br>TC-026964 → TD-TC-026964.step1.moto-auth-only.json, TD-TC-026964.step2.completion.json<br>TC-026965 → TD-TC-026965.step1.moto-auth-only.json, TD-TC-026965.step2.completion.json<br>TC-026969 → TD-TC-026969.step1.moto-auth-only.json, TD-TC-026969.step2.completion.json<br>TC-027009 → TD-TC-027009.step1.return.json, TD-TC-027009.step2.void-return.json<br>TC-027010 → TD-TC-027010.step1.return.json, TD-TC-027010.step2.void-return.json<br>TC-027012 → TD-TC-027012.step1.return.json, TD-TC-027012.step2.void-return.json, TD-TC-027012.step3.void-return.json<br>TC-027083 → TD-TC-027083.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026792** (BR35_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026792.step1.purchase.json`, `TD-TC-026792.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026792.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5565312926034666`**<br>• **Card Discretionary Block Data** = **`0230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`267921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-026792.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5565312926034666`**<br>• **Card Discretionary Block Data** = **`0230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`WROJMZ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-026792.step1.purchase.json line 27](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026792.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-027083 → TD-TC-027083.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027083** (BR35_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-027083.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5568488672317351`**<br>• **Card Discretionary Block Data** = **`0232`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-027083.json line 27](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-027083.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-027085 → TD-TC-027085.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027085** (BR35_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-027085.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5560985905318526`**<br>• **Card Discretionary Block Data** = **`30081016192945922910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`270851`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-027085.json line 24](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-027085.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-026660 → TD-TC-026660.json<br>TC-026661 → TD-TC-026661.json<br>TC-026662 → TD-TC-026662.json<br>TC-026663 → TD-TC-026663.json<br>TC-026664 → TD-TC-026664.json<br>TC-026666 → TD-TC-026666.json<br>TC-026667 → TD-TC-026667.json<br>TC-026668 → TD-TC-026668.json<br>TC-026669 → TD-TC-026669.json<br>TC-026674 → TD-TC-026674.json<br>TC-026676 → TD-TC-026676.json<br>TC-026677 → TD-TC-026677.json<br>TC-026678 → TD-TC-026678.step1.purchase.json, TD-TC-026678.step2.reversal.json<br>TC-026679 → TD-TC-026679.step1.purchase.json, TD-TC-026679.step2.timeout-reversal.json<br>TC-026682 → TD-TC-026682.step1.purchase.json, TD-TC-026682.step2.timeout-reversal.json<br>TC-026683 → TD-TC-026683.step1.purchase.json, TD-TC-026683.step2.timeout-reversal.json<br>TC-026684 → TD-TC-026684.step1.purchase.json, TD-TC-026684.step2.timeout-reversal.json, TD-TC-026684.step3.timeout-reversal.json, TD-TC-026684.step4.timeout-reversal.json<br>TC-026685 → TD-TC-026685.step1.purchase.json, TD-TC-026685.step2.reversal.json, TD-TC-026685.step3.totals.json<br>TC-026686 → TD-TC-026686.step1.purchase.json, TD-TC-026686.step2.totals.json<br>TC-026687 → TD-TC-026687.json<br>TC-026688 → TD-TC-026688.json<br>TC-026690 → TD-TC-026690.json<br>TC-026692 → TD-TC-026692.json<br>TC-026693 → TD-TC-026693.json<br>TC-026694 → TD-TC-026694.json<br>TC-026695 → TD-TC-026695.json<br>TC-026696 → TD-TC-026696.json<br>TC-026698 → TD-TC-026698.json<br>TC-026699 → TD-TC-026699.json<br>TC-026700 → TD-TC-026700.json<br>TC-026701 → TD-TC-026701.json<br>TC-026706 → TD-TC-026706.json<br>TC-026708 → TD-TC-026708.json<br>TC-026709 → TD-TC-026709.json<br>TC-026710 → TD-TC-026710.step1.purchase.json, TD-TC-026710.step2.reversal.json<br>TC-026711 → TD-TC-026711.step1.purchase.json, TD-TC-026711.step2.timeout-reversal.json<br>TC-026714 → TD-TC-026714.step1.purchase.json, TD-TC-026714.step2.timeout-reversal.json<br>TC-026715 → TD-TC-026715.step1.purchase.json, TD-TC-026715.step2.timeout-reversal.json<br>TC-026716 → TD-TC-026716.step1.purchase.json, TD-TC-026716.step2.timeout-reversal.json, TD-TC-026716.step3.timeout-reversal.json, TD-TC-026716.step4.timeout-reversal.json<br>TC-026717 → TD-TC-026717.step1.purchase.json, TD-TC-026717.step2.reversal.json, TD-TC-026717.step3.totals.json<br>TC-026718 → TD-TC-026718.step1.purchase.json, TD-TC-026718.step2.totals.json<br>TC-026719 → TD-TC-026719.json<br>TC-026720 → TD-TC-026720.json<br>TC-026722 → TD-TC-026722.json<br>TC-026723 → TD-TC-026723.json<br>TC-026724 → TD-TC-026724.json<br>TC-026725 → TD-TC-026725.json<br>TC-026726 → TD-TC-026726.json<br>TC-026728 → TD-TC-026728.json<br>TC-026729 → TD-TC-026729.json<br>TC-026730 → TD-TC-026730.json<br>TC-026731 → TD-TC-026731.json<br>TC-026736 → TD-TC-026736.json<br>TC-026738 → TD-TC-026738.json<br>TC-026739 → TD-TC-026739.json<br>TC-026740 → TD-TC-026740.step1.purchase.json, TD-TC-026740.step2.reversal.json<br>TC-026741 → TD-TC-026741.step1.purchase.json, TD-TC-026741.step2.timeout-reversal.json<br>TC-026744 → TD-TC-026744.step1.purchase.json, TD-TC-026744.step2.timeout-reversal.json<br>TC-026745 → TD-TC-026745.step1.purchase.json, TD-TC-026745.step2.timeout-reversal.json<br>TC-026746 → TD-TC-026746.step1.purchase.json, TD-TC-026746.step2.timeout-reversal.json, TD-TC-026746.step3.timeout-reversal.json, TD-TC-026746.step4.timeout-reversal.json<br>TC-026747 → TD-TC-026747.step1.purchase.json, TD-TC-026747.step2.reversal.json, TD-TC-026747.step3.totals.json<br>TC-026748 → TD-TC-026748.step1.purchase.json, TD-TC-026748.step2.totals.json<br>TC-026749 → TD-TC-026749.json<br>TC-026750 → TD-TC-026750.json<br>TC-026752 → TD-TC-026752.json<br>TC-026753 → TD-TC-026753.json<br>TC-026754 → TD-TC-026754.json<br>TC-026755 → TD-TC-026755.json<br>TC-026756 → TD-TC-026756.json<br>TC-026758 → TD-TC-026758.json<br>TC-026759 → TD-TC-026759.json<br>TC-026760 → TD-TC-026760.json<br>TC-026761 → TD-TC-026761.json<br>TC-026766 → TD-TC-026766.json<br>TC-026768 → TD-TC-026768.json<br>TC-026769 → TD-TC-026769.json<br>TC-026770 → TD-TC-026770.step1.purchase.json, TD-TC-026770.step2.reversal.json<br>TC-026771 → TD-TC-026771.step1.purchase.json, TD-TC-026771.step2.timeout-reversal.json<br>TC-026774 → TD-TC-026774.step1.purchase.json, TD-TC-026774.step2.timeout-reversal.json<br>TC-026775 → TD-TC-026775.step1.purchase.json, TD-TC-026775.step2.timeout-reversal.json<br>TC-026776 → TD-TC-026776.step1.purchase.json, TD-TC-026776.step2.timeout-reversal.json, TD-TC-026776.step3.timeout-reversal.json, TD-TC-026776.step4.timeout-reversal.json<br>TC-026777 → TD-TC-026777.step1.purchase.json, TD-TC-026777.step2.reversal.json, TD-TC-026777.step3.totals.json<br>TC-026778 → TD-TC-026778.step1.purchase.json, TD-TC-026778.step2.totals.json<br>TC-026779 → TD-TC-026779.json<br>TC-026780 → TD-TC-026780.json<br>TC-026782 → TD-TC-026782.json<br>TC-026783 → TD-TC-026783.json<br>TC-026784 → TD-TC-026784.json<br>TC-026785 → TD-TC-026785.json<br>TC-026786 → TD-TC-026786.json<br>TC-026788 → TD-TC-026788.json<br>TC-026789 → TD-TC-026789.json<br>TC-026790 → TD-TC-026790.json<br>TC-026791 → TD-TC-026791.json<br>TC-026796 → TD-TC-026796.json<br>TC-026797 → TD-TC-026797.json<br>TC-026798 → TD-TC-026798.step1.purchase.json, TD-TC-026798.step2.reversal.json<br>TC-026799 → TD-TC-026799.step1.purchase.json, TD-TC-026799.step2.timeout-reversal.json<br>TC-026802 → TD-TC-026802.step1.purchase.json, TD-TC-026802.step2.timeout-reversal.json<br>TC-026803 → TD-TC-026803.step1.purchase.json, TD-TC-026803.step2.timeout-reversal.json<br>TC-026804 → TD-TC-026804.step1.purchase.json, TD-TC-026804.step2.timeout-reversal.json, TD-TC-026804.step3.timeout-reversal.json, TD-TC-026804.step4.timeout-reversal.json<br>TC-026805 → TD-TC-026805.step1.purchase.json, TD-TC-026805.step2.reversal.json, TD-TC-026805.step3.totals.json<br>TC-026806 → TD-TC-026806.step1.purchase.json, TD-TC-026806.step2.totals.json<br>TC-026807 → TD-TC-026807.json<br>TC-026808 → TD-TC-026808.json<br>TC-026811 → TD-TC-026811.json<br>TC-026812 → TD-TC-026812.json<br>TC-026813 → TD-TC-026813.json<br>TC-026814 → TD-TC-026814.json<br>TC-026815 → TD-TC-026815.json<br>TC-026816 → TD-TC-026816.json<br>TC-026818 → TD-TC-026818.json<br>TC-026819 → TD-TC-026819.json<br>TC-026820 → TD-TC-026820.json<br>TC-026821 → TD-TC-026821.json<br>TC-026826 → TD-TC-026826.json<br>TC-026828 → TD-TC-026828.json<br>TC-026829 → TD-TC-026829.json<br>TC-026830 → TD-TC-026830.step1.purchase.json, TD-TC-026830.step2.reversal.json<br>TC-026831 → TD-TC-026831.step1.purchase.json, TD-TC-026831.step2.timeout-reversal.json<br>TC-026834 → TD-TC-026834.step1.purchase.json, TD-TC-026834.step2.timeout-reversal.json<br>TC-026835 → TD-TC-026835.step1.purchase.json, TD-TC-026835.step2.timeout-reversal.json<br>TC-026836 → TD-TC-026836.step1.purchase.json, TD-TC-026836.step2.timeout-reversal.json, TD-TC-026836.step3.timeout-reversal.json, TD-TC-026836.step4.timeout-reversal.json<br>TC-026837 → TD-TC-026837.step1.purchase.json, TD-TC-026837.step2.reversal.json, TD-TC-026837.step3.totals.json<br>TC-026838 → TD-TC-026838.step1.purchase.json, TD-TC-026838.step2.totals.json<br>TC-026839 → TD-TC-026839.json<br>TC-026840 → TD-TC-026840.json<br>TC-026842 → TD-TC-026842.step1.moto-purchase.json, TD-TC-026842.step2.moto-reversal.json<br>TC-026843 → TD-TC-026843.json<br>TC-026848 → TD-TC-026848.json<br>TC-026849 → TD-TC-026849.step1.moto-purchase.json, TD-TC-026849.step2.moto-reversal.json<br>TC-026850 → TD-TC-026850.step1.moto-purchase.json, TD-TC-026850.step2.timeout-reversal.json<br>TC-026853 → TD-TC-026853.step1.moto-purchase.json, TD-TC-026853.step2.timeout-reversal.json<br>TC-026854 → TD-TC-026854.step1.moto-purchase.json, TD-TC-026854.step2.moto-reversal.json, TD-TC-026854.step3.totals.json<br>TC-026855 → TD-TC-026855.step1.moto-purchase.json, TD-TC-026855.step2.totals.json<br>TC-026858 → TD-TC-026858.json<br>TC-026863 → TD-TC-026863.json<br>TC-026864 → TD-TC-026864.step1.moto-purchase.json, TD-TC-026864.step2.moto-reversal.json<br>TC-026865 → TD-TC-026865.step1.moto-purchase.json, TD-TC-026865.step2.timeout-reversal.json<br>TC-026868 → TD-TC-026868.step1.moto-purchase.json, TD-TC-026868.step2.timeout-reversal.json<br>TC-026869 → TD-TC-026869.step1.moto-purchase.json, TD-TC-026869.step2.moto-reversal.json, TD-TC-026869.step3.totals.json<br>TC-026870 → TD-TC-026870.step1.moto-purchase.json, TD-TC-026870.step2.totals.json<br>TC-026872 → TD-TC-026872.step1.auth-only.json, TD-TC-026872.step2.completion.json<br>TC-026873 → TD-TC-026873.json<br>TC-026876 → TD-TC-026876.step1.auth-only.json, TD-TC-026876.step2.completion.json<br>TC-026877 → TD-TC-026877.step1.auth-only.json, TD-TC-026877.step2.completion.json, TD-TC-026877.step3.reversal.json<br>TC-026878 → TD-TC-026878.step1.auth-only.json, TD-TC-026878.step2.completion.json, TD-TC-026878.step3.timeout-reversal.json<br>TC-026879 → TD-TC-026879.step1.auth-only.json, TD-TC-026879.step2.completion.json<br>TC-026880 → TD-TC-026880.step1.auth-only.json, TD-TC-026880.step2.completion.json<br>TC-026881 → TD-TC-026881.step1.auth-only.json, TD-TC-026881.step2.completion.json, TD-TC-026881.step3.totals.json<br>TC-026882 → TD-TC-026882.step1.auth-only.json, TD-TC-026882.step2.totals.json<br>TC-026886 → TD-TC-026886.json<br>TC-026889 → TD-TC-026889.step1.auth-only.json, TD-TC-026889.step2.completion.json<br>TC-026890 → TD-TC-026890.step1.auth-only.json, TD-TC-026890.step2.completion.json, TD-TC-026890.step3.reversal.json<br>TC-026891 → TD-TC-026891.step1.auth-only.json, TD-TC-026891.step2.completion.json, TD-TC-026891.step3.timeout-reversal.json<br>TC-026892 → TD-TC-026892.step1.auth-only.json, TD-TC-026892.step2.completion.json<br>TC-026893 → TD-TC-026893.step1.auth-only.json, TD-TC-026893.step2.completion.json<br>TC-026894 → TD-TC-026894.step1.auth-only.json, TD-TC-026894.step2.completion.json, TD-TC-026894.step3.totals.json<br>TC-026895 → TD-TC-026895.step1.auth-only.json, TD-TC-026895.step2.totals.json<br>TC-026899 → TD-TC-026899.json<br>TC-026902 → TD-TC-026902.step1.auth-only.json, TD-TC-026902.step2.completion.json<br>TC-026903 → TD-TC-026903.step1.auth-only.json, TD-TC-026903.step2.completion.json, TD-TC-026903.step3.reversal.json<br>TC-026904 → TD-TC-026904.step1.auth-only.json, TD-TC-026904.step2.completion.json, TD-TC-026904.step3.timeout-reversal.json<br>TC-026905 → TD-TC-026905.step1.auth-only.json, TD-TC-026905.step2.completion.json<br>TC-026906 → TD-TC-026906.step1.auth-only.json, TD-TC-026906.step2.completion.json<br>TC-026907 → TD-TC-026907.step1.auth-only.json, TD-TC-026907.step2.completion.json, TD-TC-026907.step3.totals.json<br>TC-026908 → TD-TC-026908.step1.auth-only.json, TD-TC-026908.step2.totals.json<br>TC-026912 → TD-TC-026912.json<br>TC-026915 → TD-TC-026915.step1.auth-only.json, TD-TC-026915.step2.completion.json<br>TC-026916 → TD-TC-026916.step1.auth-only.json, TD-TC-026916.step2.completion.json, TD-TC-026916.step3.reversal.json<br>TC-026917 → TD-TC-026917.step1.auth-only.json, TD-TC-026917.step2.completion.json, TD-TC-026917.step3.timeout-reversal.json<br>TC-026918 → TD-TC-026918.step1.auth-only.json, TD-TC-026918.step2.completion.json<br>TC-026919 → TD-TC-026919.step1.auth-only.json, TD-TC-026919.step2.completion.json<br>TC-026920 → TD-TC-026920.step1.auth-only.json, TD-TC-026920.step2.completion.json, TD-TC-026920.step3.totals.json<br>TC-026921 → TD-TC-026921.step1.auth-only.json, TD-TC-026921.step2.totals.json<br>TC-026925 → TD-TC-026925.json<br>TC-026928 → TD-TC-026928.step1.auth-only.json, TD-TC-026928.step2.completion.json<br>TC-026929 → TD-TC-026929.step1.auth-only.json, TD-TC-026929.step2.completion.json, TD-TC-026929.step3.reversal.json<br>TC-026930 → TD-TC-026930.step1.auth-only.json, TD-TC-026930.step2.completion.json, TD-TC-026930.step3.timeout-reversal.json<br>TC-026931 → TD-TC-026931.step1.auth-only.json, TD-TC-026931.step2.completion.json<br>TC-026932 → TD-TC-026932.step1.auth-only.json, TD-TC-026932.step2.completion.json<br>TC-026933 → TD-TC-026933.step1.auth-only.json, TD-TC-026933.step2.completion.json, TD-TC-026933.step3.totals.json<br>TC-026934 → TD-TC-026934.step1.auth-only.json, TD-TC-026934.step2.totals.json<br>TC-026937 → TD-TC-026937.json<br>TC-026940 → TD-TC-026940.step1.auth-only.json, TD-TC-026940.step2.completion.json<br>TC-026941 → TD-TC-026941.step1.auth-only.json, TD-TC-026941.step2.completion.json, TD-TC-026941.step3.reversal.json<br>TC-026942 → TD-TC-026942.step1.auth-only.json, TD-TC-026942.step2.completion.json, TD-TC-026942.step3.timeout-reversal.json<br>TC-026943 → TD-TC-026943.step1.auth-only.json, TD-TC-026943.step2.completion.json<br>TC-026944 → TD-TC-026944.step1.auth-only.json, TD-TC-026944.step2.completion.json<br>TC-026945 → TD-TC-026945.step1.auth-only.json, TD-TC-026945.step2.completion.json, TD-TC-026945.step3.totals.json<br>TC-026946 → TD-TC-026946.step1.auth-only.json, TD-TC-026946.step2.totals.json<br>TC-026950 → TD-TC-026950.json<br>TC-026953 → TD-TC-026953.step1.moto-auth-only.json, TD-TC-026953.step2.completion.json<br>TC-026954 → TD-TC-026954.step1.moto-auth-only.json, TD-TC-026954.step2.completion.json, TD-TC-026954.step3.totals.json<br>TC-026955 → TD-TC-026955.step1.moto-auth-only.json, TD-TC-026955.step2.totals.json<br>TC-026963 → TD-TC-026963.json<br>TC-026966 → TD-TC-026966.step1.moto-auth-only.json, TD-TC-026966.step2.completion.json<br>TC-026967 → TD-TC-026967.step1.moto-auth-only.json, TD-TC-026967.step2.completion.json, TD-TC-026967.step3.totals.json<br>TC-026968 → TD-TC-026968.step1.moto-auth-only.json, TD-TC-026968.step2.totals.json<br>TC-026971 → TD-TC-026971.step1.return.json, TD-TC-026971.step2.void-return.json<br>TC-026972 → TD-TC-026972.json<br>TC-026975 → TD-TC-026975.step1.return.json, TD-TC-026975.step2.void-return.json<br>TC-026977 → TD-TC-026977.step1.return.json, TD-TC-026977.step2.void-return.json, TD-TC-026977.step3.totals.json<br>TC-026978 → TD-TC-026978.step1.return.json, TD-TC-026978.step2.totals.json<br>TC-026981 → TD-TC-026981.json<br>TC-026984 → TD-TC-026984.step1.return.json, TD-TC-026984.step2.void-return.json<br>TC-026986 → TD-TC-026986.step1.return.json, TD-TC-026986.step2.void-return.json, TD-TC-026986.step3.totals.json<br>TC-026987 → TD-TC-026987.step1.return.json, TD-TC-026987.step2.totals.json<br>TC-026990 → TD-TC-026990.json<br>TC-026993 → TD-TC-026993.step1.return.json, TD-TC-026993.step2.void-return.json<br>TC-026995 → TD-TC-026995.step1.return.json, TD-TC-026995.step2.void-return.json, TD-TC-026995.step3.totals.json<br>TC-026996 → TD-TC-026996.step1.return.json, TD-TC-026996.step2.totals.json<br>TC-026999 → TD-TC-026999.json<br>TC-027002 → TD-TC-027002.step1.return.json, TD-TC-027002.step2.void-return.json<br>TC-027004 → TD-TC-027004.step1.return.json, TD-TC-027004.step2.void-return.json, TD-TC-027004.step3.totals.json<br>TC-027005 → TD-TC-027005.step1.return.json, TD-TC-027005.step2.totals.json<br>TC-027008 → TD-TC-027008.json<br>TC-027011 → TD-TC-027011.step1.return.json, TD-TC-027011.step2.void-return.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027014 → TD-TC-027014.step1.return.json, TD-TC-027014.step2.totals.json<br>TC-027016 → TD-TC-027016.json<br>TC-027019 → TD-TC-027019.step1.return.json, TD-TC-027019.step2.void-return.json<br>TC-027021 → TD-TC-027021.step1.return.json, TD-TC-027021.step2.void-return.json, TD-TC-027021.step3.totals.json<br>TC-027022 → TD-TC-027022.step1.return.json, TD-TC-027022.step2.totals.json<br>TC-027025 → TD-TC-027025.json<br>TC-027026 → TD-TC-027026.step1.account-verification.json, TD-TC-027026.step2.totals.json<br>TC-027029 → TD-TC-027029.json<br>TC-027030 → TD-TC-027030.step1.account-verification.json, TD-TC-027030.step2.totals.json<br>TC-027033 → TD-TC-027033.json<br>TC-027034 → TD-TC-027034.step1.account-verification.json, TD-TC-027034.step2.totals.json<br>TC-027037 → TD-TC-027037.json<br>TC-027038 → TD-TC-027038.step1.account-verification.json, TD-TC-027038.step2.totals.json<br>TC-027041 → TD-TC-027041.json<br>TC-027042 → TD-TC-027042.step1.account-verification.json, TD-TC-027042.step2.totals.json<br>TC-027044 → TD-TC-027044.json<br>TC-027045 → TD-TC-027045.step1.account-verification.json, TD-TC-027045.step2.totals.json<br>TC-027048 → TD-TC-027048.json<br>TC-027049 → TD-TC-027049.json<br>TC-027050 → TD-TC-027050.json<br>TC-027051 → TD-TC-027051.json<br>TC-027052 → TD-TC-027052.json<br>TC-027053 → TD-TC-027053.json<br>TC-027056 → TD-TC-027056.json<br>TC-027059 → TD-TC-027059.json<br>TC-027062 → TD-TC-027062.json<br>TC-027065 → TD-TC-027065.json<br>TC-027068 → TD-TC-027068.json<br>TC-027070 → TD-TC-027070.json<br>TC-027072 → TD-TC-027072.json<br>TC-027074 → TD-TC-027074.json<br>TC-027076 → TD-TC-027076.json<br>TC-027078 → TD-TC-027078.json<br>TC-027079 → TD-TC-027079.json<br>TC-027080 → TD-TC-027080.json<br>TC-027081 → TD-TC-027081.json<br>TC-027082 → TD-TC-027082.json<br>TC-027089 → TD-TC-027089.json<br>TC-027090 → TD-TC-027090.json<br>TC-027091 → TD-TC-027091.json<br>TC-027092 → TD-TC-027092.json<br>TC-027093 → TD-TC-027093.json<br>TC-027094 → TD-TC-027094.json<br>TC-027095 → TD-TC-027095.json<br>TC-027096 → TD-TC-027096.json<br>TC-027097 → TD-TC-027097.json<br>TC-027098 → TD-TC-027098.json<br>TC-027099 → TD-TC-027099.json<br>TC-027100 → TD-TC-027100.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026659.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026660** (BR35_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026660.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5560994663661044`**<br>• **Card Discretionary Block Data** = **`29051017815480968710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-026660.json line 10](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026660.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-026782 → TD-TC-026782.json<br>TC-026783 → TD-TC-026783.json<br>TC-026784 → TD-TC-026784.json<br>TC-026785 → TD-TC-026785.json<br>TC-026786 → TD-TC-026786.json<br>TC-026788 → TD-TC-026788.json<br>TC-026789 → TD-TC-026789.json<br>TC-026790 → TD-TC-026790.json<br>TC-026791 → TD-TC-026791.json<br>TC-026796 → TD-TC-026796.json<br>TC-026797 → TD-TC-026797.json<br>TC-026798 → TD-TC-026798.step1.purchase.json, TD-TC-026798.step2.reversal.json<br>TC-026799 → TD-TC-026799.step1.purchase.json, TD-TC-026799.step2.timeout-reversal.json<br>TC-026802 → TD-TC-026802.step1.purchase.json, TD-TC-026802.step2.timeout-reversal.json<br>TC-026803 → TD-TC-026803.step1.purchase.json, TD-TC-026803.step2.timeout-reversal.json<br>TC-026804 → TD-TC-026804.step1.purchase.json, TD-TC-026804.step2.timeout-reversal.json, TD-TC-026804.step3.timeout-reversal.json, TD-TC-026804.step4.timeout-reversal.json<br>TC-026805 → TD-TC-026805.step1.purchase.json, TD-TC-026805.step2.reversal.json, TD-TC-026805.step3.totals.json<br>TC-026806 → TD-TC-026806.step1.purchase.json, TD-TC-026806.step2.totals.json<br>TC-026807 → TD-TC-026807.json<br>TC-026808 → TD-TC-026808.json<br>TC-026811 → TD-TC-026811.json<br>TC-026858 → TD-TC-026858.json<br>TC-026863 → TD-TC-026863.json<br>TC-026864 → TD-TC-026864.step1.moto-purchase.json, TD-TC-026864.step2.moto-reversal.json<br>TC-026865 → TD-TC-026865.step1.moto-purchase.json, TD-TC-026865.step2.timeout-reversal.json<br>TC-026868 → TD-TC-026868.step1.moto-purchase.json, TD-TC-026868.step2.timeout-reversal.json<br>TC-026869 → TD-TC-026869.step1.moto-purchase.json, TD-TC-026869.step2.moto-reversal.json, TD-TC-026869.step3.totals.json<br>TC-026870 → TD-TC-026870.step1.moto-purchase.json, TD-TC-026870.step2.totals.json<br>TC-026925 → TD-TC-026925.json<br>TC-026928 → TD-TC-026928.step1.auth-only.json, TD-TC-026928.step2.completion.json<br>TC-026929 → TD-TC-026929.step1.auth-only.json, TD-TC-026929.step2.completion.json, TD-TC-026929.step3.reversal.json<br>TC-026930 → TD-TC-026930.step1.auth-only.json, TD-TC-026930.step2.completion.json, TD-TC-026930.step3.timeout-reversal.json<br>TC-026931 → TD-TC-026931.step1.auth-only.json, TD-TC-026931.step2.completion.json<br>TC-026932 → TD-TC-026932.step1.auth-only.json, TD-TC-026932.step2.completion.json<br>TC-026933 → TD-TC-026933.step1.auth-only.json, TD-TC-026933.step2.completion.json, TD-TC-026933.step3.totals.json<br>TC-026934 → TD-TC-026934.step1.auth-only.json, TD-TC-026934.step2.totals.json<br>TC-026963 → TD-TC-026963.json<br>TC-026966 → TD-TC-026966.step1.moto-auth-only.json, TD-TC-026966.step2.completion.json<br>TC-026967 → TD-TC-026967.step1.moto-auth-only.json, TD-TC-026967.step2.completion.json, TD-TC-026967.step3.totals.json<br>TC-026968 → TD-TC-026968.step1.moto-auth-only.json, TD-TC-026968.step2.totals.json<br>TC-027008 → TD-TC-027008.json<br>TC-027011 → TD-TC-027011.step1.return.json, TD-TC-027011.step2.void-return.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027014 → TD-TC-027014.step1.return.json, TD-TC-027014.step2.totals.json<br>TC-027041 → TD-TC-027041.json<br>TC-027042 → TD-TC-027042.step1.account-verification.json, TD-TC-027042.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533403249175028`**<br>• **Card Discretionary Block Data** = **`0230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`267821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-026782.json line 27](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026782.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-026686 → TD-TC-026686.step1.purchase.json, TD-TC-026686.step2.totals.json<br>TC-026718 → TD-TC-026718.step1.purchase.json, TD-TC-026718.step2.totals.json<br>TC-026748 → TD-TC-026748.step1.purchase.json, TD-TC-026748.step2.totals.json<br>TC-026778 → TD-TC-026778.step1.purchase.json, TD-TC-026778.step2.totals.json<br>TC-026806 → TD-TC-026806.step1.purchase.json, TD-TC-026806.step2.totals.json<br>TC-026838 → TD-TC-026838.step1.purchase.json, TD-TC-026838.step2.totals.json<br>TC-026855 → TD-TC-026855.step1.moto-purchase.json, TD-TC-026855.step2.totals.json<br>TC-026870 → TD-TC-026870.step1.moto-purchase.json, TD-TC-026870.step2.totals.json<br>TC-026881 → TD-TC-026881.step1.auth-only.json, TD-TC-026881.step2.completion.json, TD-TC-026881.step3.totals.json<br>TC-026882 → TD-TC-026882.step1.auth-only.json, TD-TC-026882.step2.totals.json<br>TC-026894 → TD-TC-026894.step1.auth-only.json, TD-TC-026894.step2.completion.json, TD-TC-026894.step3.totals.json<br>TC-026895 → TD-TC-026895.step1.auth-only.json, TD-TC-026895.step2.totals.json<br>TC-026907 → TD-TC-026907.step1.auth-only.json, TD-TC-026907.step2.completion.json, TD-TC-026907.step3.totals.json<br>TC-026908 → TD-TC-026908.step1.auth-only.json, TD-TC-026908.step2.totals.json<br>TC-026920 → TD-TC-026920.step1.auth-only.json, TD-TC-026920.step2.completion.json, TD-TC-026920.step3.totals.json<br>TC-026921 → TD-TC-026921.step1.auth-only.json, TD-TC-026921.step2.totals.json<br>TC-026933 → TD-TC-026933.step1.auth-only.json, TD-TC-026933.step2.completion.json, TD-TC-026933.step3.totals.json<br>TC-026934 → TD-TC-026934.step1.auth-only.json, TD-TC-026934.step2.totals.json<br>TC-026945 → TD-TC-026945.step1.auth-only.json, TD-TC-026945.step2.completion.json, TD-TC-026945.step3.totals.json<br>TC-026946 → TD-TC-026946.step1.auth-only.json, TD-TC-026946.step2.totals.json<br>TC-026954 → TD-TC-026954.step1.moto-auth-only.json, TD-TC-026954.step2.completion.json, TD-TC-026954.step3.totals.json<br>TC-026955 → TD-TC-026955.step1.moto-auth-only.json, TD-TC-026955.step2.totals.json<br>TC-026967 → TD-TC-026967.step1.moto-auth-only.json, TD-TC-026967.step2.completion.json, TD-TC-026967.step3.totals.json<br>TC-026968 → TD-TC-026968.step1.moto-auth-only.json, TD-TC-026968.step2.totals.json<br>TC-026977 → TD-TC-026977.step1.return.json, TD-TC-026977.step2.void-return.json, TD-TC-026977.step3.totals.json<br>TC-026978 → TD-TC-026978.step1.return.json, TD-TC-026978.step2.totals.json<br>TC-026986 → TD-TC-026986.step1.return.json, TD-TC-026986.step2.void-return.json, TD-TC-026986.step3.totals.json<br>TC-026987 → TD-TC-026987.step1.return.json, TD-TC-026987.step2.totals.json<br>TC-026995 → TD-TC-026995.step1.return.json, TD-TC-026995.step2.void-return.json, TD-TC-026995.step3.totals.json<br>TC-026996 → TD-TC-026996.step1.return.json, TD-TC-026996.step2.totals.json<br>TC-027004 → TD-TC-027004.step1.return.json, TD-TC-027004.step2.void-return.json, TD-TC-027004.step3.totals.json<br>TC-027005 → TD-TC-027005.step1.return.json, TD-TC-027005.step2.totals.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027014 → TD-TC-027014.step1.return.json, TD-TC-027014.step2.totals.json<br>TC-027021 → TD-TC-027021.step1.return.json, TD-TC-027021.step2.void-return.json, TD-TC-027021.step3.totals.json<br>TC-027022 → TD-TC-027022.step1.return.json, TD-TC-027022.step2.totals.json<br>TC-027026 → TD-TC-027026.step1.account-verification.json, TD-TC-027026.step2.totals.json<br>TC-027030 → TD-TC-027030.step1.account-verification.json, TD-TC-027030.step2.totals.json<br>TC-027034 → TD-TC-027034.step1.account-verification.json, TD-TC-027034.step2.totals.json<br>TC-027038 → TD-TC-027038.step1.account-verification.json, TD-TC-027038.step2.totals.json<br>TC-027042 → TD-TC-027042.step1.account-verification.json, TD-TC-027042.step2.totals.json<br>TC-027045 → TD-TC-027045.step1.account-verification.json, TD-TC-027045.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026686** (BR35_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-026686.step1.purchase.json`, `TD-TC-026686.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026686.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561240067618886`**<br>• **Card Discretionary Block Data** = **`28051019026531410110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026686.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`60JA5WSK`**<br>• **Software Version** = **`T5NXTDN8`**<br>• **Firmware Version** = **`F1589P3Z`**<br>• **Sequence Number** = **`266862`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-026686.step2.totals.json line 20](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026686.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-026690 → TD-TC-026690.json<br>TC-027090 → TD-TC-027090.json<br>TC-027096 → TD-TC-027096.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026690** (BR35_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-026690.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5532379779617814`**<br>• **Card Discretionary Block Data** = **`2909`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-026690.json line 23](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_data/TD-TC-026690.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-026678 → TD-TC-026678.step1.purchase.json, TD-TC-026678.step2.reversal.json<br>TC-026679 → TD-TC-026679.step1.purchase.json, TD-TC-026679.step2.timeout-reversal.json<br>TC-026680 → TD-TC-026680.step1.purchase.json, TD-TC-026680.step2.timeout-reversal.json, TD-TC-026680.step3.timeout-reversal.json<br>TC-026682 → TD-TC-026682.step1.purchase.json, TD-TC-026682.step2.timeout-reversal.json<br>TC-026683 → TD-TC-026683.step1.purchase.json, TD-TC-026683.step2.timeout-reversal.json<br>TC-026684 → TD-TC-026684.step1.purchase.json, TD-TC-026684.step2.timeout-reversal.json, TD-TC-026684.step3.timeout-reversal.json, TD-TC-026684.step4.timeout-reversal.json<br>TC-026685 → TD-TC-026685.step1.purchase.json, TD-TC-026685.step2.reversal.json, TD-TC-026685.step3.totals.json<br>TC-026690 → TD-TC-026690.json<br>TC-026710 → TD-TC-026710.step1.purchase.json, TD-TC-026710.step2.reversal.json<br>TC-026711 → TD-TC-026711.step1.purchase.json, TD-TC-026711.step2.timeout-reversal.json<br>TC-026712 → TD-TC-026712.step1.purchase.json, TD-TC-026712.step2.timeout-reversal.json, TD-TC-026712.step3.timeout-reversal.json<br>TC-026714 → TD-TC-026714.step1.purchase.json, TD-TC-026714.step2.timeout-reversal.json<br>TC-026715 → TD-TC-026715.step1.purchase.json, TD-TC-026715.step2.timeout-reversal.json<br>TC-026716 → TD-TC-026716.step1.purchase.json, TD-TC-026716.step2.timeout-reversal.json, TD-TC-026716.step3.timeout-reversal.json, TD-TC-026716.step4.timeout-reversal.json<br>TC-026717 → TD-TC-026717.step1.purchase.json, TD-TC-026717.step2.reversal.json, TD-TC-026717.step3.totals.json<br>TC-026740 → TD-TC-026740.step1.purchase.json, TD-TC-026740.step2.reversal.json<br>TC-026741 → TD-TC-026741.step1.purchase.json, TD-TC-026741.step2.timeout-reversal.json<br>TC-026742 → TD-TC-026742.step1.purchase.json, TD-TC-026742.step2.timeout-reversal.json, TD-TC-026742.step3.timeout-reversal.json<br>TC-026744 → TD-TC-026744.step1.purchase.json, TD-TC-026744.step2.timeout-reversal.json<br>TC-026745 → TD-TC-026745.step1.purchase.json, TD-TC-026745.step2.timeout-reversal.json<br>TC-026746 → TD-TC-026746.step1.purchase.json, TD-TC-026746.step2.timeout-reversal.json, TD-TC-026746.step3.timeout-reversal.json, TD-TC-026746.step4.timeout-reversal.json<br>TC-026747 → TD-TC-026747.step1.purchase.json, TD-TC-026747.step2.reversal.json, TD-TC-026747.step3.totals.json<br>TC-026770 → TD-TC-026770.step1.purchase.json, TD-TC-026770.step2.reversal.json<br>TC-026771 → TD-TC-026771.step1.purchase.json, TD-TC-026771.step2.timeout-reversal.json<br>TC-026772 → TD-TC-026772.step1.purchase.json, TD-TC-026772.step2.timeout-reversal.json, TD-TC-026772.step3.timeout-reversal.json<br>TC-026774 → TD-TC-026774.step1.purchase.json, TD-TC-026774.step2.timeout-reversal.json<br>TC-026775 → TD-TC-026775.step1.purchase.json, TD-TC-026775.step2.timeout-reversal.json<br>TC-026776 → TD-TC-026776.step1.purchase.json, TD-TC-026776.step2.timeout-reversal.json, TD-TC-026776.step3.timeout-reversal.json, TD-TC-026776.step4.timeout-reversal.json<br>TC-026777 → TD-TC-026777.step1.purchase.json, TD-TC-026777.step2.reversal.json, TD-TC-026777.step3.totals.json<br>TC-026798 → TD-TC-026798.step1.purchase.json, TD-TC-026798.step2.reversal.json<br>TC-026799 → TD-TC-026799.step1.purchase.json, TD-TC-026799.step2.timeout-reversal.json<br>TC-026800 → TD-TC-026800.step1.purchase.json, TD-TC-026800.step2.timeout-reversal.json, TD-TC-026800.step3.timeout-reversal.json<br>TC-026802 → TD-TC-026802.step1.purchase.json, TD-TC-026802.step2.timeout-reversal.json<br>TC-026803 → TD-TC-026803.step1.purchase.json, TD-TC-026803.step2.timeout-reversal.json<br>TC-026804 → TD-TC-026804.step1.purchase.json, TD-TC-026804.step2.timeout-reversal.json, TD-TC-026804.step3.timeout-reversal.json, TD-TC-026804.step4.timeout-reversal.json<br>TC-026805 → TD-TC-026805.step1.purchase.json, TD-TC-026805.step2.reversal.json, TD-TC-026805.step3.totals.json<br>TC-026830 → TD-TC-026830.step1.purchase.json, TD-TC-026830.step2.reversal.json<br>TC-026831 → TD-TC-026831.step1.purchase.json, TD-TC-026831.step2.timeout-reversal.json<br>TC-026832 → TD-TC-026832.step1.purchase.json, TD-TC-026832.step2.timeout-reversal.json, TD-TC-026832.step3.timeout-reversal.json<br>TC-026834 → TD-TC-026834.step1.purchase.json, TD-TC-026834.step2.timeout-reversal.json<br>TC-026835 → TD-TC-026835.step1.purchase.json, TD-TC-026835.step2.timeout-reversal.json<br>TC-026836 → TD-TC-026836.step1.purchase.json, TD-TC-026836.step2.timeout-reversal.json, TD-TC-026836.step3.timeout-reversal.json, TD-TC-026836.step4.timeout-reversal.json<br>TC-026837 → TD-TC-026837.step1.purchase.json, TD-TC-026837.step2.reversal.json, TD-TC-026837.step3.totals.json<br>TC-026842 → TD-TC-026842.step1.moto-purchase.json, TD-TC-026842.step2.moto-reversal.json<br>TC-026849 → TD-TC-026849.step1.moto-purchase.json, TD-TC-026849.step2.moto-reversal.json<br>TC-026850 → TD-TC-026850.step1.moto-purchase.json, TD-TC-026850.step2.timeout-reversal.json<br>TC-026851 → TD-TC-026851.step1.moto-purchase.json, TD-TC-026851.step2.moto-reversal.json, TD-TC-026851.step3.moto-reversal.json<br>TC-026852 → TD-TC-026852.step1.moto-purchase.json, TD-TC-026852.step2.timeout-reversal.json, TD-TC-026852.step3.timeout-reversal.json<br>TC-026853 → TD-TC-026853.step1.moto-purchase.json, TD-TC-026853.step2.timeout-reversal.json<br>TC-026854 → TD-TC-026854.step1.moto-purchase.json, TD-TC-026854.step2.moto-reversal.json, TD-TC-026854.step3.totals.json<br>TC-026864 → TD-TC-026864.step1.moto-purchase.json, TD-TC-026864.step2.moto-reversal.json<br>TC-026865 → TD-TC-026865.step1.moto-purchase.json, TD-TC-026865.step2.timeout-reversal.json<br>TC-026866 → TD-TC-026866.step1.moto-purchase.json, TD-TC-026866.step2.moto-reversal.json, TD-TC-026866.step3.moto-reversal.json<br>TC-026867 → TD-TC-026867.step1.moto-purchase.json, TD-TC-026867.step2.timeout-reversal.json, TD-TC-026867.step3.timeout-reversal.json<br>TC-026868 → TD-TC-026868.step1.moto-purchase.json, TD-TC-026868.step2.timeout-reversal.json<br>TC-026869 → TD-TC-026869.step1.moto-purchase.json, TD-TC-026869.step2.moto-reversal.json, TD-TC-026869.step3.totals.json<br>TC-026877 → TD-TC-026877.step1.auth-only.json, TD-TC-026877.step2.completion.json, TD-TC-026877.step3.reversal.json<br>TC-026878 → TD-TC-026878.step1.auth-only.json, TD-TC-026878.step2.completion.json, TD-TC-026878.step3.timeout-reversal.json<br>TC-026890 → TD-TC-026890.step1.auth-only.json, TD-TC-026890.step2.completion.json, TD-TC-026890.step3.reversal.json<br>TC-026891 → TD-TC-026891.step1.auth-only.json, TD-TC-026891.step2.completion.json, TD-TC-026891.step3.timeout-reversal.json<br>TC-026903 → TD-TC-026903.step1.auth-only.json, TD-TC-026903.step2.completion.json, TD-TC-026903.step3.reversal.json<br>TC-026904 → TD-TC-026904.step1.auth-only.json, TD-TC-026904.step2.completion.json, TD-TC-026904.step3.timeout-reversal.json<br>TC-026916 → TD-TC-026916.step1.auth-only.json, TD-TC-026916.step2.completion.json, TD-TC-026916.step3.reversal.json<br>TC-026917 → TD-TC-026917.step1.auth-only.json, TD-TC-026917.step2.completion.json, TD-TC-026917.step3.timeout-reversal.json<br>TC-026929 → TD-TC-026929.step1.auth-only.json, TD-TC-026929.step2.completion.json, TD-TC-026929.step3.reversal.json<br>TC-026930 → TD-TC-026930.step1.auth-only.json, TD-TC-026930.step2.completion.json, TD-TC-026930.step3.timeout-reversal.json<br>TC-026941 → TD-TC-026941.step1.auth-only.json, TD-TC-026941.step2.completion.json, TD-TC-026941.step3.reversal.json<br>TC-026942 → TD-TC-026942.step1.auth-only.json, TD-TC-026942.step2.completion.json, TD-TC-026942.step3.timeout-reversal.json<br>TC-026971 → TD-TC-026971.step1.return.json, TD-TC-026971.step2.void-return.json<br>TC-026972 → TD-TC-026972.json<br>TC-026973 → TD-TC-026973.step1.return.json, TD-TC-026973.step2.void-return.json<br>TC-026974 → TD-TC-026974.step1.return.json, TD-TC-026974.step2.void-return.json<br>TC-026975 → TD-TC-026975.step1.return.json, TD-TC-026975.step2.void-return.json<br>TC-026976 → TD-TC-026976.step1.return.json, TD-TC-026976.step2.void-return.json, TD-TC-026976.step3.void-return.json<br>TC-026977 → TD-TC-026977.step1.return.json, TD-TC-026977.step2.void-return.json, TD-TC-026977.step3.totals.json<br>TC-026978 → TD-TC-026978.step1.return.json, TD-TC-026978.step2.totals.json<br>TC-026981 → TD-TC-026981.json<br>TC-026982 → TD-TC-026982.step1.return.json, TD-TC-026982.step2.void-return.json<br>TC-026983 → TD-TC-026983.step1.return.json, TD-TC-026983.step2.void-return.json<br>TC-026984 → TD-TC-026984.step1.return.json, TD-TC-026984.step2.void-return.json<br>TC-026985 → TD-TC-026985.step1.return.json, TD-TC-026985.step2.void-return.json, TD-TC-026985.step3.void-return.json<br>TC-026986 → TD-TC-026986.step1.return.json, TD-TC-026986.step2.void-return.json, TD-TC-026986.step3.totals.json<br>TC-026987 → TD-TC-026987.step1.return.json, TD-TC-026987.step2.totals.json<br>TC-026990 → TD-TC-026990.json<br>TC-026991 → TD-TC-026991.step1.return.json, TD-TC-026991.step2.void-return.json<br>TC-026992 → TD-TC-026992.step1.return.json, TD-TC-026992.step2.void-return.json<br>TC-026993 → TD-TC-026993.step1.return.json, TD-TC-026993.step2.void-return.json<br>TC-026994 → TD-TC-026994.step1.return.json, TD-TC-026994.step2.void-return.json, TD-TC-026994.step3.void-return.json<br>TC-026995 → TD-TC-026995.step1.return.json, TD-TC-026995.step2.void-return.json, TD-TC-026995.step3.totals.json<br>TC-026996 → TD-TC-026996.step1.return.json, TD-TC-026996.step2.totals.json<br>TC-026999 → TD-TC-026999.json<br>TC-027000 → TD-TC-027000.step1.return.json, TD-TC-027000.step2.void-return.json<br>TC-027001 → TD-TC-027001.step1.return.json, TD-TC-027001.step2.void-return.json<br>TC-027002 → TD-TC-027002.step1.return.json, TD-TC-027002.step2.void-return.json<br>TC-027003 → TD-TC-027003.step1.return.json, TD-TC-027003.step2.void-return.json, TD-TC-027003.step3.void-return.json<br>TC-027004 → TD-TC-027004.step1.return.json, TD-TC-027004.step2.void-return.json, TD-TC-027004.step3.totals.json<br>TC-027005 → TD-TC-027005.step1.return.json, TD-TC-027005.step2.totals.json<br>TC-027008 → TD-TC-027008.json<br>TC-027009 → TD-TC-027009.step1.return.json, TD-TC-027009.step2.void-return.json<br>TC-027010 → TD-TC-027010.step1.return.json, TD-TC-027010.step2.void-return.json<br>TC-027011 → TD-TC-027011.step1.return.json, TD-TC-027011.step2.void-return.json<br>TC-027012 → TD-TC-027012.step1.return.json, TD-TC-027012.step2.void-return.json, TD-TC-027012.step3.void-return.json<br>TC-027013 → TD-TC-027013.step1.return.json, TD-TC-027013.step2.void-return.json, TD-TC-027013.step3.totals.json<br>TC-027014 → TD-TC-027014.step1.return.json, TD-TC-027014.step2.totals.json<br>TC-027016 → TD-TC-027016.json<br>TC-027017 → TD-TC-027017.step1.return.json, TD-TC-027017.step2.void-return.json<br>TC-027018 → TD-TC-027018.step1.return.json, TD-TC-027018.step2.void-return.json<br>TC-027019 → TD-TC-027019.step1.return.json, TD-TC-027019.step2.void-return.json<br>TC-027020 → TD-TC-027020.step1.return.json, TD-TC-027020.step2.void-return.json, TD-TC-027020.step3.void-return.json<br>TC-027021 → TD-TC-027021.step1.return.json, TD-TC-027021.step2.void-return.json, TD-TC-027021.step3.totals.json<br>TC-027022 → TD-TC-027022.step1.return.json, TD-TC-027022.step2.totals.json<br>TC-027025 → TD-TC-027025.json<br>TC-027026 → TD-TC-027026.step1.account-verification.json, TD-TC-027026.step2.totals.json<br>TC-027029 → TD-TC-027029.json<br>TC-027030 → TD-TC-027030.step1.account-verification.json, TD-TC-027030.step2.totals.json<br>TC-027033 → TD-TC-027033.json<br>TC-027034 → TD-TC-027034.step1.account-verification.json, TD-TC-027034.step2.totals.json<br>TC-027037 → TD-TC-027037.json<br>TC-027038 → TD-TC-027038.step1.account-verification.json, TD-TC-027038.step2.totals.json<br>TC-027041 → TD-TC-027041.json<br>TC-027042 → TD-TC-027042.step1.account-verification.json, TD-TC-027042.step2.totals.json<br>TC-027044 → TD-TC-027044.json<br>TC-027045 → TD-TC-027045.step1.account-verification.json, TD-TC-027045.step2.totals.json<br>TC-027054 → TD-TC-027054.step1.purchase.json, TD-TC-027054.step2.reversal.json, TD-TC-027054.step3.reversal.json<br>TC-027057 → TD-TC-027057.step1.purchase.json, TD-TC-027057.step2.reversal.json, TD-TC-027057.step3.reversal.json<br>TC-027060 → TD-TC-027060.step1.purchase.json, TD-TC-027060.step2.reversal.json, TD-TC-027060.step3.reversal.json<br>TC-027063 → TD-TC-027063.step1.purchase.json, TD-TC-027063.step2.reversal.json, TD-TC-027063.step3.reversal.json<br>TC-027066 → TD-TC-027066.step1.purchase.json, TD-TC-027066.step2.reversal.json, TD-TC-027066.step3.reversal.json<br>TC-027078 → TD-TC-027078.json<br>TC-027079 → TD-TC-027079.json<br>TC-027080 → TD-TC-027080.json<br>TC-027081 → TD-TC-027081.json<br>TC-027082 → TD-TC-027082.json<br>TC-027090 → TD-TC-027090.json<br>TC-027096 → TD-TC-027096.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026659.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026678** (BR35_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-026678.step1.purchase.json`, `TD-TC-026678.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026678.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533029786892657`**<br>• **Card Discretionary Block Data** = **`27061018802962013110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026678.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533029786892657`**<br>• **Card Discretionary Block Data** = **`2706`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266781`**<br>• **Approval Number** = **`XPO97W`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026660 → TD-TC-026660.json<br>TC-026666 → TD-TC-026666.json<br>TC-026674 → TD-TC-026674.json<br>TC-026692 → TD-TC-026692.json<br>TC-026698 → TD-TC-026698.json<br>TC-026706 → TD-TC-026706.json<br>TC-026722 → TD-TC-026722.json<br>TC-026728 → TD-TC-026728.json<br>TC-026736 → TD-TC-026736.json<br>TC-026752 → TD-TC-026752.json<br>TC-026758 → TD-TC-026758.json<br>TC-026766 → TD-TC-026766.json<br>TC-026782 → TD-TC-026782.json<br>TC-026788 → TD-TC-026788.json<br>TC-026796 → TD-TC-026796.json<br>TC-026812 → TD-TC-026812.json<br>TC-026818 → TD-TC-026818.json<br>TC-026826 → TD-TC-026826.json<br>TC-027083 → TD-TC-027083.json<br>TC-027084 → TD-TC-027084.json<br>TC-027085 → TD-TC-027085.json<br>TC-027086 → TD-TC-027086.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026660** (BR35_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026660.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560994663661044`**<br>• **Card Discretionary Block Data** = **`29051017815480968710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/hsbc_direct_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `bdfe0beb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d1b47d40`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6d6b6156`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A7 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c94d56c1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `5fb91405`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `0137cee5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A8 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `8562f512`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `7dc316ca`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f1a7aea0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A9 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `aa826bfa`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `8646e9f6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `ce6b5fa3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A10 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `32e692bf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `85a72995`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `075df446`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A11 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `2333486b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `1aee97d1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c04555fb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A12 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `dffd9d5b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-026783`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d07ec9e7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026783** (BR35_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026783.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-026784`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026782: Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `a37a9b42`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026784** (BR35_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026784.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026782: Worklist main A13 (30-11): opened TD-TC-026782/783/784 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-026670`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-026670 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no HSBC Direct proprietary code - BUYPASS to confirm the card type<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `cedcf000`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026670** (BR35_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026670.step1.purchase.json`, `TD-TC-026670.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (card type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-026670 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no HSBC Direct proprietary code - BUYPASS to confirm the card type ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-026659`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-026659 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no HSBC Direct proprietary code - BUYPASS to confirm the card type<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `70ed93f2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026659** (BR35_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-026659.step1.purchase.json`, `TD-TC-026659.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (card type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-026659 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no HSBC Direct proprietary code - BUYPASS to confirm the card type ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-026951`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened TD-TC-026951 steps 1-2: step 1 TT B Mail/Phone Auth Only, step 2 TT 6 with Approval Number; the test case itself raises an SME question that the spec does not state this completion code (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `200d1dd6`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026951** (BR35_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026951.step1.moto-auth-only.json`, `TD-TC-026951.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Prompt Code Transaction Type`<br><br>**Step 2: What the test data sends / setup.** `6 (completion of Mail/Phone Auth Only, TT B)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-026951 steps 1-2: step 1 TT B Mail/Phone Auth Only, step 2 TT 6 with Approval Number; the test case itself raises an SME question that the spec does not state this completion code (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-026659`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-026659 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `2ccfda65`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026659** (BR35_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-026659.step1.purchase.json`, `TD-TC-026659.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-026659 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-026782`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-026782.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `89074d54`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026782** (BR35_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026782.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-026782.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-026881`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-026881.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `51bc1b16`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026881** (BR35_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-026881.step1.auth-only.json`, `TD-TC-026881.step2.completion.json`, `TD-TC-026881.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only PR bucket after Auth Only + Purchase/Capture` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-026881.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-026978`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-026978 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign of a negative net<br><br>**Recorded review:** `d2e27050`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026978** (BR35_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-026978.step1.return.json`, `TD-TC-026978.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `PR count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-026978 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign of a negative net

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-026673 → TD-TC-026673.step1.purchase.json, TD-TC-026673.step2.timeout-reversal.json<br>TC-026703 → TD-TC-026703.step1.purchase.json, TD-TC-026703.step2.reversal.json<br>TC-026705 → TD-TC-026705.step1.purchase.json, TD-TC-026705.step2.timeout-reversal.json<br>TC-026733 → TD-TC-026733.step1.purchase.json, TD-TC-026733.step2.reversal.json<br>TC-026735 → TD-TC-026735.step1.purchase.json, TD-TC-026735.step2.timeout-reversal.json<br>TC-026763 → TD-TC-026763.step1.purchase.json, TD-TC-026763.step2.reversal.json<br>TC-026765 → TD-TC-026765.step1.purchase.json, TD-TC-026765.step2.timeout-reversal.json<br>TC-026793 → TD-TC-026793.step1.purchase.json, TD-TC-026793.step2.reversal.json<br>TC-026795 → TD-TC-026795.step1.purchase.json, TD-TC-026795.step2.timeout-reversal.json<br>TC-026823 → TD-TC-026823.step1.purchase.json, TD-TC-026823.step2.reversal.json<br>TC-026825 → TD-TC-026825.step1.purchase.json, TD-TC-026825.step2.timeout-reversal.json<br>TC-026845 → TD-TC-026845.step1.moto-purchase.json, TD-TC-026845.step2.moto-reversal.json<br>TC-026847 → TD-TC-026847.step1.moto-purchase.json, TD-TC-026847.step2.timeout-reversal.json<br>TC-026860 → TD-TC-026860.step1.moto-purchase.json, TD-TC-026860.step2.moto-reversal.json<br>TC-026862 → TD-TC-026862.step1.moto-purchase.json, TD-TC-026862.step2.timeout-reversal.json<br>TC-026875 → TD-TC-026875.step1.auth-only.json, TD-TC-026875.step2.completion.json<br>TC-026888 → TD-TC-026888.step1.auth-only.json, TD-TC-026888.step2.completion.json<br>TC-026901 → TD-TC-026901.step1.auth-only.json, TD-TC-026901.step2.completion.json<br>TC-026914 → TD-TC-026914.step1.auth-only.json, TD-TC-026914.step2.completion.json<br>TC-026927 → TD-TC-026927.step1.auth-only.json, TD-TC-026927.step2.completion.json<br>TC-026939 → TD-TC-026939.step1.auth-only.json, TD-TC-026939.step2.completion.json<br>TC-026952 → TD-TC-026952.step1.moto-auth-only.json, TD-TC-026952.step2.completion.json<br>TC-026965 → TD-TC-026965.step1.moto-auth-only.json, TD-TC-026965.step2.completion.json<br>TC-026974 → TD-TC-026974.step1.return.json, TD-TC-026974.step2.void-return.json<br>TC-026983 → TD-TC-026983.step1.return.json, TD-TC-026983.step2.void-return.json<br>TC-026992 → TD-TC-026992.step1.return.json, TD-TC-026992.step2.void-return.json<br>TC-027001 → TD-TC-027001.step1.return.json, TD-TC-027001.step2.void-return.json<br>TC-027010 → TD-TC-027010.step1.return.json, TD-TC-027010.step2.void-return.json<br>TC-027018 → TD-TC-027018.step1.return.json, TD-TC-027018.step2.void-return.json<br>TC-027084 → TD-TC-027084.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026673** (BR35_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026673.step1.purchase.json`, `TD-TC-026673.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-026673.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Main**<br>`TC-026671`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-026671 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `43a7767e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_direct_proprietary/HSBC_Direct_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026671** (BR35_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 HSBC Direct Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026671.step1.purchase.json`, `TD-TC-026671.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-026671 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
