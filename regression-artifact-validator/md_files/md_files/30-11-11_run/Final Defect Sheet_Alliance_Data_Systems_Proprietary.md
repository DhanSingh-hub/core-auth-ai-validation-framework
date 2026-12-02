# Run Set 30-11-2026: Defect Sheet (Alliance Data Systems Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-e08ba745bc`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `alliance_data_systems_proprietary:main:20261130-221810-e3b963` (status `finalized`)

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

**Main:** [Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-27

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

28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

28

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `alliance_data_systems_proprietary@20261130-221810-e3b963`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-049701 → TD-TC-049701.step1.purchase.json, TD-TC-049701.step2.reversal.json<br>TC-049702 → TD-TC-049702.step1.purchase.json, TD-TC-049702.step2.reversal.json<br>TC-049703 → TD-TC-049703.step1.purchase.json, TD-TC-049703.step2.timeout-reversal.json<br>TC-049704 → TD-TC-049704.step1.purchase.json, TD-TC-049704.step2.timeout-reversal.json<br>TC-049709 → TD-TC-049709.step1.purchase.json, TD-TC-049709.step2.reversal.json<br>TC-049710 → TD-TC-049710.step1.purchase.json, TD-TC-049710.step2.timeout-reversal.json<br>TC-049711 → TD-TC-049711.step1.purchase.json, TD-TC-049711.step2.timeout-reversal.json, TD-TC-049711.step3.timeout-reversal.json<br>TC-049712 → TD-TC-049712.step1.purchase.json, TD-TC-049712.step2.timeout-reversal.json<br>TC-049713 → TD-TC-049713.step1.purchase.json, TD-TC-049713.step2.timeout-reversal.json<br>TC-049714 → TD-TC-049714.step1.purchase.json, TD-TC-049714.step2.timeout-reversal.json<br>TC-049715 → TD-TC-049715.step1.purchase.json, TD-TC-049715.step2.timeout-reversal.json, TD-TC-049715.step3.timeout-reversal.json, TD-TC-049715.step4.timeout-reversal.json<br>TC-049716 → TD-TC-049716.step1.purchase.json, TD-TC-049716.step2.reversal.json, TD-TC-049716.step3.totals.json<br>TC-049731 → TD-TC-049731.step1.purchase.json, TD-TC-049731.step2.reversal.json<br>TC-049732 → TD-TC-049732.step1.purchase.json, TD-TC-049732.step2.reversal.json<br>TC-049733 → TD-TC-049733.step1.purchase.json, TD-TC-049733.step2.timeout-reversal.json<br>TC-049734 → TD-TC-049734.step1.purchase.json, TD-TC-049734.step2.timeout-reversal.json<br>TC-049739 → TD-TC-049739.step1.purchase.json, TD-TC-049739.step2.reversal.json<br>TC-049740 → TD-TC-049740.step1.purchase.json, TD-TC-049740.step2.timeout-reversal.json<br>TC-049741 → TD-TC-049741.step1.purchase.json, TD-TC-049741.step2.timeout-reversal.json, TD-TC-049741.step3.timeout-reversal.json<br>TC-049742 → TD-TC-049742.step1.purchase.json, TD-TC-049742.step2.timeout-reversal.json<br>TC-049743 → TD-TC-049743.step1.purchase.json, TD-TC-049743.step2.timeout-reversal.json<br>TC-049744 → TD-TC-049744.step1.purchase.json, TD-TC-049744.step2.timeout-reversal.json<br>TC-049745 → TD-TC-049745.step1.purchase.json, TD-TC-049745.step2.timeout-reversal.json, TD-TC-049745.step3.timeout-reversal.json, TD-TC-049745.step4.timeout-reversal.json<br>TC-049746 → TD-TC-049746.step1.purchase.json, TD-TC-049746.step2.reversal.json, TD-TC-049746.step3.totals.json<br>TC-049761 → TD-TC-049761.step1.purchase.json, TD-TC-049761.step2.reversal.json<br>TC-049762 → TD-TC-049762.step1.purchase.json, TD-TC-049762.step2.reversal.json<br>TC-049763 → TD-TC-049763.step1.purchase.json, TD-TC-049763.step2.timeout-reversal.json<br>TC-049764 → TD-TC-049764.step1.purchase.json, TD-TC-049764.step2.timeout-reversal.json<br>TC-049767 → TD-TC-049767.step1.purchase.json, TD-TC-049767.step2.reversal.json<br>TC-049768 → TD-TC-049768.step1.purchase.json, TD-TC-049768.step2.timeout-reversal.json<br>TC-049769 → TD-TC-049769.step1.purchase.json, TD-TC-049769.step2.timeout-reversal.json, TD-TC-049769.step3.timeout-reversal.json<br>TC-049770 → TD-TC-049770.step1.purchase.json, TD-TC-049770.step2.timeout-reversal.json<br>TC-049771 → TD-TC-049771.step1.purchase.json, TD-TC-049771.step2.timeout-reversal.json<br>TC-049772 → TD-TC-049772.step1.purchase.json, TD-TC-049772.step2.timeout-reversal.json<br>TC-049773 → TD-TC-049773.step1.purchase.json, TD-TC-049773.step2.timeout-reversal.json, TD-TC-049773.step3.timeout-reversal.json, TD-TC-049773.step4.timeout-reversal.json<br>TC-049774 → TD-TC-049774.step1.purchase.json, TD-TC-049774.step2.reversal.json, TD-TC-049774.step3.totals.json<br>TC-049811 → TD-TC-049811.step1.moto-purchase.json, TD-TC-049811.step2.moto-reversal.json<br>TC-049813 → TD-TC-049813.step1.moto-purchase.json, TD-TC-049813.step2.moto-reversal.json<br>TC-049814 → TD-TC-049814.step1.moto-purchase.json, TD-TC-049814.step2.moto-reversal.json<br>TC-049815 → TD-TC-049815.step1.moto-purchase.json, TD-TC-049815.step2.timeout-reversal.json<br>TC-049816 → TD-TC-049816.step1.moto-purchase.json, TD-TC-049816.step2.timeout-reversal.json<br>TC-049818 → TD-TC-049818.step1.moto-purchase.json, TD-TC-049818.step2.moto-reversal.json<br>TC-049819 → TD-TC-049819.step1.moto-purchase.json, TD-TC-049819.step2.timeout-reversal.json<br>TC-049820 → TD-TC-049820.step1.moto-purchase.json, TD-TC-049820.step2.moto-reversal.json, TD-TC-049820.step3.moto-reversal.json<br>TC-049821 → TD-TC-049821.step1.moto-purchase.json, TD-TC-049821.step2.timeout-reversal.json, TD-TC-049821.step3.timeout-reversal.json<br>TC-049822 → TD-TC-049822.step1.moto-purchase.json, TD-TC-049822.step2.timeout-reversal.json<br>TC-049823 → TD-TC-049823.step1.moto-purchase.json, TD-TC-049823.step2.moto-reversal.json, TD-TC-049823.step3.totals.json<br>TC-049828 → TD-TC-049828.step1.moto-purchase.json, TD-TC-049828.step2.moto-reversal.json<br>TC-049829 → TD-TC-049829.step1.moto-purchase.json, TD-TC-049829.step2.moto-reversal.json<br>TC-049830 → TD-TC-049830.step1.moto-purchase.json, TD-TC-049830.step2.timeout-reversal.json<br>TC-049831 → TD-TC-049831.step1.moto-purchase.json, TD-TC-049831.step2.timeout-reversal.json<br>TC-049833 → TD-TC-049833.step1.moto-purchase.json, TD-TC-049833.step2.moto-reversal.json<br>TC-049834 → TD-TC-049834.step1.moto-purchase.json, TD-TC-049834.step2.timeout-reversal.json<br>TC-049835 → TD-TC-049835.step1.moto-purchase.json, TD-TC-049835.step2.moto-reversal.json, TD-TC-049835.step3.moto-reversal.json<br>TC-049836 → TD-TC-049836.step1.moto-purchase.json, TD-TC-049836.step2.timeout-reversal.json, TD-TC-049836.step3.timeout-reversal.json<br>TC-049837 → TD-TC-049837.step1.moto-purchase.json, TD-TC-049837.step2.timeout-reversal.json<br>TC-049838 → TD-TC-049838.step1.moto-purchase.json, TD-TC-049838.step2.moto-reversal.json, TD-TC-049838.step3.totals.json<br>TC-049872 → TD-TC-049872.step1.auth-only.json, TD-TC-049872.step2.completion.json, TD-TC-049872.step3.reversal.json<br>TC-049873 → TD-TC-049873.step1.auth-only.json, TD-TC-049873.step2.completion.json, TD-TC-049873.step3.timeout-reversal.json<br>TC-049885 → TD-TC-049885.step1.auth-only.json, TD-TC-049885.step2.completion.json, TD-TC-049885.step3.reversal.json<br>TC-049886 → TD-TC-049886.step1.auth-only.json, TD-TC-049886.step2.completion.json, TD-TC-049886.step3.timeout-reversal.json<br>TC-049898 → TD-TC-049898.step1.auth-only.json, TD-TC-049898.step2.completion.json, TD-TC-049898.step3.reversal.json<br>TC-049899 → TD-TC-049899.step1.auth-only.json, TD-TC-049899.step2.completion.json, TD-TC-049899.step3.timeout-reversal.json<br>TC-049960 → TD-TC-049960.step1.return.json, TD-TC-049960.step2.void-return.json<br>TC-049961 → TD-TC-049961.step1.return.json, TD-TC-049961.step2.void-return.json<br>TC-049962 → TD-TC-049962.step1.return.json, TD-TC-049962.step2.void-return.json<br>TC-049963 → TD-TC-049963.step1.return.json, TD-TC-049963.step2.void-return.json, TD-TC-049963.step3.void-return.json<br>TC-049964 → TD-TC-049964.step1.return.json, TD-TC-049964.step2.void-return.json, TD-TC-049964.step3.totals.json<br>TC-049969 → TD-TC-049969.step1.return.json, TD-TC-049969.step2.void-return.json<br>TC-049970 → TD-TC-049970.step1.return.json, TD-TC-049970.step2.void-return.json<br>TC-049971 → TD-TC-049971.step1.return.json, TD-TC-049971.step2.void-return.json<br>TC-049972 → TD-TC-049972.step1.return.json, TD-TC-049972.step2.void-return.json, TD-TC-049972.step3.void-return.json<br>TC-049973 → TD-TC-049973.step1.return.json, TD-TC-049973.step2.void-return.json, TD-TC-049973.step3.totals.json<br>TC-049978 → TD-TC-049978.step1.return.json, TD-TC-049978.step2.void-return.json<br>TC-049979 → TD-TC-049979.step1.return.json, TD-TC-049979.step2.void-return.json<br>TC-049980 → TD-TC-049980.step1.return.json, TD-TC-049980.step2.void-return.json<br>TC-049981 → TD-TC-049981.step1.return.json, TD-TC-049981.step2.void-return.json, TD-TC-049981.step3.void-return.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-050029 → TD-TC-050029.step1.purchase.json, TD-TC-050029.step2.reversal.json, TD-TC-050029.step3.reversal.json<br>TC-050032 → TD-TC-050032.step1.purchase.json, TD-TC-050032.step2.reversal.json, TD-TC-050032.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-049701.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** format-valid YYMM stand-in (3104)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049701** (BR93_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049701.step1.purchase.json`, `TD-TC-049701.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049701.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560851630283759`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`497011`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-049701.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560851630283759`**<br>• **Card Discretionary Block Data** = **`0431`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`F6TL1Q`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-049701.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0431` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** format-valid YYMM stand-in (3104)<br><br>**Check by hand:** step 2, [TD-TC-049701.step2.reversal.json line 15](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049701.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-049850 → TD-TC-049850.step1.auth-only.json, TD-TC-049850.step2.completion.json, TD-TC-049850.step3.totals.json<br>TC-049851 → TD-TC-049851.step1.auth-only.json, TD-TC-049851.step2.totals.json<br>TC-049863 → TD-TC-049863.step1.auth-only.json, TD-TC-049863.step2.completion.json, TD-TC-049863.step3.totals.json<br>TC-049864 → TD-TC-049864.step1.auth-only.json, TD-TC-049864.step2.totals.json<br>TC-049876 → TD-TC-049876.step1.auth-only.json, TD-TC-049876.step2.completion.json, TD-TC-049876.step3.totals.json<br>TC-049877 → TD-TC-049877.step1.auth-only.json, TD-TC-049877.step2.totals.json<br>TC-049889 → TD-TC-049889.step1.auth-only.json, TD-TC-049889.step2.completion.json, TD-TC-049889.step3.totals.json<br>TC-049890 → TD-TC-049890.step1.auth-only.json, TD-TC-049890.step2.totals.json<br>TC-049902 → TD-TC-049902.step1.auth-only.json, TD-TC-049902.step2.completion.json, TD-TC-049902.step3.totals.json<br>TC-049903 → TD-TC-049903.step1.auth-only.json, TD-TC-049903.step2.totals.json<br>TC-049914 → TD-TC-049914.step1.auth-only.json, TD-TC-049914.step2.completion.json, TD-TC-049914.step3.totals.json<br>TC-049915 → TD-TC-049915.step1.auth-only.json, TD-TC-049915.step2.totals.json<br>TC-049923 → TD-TC-049923.step1.moto-auth-only.json, TD-TC-049923.step2.completion.json, TD-TC-049923.step3.totals.json<br>TC-049924 → TD-TC-049924.step1.moto-auth-only.json, TD-TC-049924.step2.totals.json<br>TC-049936 → TD-TC-049936.step1.moto-auth-only.json, TD-TC-049936.step2.completion.json, TD-TC-049936.step3.totals.json<br>TC-049937 → TD-TC-049937.step1.moto-auth-only.json, TD-TC-049937.step2.totals.json<br>TC-049946 → TD-TC-049946.step1.return.json, TD-TC-049946.step2.void-return.json, TD-TC-049946.step3.totals.json<br>TC-049955 → TD-TC-049955.step1.return.json, TD-TC-049955.step2.void-return.json, TD-TC-049955.step3.totals.json<br>TC-049964 → TD-TC-049964.step1.return.json, TD-TC-049964.step2.void-return.json, TD-TC-049964.step3.totals.json<br>TC-049973 → TD-TC-049973.step1.return.json, TD-TC-049973.step2.void-return.json, TD-TC-049973.step3.totals.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-049990 → TD-TC-049990.step1.return.json, TD-TC-049990.step2.void-return.json, TD-TC-049990.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049850** (BR93_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-049850.step1.auth-only.json`, `TD-TC-049850.step2.completion.json`, `TD-TC-049850.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049850.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5560864433483773`**<br>• **Card Discretionary Block Data** = **`31051018022971542910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`498501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-049850.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560864433483773`**<br>• **Card Discretionary Block Data** = **`3105`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`498501`**<br>• **Approval Number** = **`EYODIR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-049850.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`2F5FMBWM`**<br>• **Software Version** = **`BKGXAJI0`**<br>• **Firmware Version** = **`B349RZYS`**<br>• **Sequence Number** = **`498502`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Check by hand:** step 3, [TD-TC-049850.step3.totals.json line 5](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049850.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-049640 → TD-TC-049640.step1.purchase.json, TD-TC-049640.step2.reversal.json<br>TC-049641 → TD-TC-049641.step1.purchase.json, TD-TC-049641.step2.timeout-reversal.json<br>TC-049642 → TD-TC-049642.step1.purchase.json, TD-TC-049642.step2.timeout-reversal.json<br>TC-049649 → TD-TC-049649.step1.purchase.json, TD-TC-049649.step2.timeout-reversal.json, TD-TC-049649.step3.timeout-reversal.json<br>TC-049650 → TD-TC-049650.step1.purchase.json, TD-TC-049650.step2.timeout-reversal.json<br>TC-049660 → TD-TC-049660.json<br>TC-049671 → TD-TC-049671.step1.purchase.json, TD-TC-049671.step2.reversal.json<br>TC-049672 → TD-TC-049672.step1.purchase.json, TD-TC-049672.step2.reversal.json<br>TC-049673 → TD-TC-049673.step1.purchase.json, TD-TC-049673.step2.timeout-reversal.json<br>TC-049674 → TD-TC-049674.step1.purchase.json, TD-TC-049674.step2.timeout-reversal.json<br>TC-049681 → TD-TC-049681.step1.purchase.json, TD-TC-049681.step2.timeout-reversal.json, TD-TC-049681.step3.timeout-reversal.json<br>TC-049682 → TD-TC-049682.step1.purchase.json, TD-TC-049682.step2.timeout-reversal.json<br>TC-049701 → TD-TC-049701.step1.purchase.json, TD-TC-049701.step2.reversal.json<br>TC-049702 → TD-TC-049702.step1.purchase.json, TD-TC-049702.step2.reversal.json<br>TC-049703 → TD-TC-049703.step1.purchase.json, TD-TC-049703.step2.timeout-reversal.json<br>TC-049704 → TD-TC-049704.step1.purchase.json, TD-TC-049704.step2.timeout-reversal.json<br>TC-049711 → TD-TC-049711.step1.purchase.json, TD-TC-049711.step2.timeout-reversal.json, TD-TC-049711.step3.timeout-reversal.json<br>TC-049712 → TD-TC-049712.step1.purchase.json, TD-TC-049712.step2.timeout-reversal.json<br>TC-049731 → TD-TC-049731.step1.purchase.json, TD-TC-049731.step2.reversal.json<br>TC-049732 → TD-TC-049732.step1.purchase.json, TD-TC-049732.step2.reversal.json<br>TC-049733 → TD-TC-049733.step1.purchase.json, TD-TC-049733.step2.timeout-reversal.json<br>TC-049734 → TD-TC-049734.step1.purchase.json, TD-TC-049734.step2.timeout-reversal.json<br>TC-049741 → TD-TC-049741.step1.purchase.json, TD-TC-049741.step2.timeout-reversal.json, TD-TC-049741.step3.timeout-reversal.json<br>TC-049742 → TD-TC-049742.step1.purchase.json, TD-TC-049742.step2.timeout-reversal.json<br>TC-049761 → TD-TC-049761.step1.purchase.json, TD-TC-049761.step2.reversal.json<br>TC-049762 → TD-TC-049762.step1.purchase.json, TD-TC-049762.step2.reversal.json<br>TC-049763 → TD-TC-049763.step1.purchase.json, TD-TC-049763.step2.timeout-reversal.json<br>TC-049764 → TD-TC-049764.step1.purchase.json, TD-TC-049764.step2.timeout-reversal.json<br>TC-049769 → TD-TC-049769.step1.purchase.json, TD-TC-049769.step2.timeout-reversal.json, TD-TC-049769.step3.timeout-reversal.json<br>TC-049770 → TD-TC-049770.step1.purchase.json, TD-TC-049770.step2.timeout-reversal.json<br>TC-049791 → TD-TC-049791.step1.purchase.json, TD-TC-049791.step2.reversal.json<br>TC-049792 → TD-TC-049792.step1.purchase.json, TD-TC-049792.step2.reversal.json<br>TC-049793 → TD-TC-049793.step1.purchase.json, TD-TC-049793.step2.timeout-reversal.json<br>TC-049794 → TD-TC-049794.step1.purchase.json, TD-TC-049794.step2.timeout-reversal.json<br>TC-049801 → TD-TC-049801.step1.purchase.json, TD-TC-049801.step2.timeout-reversal.json, TD-TC-049801.step3.timeout-reversal.json<br>TC-049802 → TD-TC-049802.step1.purchase.json, TD-TC-049802.step2.timeout-reversal.json<br>TC-049813 → TD-TC-049813.step1.moto-purchase.json, TD-TC-049813.step2.moto-reversal.json<br>TC-049814 → TD-TC-049814.step1.moto-purchase.json, TD-TC-049814.step2.moto-reversal.json<br>TC-049815 → TD-TC-049815.step1.moto-purchase.json, TD-TC-049815.step2.timeout-reversal.json<br>TC-049816 → TD-TC-049816.step1.moto-purchase.json, TD-TC-049816.step2.timeout-reversal.json<br>TC-049820 → TD-TC-049820.step1.moto-purchase.json, TD-TC-049820.step2.moto-reversal.json, TD-TC-049820.step3.moto-reversal.json<br>TC-049821 → TD-TC-049821.step1.moto-purchase.json, TD-TC-049821.step2.timeout-reversal.json, TD-TC-049821.step3.timeout-reversal.json<br>TC-049828 → TD-TC-049828.step1.moto-purchase.json, TD-TC-049828.step2.moto-reversal.json<br>TC-049829 → TD-TC-049829.step1.moto-purchase.json, TD-TC-049829.step2.moto-reversal.json<br>TC-049830 → TD-TC-049830.step1.moto-purchase.json, TD-TC-049830.step2.timeout-reversal.json<br>TC-049831 → TD-TC-049831.step1.moto-purchase.json, TD-TC-049831.step2.timeout-reversal.json<br>TC-049835 → TD-TC-049835.step1.moto-purchase.json, TD-TC-049835.step2.moto-reversal.json, TD-TC-049835.step3.moto-reversal.json<br>TC-049836 → TD-TC-049836.step1.moto-purchase.json, TD-TC-049836.step2.timeout-reversal.json, TD-TC-049836.step3.timeout-reversal.json<br>TC-049843 → TD-TC-049843.step1.auth-only.json, TD-TC-049843.step2.completion.json<br>TC-049844 → TD-TC-049844.step1.auth-only.json, TD-TC-049844.step2.completion.json<br>TC-049853 → TD-TC-049853.step1.auth-only.json, TD-TC-049853.step2.completion.json<br>TC-049856 → TD-TC-049856.step1.auth-only.json, TD-TC-049856.step2.completion.json<br>TC-049857 → TD-TC-049857.step1.auth-only.json, TD-TC-049857.step2.completion.json<br>TC-049866 → TD-TC-049866.step1.auth-only.json, TD-TC-049866.step2.completion.json<br>TC-049869 → TD-TC-049869.step1.auth-only.json, TD-TC-049869.step2.completion.json<br>TC-049870 → TD-TC-049870.step1.auth-only.json, TD-TC-049870.step2.completion.json<br>TC-049879 → TD-TC-049879.step1.auth-only.json, TD-TC-049879.step2.completion.json<br>TC-049882 → TD-TC-049882.step1.auth-only.json, TD-TC-049882.step2.completion.json<br>TC-049883 → TD-TC-049883.step1.auth-only.json, TD-TC-049883.step2.completion.json<br>TC-049892 → TD-TC-049892.step1.auth-only.json, TD-TC-049892.step2.completion.json<br>TC-049895 → TD-TC-049895.step1.auth-only.json, TD-TC-049895.step2.completion.json<br>TC-049896 → TD-TC-049896.step1.auth-only.json, TD-TC-049896.step2.completion.json<br>TC-049904 → TD-TC-049904.step1.auth-only.json, TD-TC-049904.step2.completion.json<br>TC-049907 → TD-TC-049907.step1.auth-only.json, TD-TC-049907.step2.completion.json<br>TC-049908 → TD-TC-049908.step1.auth-only.json, TD-TC-049908.step2.completion.json<br>TC-049917 → TD-TC-049917.step1.auth-only.json, TD-TC-049917.step2.completion.json<br>TC-049920 → TD-TC-049920.step1.moto-auth-only.json, TD-TC-049920.step2.completion.json<br>TC-049921 → TD-TC-049921.step1.moto-auth-only.json, TD-TC-049921.step2.completion.json<br>TC-049926 → TD-TC-049926.step1.moto-auth-only.json, TD-TC-049926.step2.completion.json<br>TC-049928 → TD-TC-049928.json<br>TC-049929 → TD-TC-049929.json<br>TC-049930 → TD-TC-049930.json<br>TC-049931 → TD-TC-049931.json<br>TC-049933 → TD-TC-049933.step1.moto-auth-only.json, TD-TC-049933.step2.completion.json<br>TC-049934 → TD-TC-049934.step1.moto-auth-only.json, TD-TC-049934.step2.completion.json<br>TC-049938 → TD-TC-049938.step1.moto-auth-only.json, TD-TC-049938.step2.completion.json<br>TC-049942 → TD-TC-049942.step1.return.json, TD-TC-049942.step2.void-return.json<br>TC-049943 → TD-TC-049943.step1.return.json, TD-TC-049943.step2.void-return.json<br>TC-049945 → TD-TC-049945.step1.return.json, TD-TC-049945.step2.void-return.json, TD-TC-049945.step3.void-return.json<br>TC-049951 → TD-TC-049951.step1.return.json, TD-TC-049951.step2.void-return.json<br>TC-049952 → TD-TC-049952.step1.return.json, TD-TC-049952.step2.void-return.json<br>TC-049954 → TD-TC-049954.step1.return.json, TD-TC-049954.step2.void-return.json, TD-TC-049954.step3.void-return.json<br>TC-049960 → TD-TC-049960.step1.return.json, TD-TC-049960.step2.void-return.json<br>TC-049961 → TD-TC-049961.step1.return.json, TD-TC-049961.step2.void-return.json<br>TC-049963 → TD-TC-049963.step1.return.json, TD-TC-049963.step2.void-return.json, TD-TC-049963.step3.void-return.json<br>TC-049969 → TD-TC-049969.step1.return.json, TD-TC-049969.step2.void-return.json<br>TC-049970 → TD-TC-049970.step1.return.json, TD-TC-049970.step2.void-return.json<br>TC-049972 → TD-TC-049972.step1.return.json, TD-TC-049972.step2.void-return.json, TD-TC-049972.step3.void-return.json<br>TC-049978 → TD-TC-049978.step1.return.json, TD-TC-049978.step2.void-return.json<br>TC-049979 → TD-TC-049979.step1.return.json, TD-TC-049979.step2.void-return.json<br>TC-049981 → TD-TC-049981.step1.return.json, TD-TC-049981.step2.void-return.json, TD-TC-049981.step3.void-return.json<br>TC-049986 → TD-TC-049986.step1.return.json, TD-TC-049986.step2.void-return.json<br>TC-049987 → TD-TC-049987.step1.return.json, TD-TC-049987.step2.void-return.json<br>TC-049989 → TD-TC-049989.step1.return.json, TD-TC-049989.step2.void-return.json, TD-TC-049989.step3.void-return.json<br>TC-050023 → TD-TC-050023.step1.purchase.json, TD-TC-050023.step2.reversal.json, TD-TC-050023.step3.reversal.json<br>TC-050026 → TD-TC-050026.step1.purchase.json, TD-TC-050026.step2.reversal.json, TD-TC-050026.step3.reversal.json<br>TC-050029 → TD-TC-050029.step1.purchase.json, TD-TC-050029.step2.reversal.json, TD-TC-050029.step3.reversal.json<br>TC-050032 → TD-TC-050032.step1.purchase.json, TD-TC-050032.step2.reversal.json, TD-TC-050032.step3.reversal.json<br>TC-050035 → TD-TC-050035.step1.purchase.json, TD-TC-050035.step2.reversal.json, TD-TC-050035.step3.reversal.json<br>TC-050052 → TD-TC-050052.json<br>TC-050053 → TD-TC-050053.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049639.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049640** (BR93_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049640.step1.purchase.json`, `TD-TC-049640.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049640.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5564106075157687`**<br>• **Card Discretionary Block Data** = **`28041013974231194710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496401`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-049640.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5564106075157687`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496401`**<br>• **Approval Number** = **`1RAMPM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049640.step1.purchase.json line 10](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049640.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-049761 → TD-TC-049761.step1.purchase.json, TD-TC-049761.step2.reversal.json<br>TC-049762 → TD-TC-049762.step1.purchase.json, TD-TC-049762.step2.reversal.json<br>TC-049763 → TD-TC-049763.step1.purchase.json, TD-TC-049763.step2.timeout-reversal.json<br>TC-049764 → TD-TC-049764.step1.purchase.json, TD-TC-049764.step2.timeout-reversal.json<br>TC-049769 → TD-TC-049769.step1.purchase.json, TD-TC-049769.step2.timeout-reversal.json, TD-TC-049769.step3.timeout-reversal.json<br>TC-049770 → TD-TC-049770.step1.purchase.json, TD-TC-049770.step2.timeout-reversal.json<br>TC-049828 → TD-TC-049828.step1.moto-purchase.json, TD-TC-049828.step2.moto-reversal.json<br>TC-049829 → TD-TC-049829.step1.moto-purchase.json, TD-TC-049829.step2.moto-reversal.json<br>TC-049830 → TD-TC-049830.step1.moto-purchase.json, TD-TC-049830.step2.timeout-reversal.json<br>TC-049831 → TD-TC-049831.step1.moto-purchase.json, TD-TC-049831.step2.timeout-reversal.json<br>TC-049835 → TD-TC-049835.step1.moto-purchase.json, TD-TC-049835.step2.moto-reversal.json, TD-TC-049835.step3.moto-reversal.json<br>TC-049836 → TD-TC-049836.step1.moto-purchase.json, TD-TC-049836.step2.timeout-reversal.json, TD-TC-049836.step3.timeout-reversal.json<br>TC-049895 → TD-TC-049895.step1.auth-only.json, TD-TC-049895.step2.completion.json<br>TC-049896 → TD-TC-049896.step1.auth-only.json, TD-TC-049896.step2.completion.json<br>TC-049904 → TD-TC-049904.step1.auth-only.json, TD-TC-049904.step2.completion.json<br>TC-049933 → TD-TC-049933.step1.moto-auth-only.json, TD-TC-049933.step2.completion.json<br>TC-049934 → TD-TC-049934.step1.moto-auth-only.json, TD-TC-049934.step2.completion.json<br>TC-049938 → TD-TC-049938.step1.moto-auth-only.json, TD-TC-049938.step2.completion.json<br>TC-049978 → TD-TC-049978.step1.return.json, TD-TC-049978.step2.void-return.json<br>TC-049979 → TD-TC-049979.step1.return.json, TD-TC-049979.step2.void-return.json<br>TC-049981 → TD-TC-049981.step1.return.json, TD-TC-049981.step2.void-return.json, TD-TC-049981.step3.void-return.json<br>TC-050052 → TD-TC-050052.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049761** (BR93_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049761.step1.purchase.json`, `TD-TC-049761.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049761.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5564877801139310`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`497611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-049761.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5564877801139310`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8PJKKI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-049761.step1.purchase.json line 27](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049761.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050052 → TD-TC-050052.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050052** (BR93_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-050052.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5560954170719131`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-050052.json line 27](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-050052.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050054 → TD-TC-050054.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050054** (BR93_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-050054.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5560969873327743`**<br>• **Card Discretionary Block Data** = **`27031010908509090210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500541`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-050054.json line 24](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-050054.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-049629 → TD-TC-049629.json<br>TC-049630 → TD-TC-049630.json<br>TC-049631 → TD-TC-049631.json<br>TC-049632 → TD-TC-049632.json<br>TC-049633 → TD-TC-049633.json<br>TC-049635 → TD-TC-049635.json<br>TC-049636 → TD-TC-049636.json<br>TC-049637 → TD-TC-049637.json<br>TC-049638 → TD-TC-049638.json<br>TC-049643 → TD-TC-049643.json<br>TC-049645 → TD-TC-049645.json<br>TC-049646 → TD-TC-049646.json<br>TC-049647 → TD-TC-049647.step1.purchase.json, TD-TC-049647.step2.reversal.json<br>TC-049648 → TD-TC-049648.step1.purchase.json, TD-TC-049648.step2.timeout-reversal.json<br>TC-049651 → TD-TC-049651.step1.purchase.json, TD-TC-049651.step2.timeout-reversal.json<br>TC-049652 → TD-TC-049652.step1.purchase.json, TD-TC-049652.step2.timeout-reversal.json<br>TC-049653 → TD-TC-049653.step1.purchase.json, TD-TC-049653.step2.timeout-reversal.json, TD-TC-049653.step3.timeout-reversal.json, TD-TC-049653.step4.timeout-reversal.json<br>TC-049654 → TD-TC-049654.step1.purchase.json, TD-TC-049654.step2.reversal.json, TD-TC-049654.step3.totals.json<br>TC-049655 → TD-TC-049655.step1.purchase.json, TD-TC-049655.step2.totals.json<br>TC-049656 → TD-TC-049656.json<br>TC-049657 → TD-TC-049657.json<br>TC-049659 → TD-TC-049659.json<br>TC-049661 → TD-TC-049661.json<br>TC-049662 → TD-TC-049662.json<br>TC-049663 → TD-TC-049663.json<br>TC-049664 → TD-TC-049664.json<br>TC-049665 → TD-TC-049665.json<br>TC-049667 → TD-TC-049667.json<br>TC-049668 → TD-TC-049668.json<br>TC-049669 → TD-TC-049669.json<br>TC-049670 → TD-TC-049670.json<br>TC-049675 → TD-TC-049675.json<br>TC-049677 → TD-TC-049677.json<br>TC-049678 → TD-TC-049678.json<br>TC-049679 → TD-TC-049679.step1.purchase.json, TD-TC-049679.step2.reversal.json<br>TC-049680 → TD-TC-049680.step1.purchase.json, TD-TC-049680.step2.timeout-reversal.json<br>TC-049683 → TD-TC-049683.step1.purchase.json, TD-TC-049683.step2.timeout-reversal.json<br>TC-049684 → TD-TC-049684.step1.purchase.json, TD-TC-049684.step2.timeout-reversal.json<br>TC-049685 → TD-TC-049685.step1.purchase.json, TD-TC-049685.step2.timeout-reversal.json, TD-TC-049685.step3.timeout-reversal.json, TD-TC-049685.step4.timeout-reversal.json<br>TC-049686 → TD-TC-049686.step1.purchase.json, TD-TC-049686.step2.reversal.json, TD-TC-049686.step3.totals.json<br>TC-049687 → TD-TC-049687.step1.purchase.json, TD-TC-049687.step2.totals.json<br>TC-049688 → TD-TC-049688.json<br>TC-049689 → TD-TC-049689.json<br>TC-049691 → TD-TC-049691.json<br>TC-049692 → TD-TC-049692.json<br>TC-049693 → TD-TC-049693.json<br>TC-049694 → TD-TC-049694.json<br>TC-049695 → TD-TC-049695.json<br>TC-049697 → TD-TC-049697.json<br>TC-049698 → TD-TC-049698.json<br>TC-049699 → TD-TC-049699.json<br>TC-049700 → TD-TC-049700.json<br>TC-049705 → TD-TC-049705.json<br>TC-049707 → TD-TC-049707.json<br>TC-049708 → TD-TC-049708.json<br>TC-049709 → TD-TC-049709.step1.purchase.json, TD-TC-049709.step2.reversal.json<br>TC-049710 → TD-TC-049710.step1.purchase.json, TD-TC-049710.step2.timeout-reversal.json<br>TC-049713 → TD-TC-049713.step1.purchase.json, TD-TC-049713.step2.timeout-reversal.json<br>TC-049714 → TD-TC-049714.step1.purchase.json, TD-TC-049714.step2.timeout-reversal.json<br>TC-049715 → TD-TC-049715.step1.purchase.json, TD-TC-049715.step2.timeout-reversal.json, TD-TC-049715.step3.timeout-reversal.json, TD-TC-049715.step4.timeout-reversal.json<br>TC-049716 → TD-TC-049716.step1.purchase.json, TD-TC-049716.step2.reversal.json, TD-TC-049716.step3.totals.json<br>TC-049717 → TD-TC-049717.step1.purchase.json, TD-TC-049717.step2.totals.json<br>TC-049718 → TD-TC-049718.json<br>TC-049719 → TD-TC-049719.json<br>TC-049721 → TD-TC-049721.json<br>TC-049722 → TD-TC-049722.json<br>TC-049723 → TD-TC-049723.json<br>TC-049724 → TD-TC-049724.json<br>TC-049725 → TD-TC-049725.json<br>TC-049727 → TD-TC-049727.json<br>TC-049728 → TD-TC-049728.json<br>TC-049729 → TD-TC-049729.json<br>TC-049730 → TD-TC-049730.json<br>TC-049735 → TD-TC-049735.json<br>TC-049737 → TD-TC-049737.json<br>TC-049738 → TD-TC-049738.json<br>TC-049739 → TD-TC-049739.step1.purchase.json, TD-TC-049739.step2.reversal.json<br>TC-049740 → TD-TC-049740.step1.purchase.json, TD-TC-049740.step2.timeout-reversal.json<br>TC-049743 → TD-TC-049743.step1.purchase.json, TD-TC-049743.step2.timeout-reversal.json<br>TC-049744 → TD-TC-049744.step1.purchase.json, TD-TC-049744.step2.timeout-reversal.json<br>TC-049745 → TD-TC-049745.step1.purchase.json, TD-TC-049745.step2.timeout-reversal.json, TD-TC-049745.step3.timeout-reversal.json, TD-TC-049745.step4.timeout-reversal.json<br>TC-049746 → TD-TC-049746.step1.purchase.json, TD-TC-049746.step2.reversal.json, TD-TC-049746.step3.totals.json<br>TC-049747 → TD-TC-049747.step1.purchase.json, TD-TC-049747.step2.totals.json<br>TC-049748 → TD-TC-049748.json<br>TC-049749 → TD-TC-049749.json<br>TC-049751 → TD-TC-049751.json<br>TC-049752 → TD-TC-049752.json<br>TC-049753 → TD-TC-049753.json<br>TC-049754 → TD-TC-049754.json<br>TC-049755 → TD-TC-049755.json<br>TC-049757 → TD-TC-049757.json<br>TC-049758 → TD-TC-049758.json<br>TC-049759 → TD-TC-049759.json<br>TC-049760 → TD-TC-049760.json<br>TC-049765 → TD-TC-049765.json<br>TC-049766 → TD-TC-049766.json<br>TC-049767 → TD-TC-049767.step1.purchase.json, TD-TC-049767.step2.reversal.json<br>TC-049768 → TD-TC-049768.step1.purchase.json, TD-TC-049768.step2.timeout-reversal.json<br>TC-049771 → TD-TC-049771.step1.purchase.json, TD-TC-049771.step2.timeout-reversal.json<br>TC-049772 → TD-TC-049772.step1.purchase.json, TD-TC-049772.step2.timeout-reversal.json<br>TC-049773 → TD-TC-049773.step1.purchase.json, TD-TC-049773.step2.timeout-reversal.json, TD-TC-049773.step3.timeout-reversal.json, TD-TC-049773.step4.timeout-reversal.json<br>TC-049774 → TD-TC-049774.step1.purchase.json, TD-TC-049774.step2.reversal.json, TD-TC-049774.step3.totals.json<br>TC-049775 → TD-TC-049775.step1.purchase.json, TD-TC-049775.step2.totals.json<br>TC-049776 → TD-TC-049776.json<br>TC-049777 → TD-TC-049777.json<br>TC-049780 → TD-TC-049780.json<br>TC-049781 → TD-TC-049781.json<br>TC-049782 → TD-TC-049782.json<br>TC-049783 → TD-TC-049783.json<br>TC-049784 → TD-TC-049784.json<br>TC-049785 → TD-TC-049785.json<br>TC-049787 → TD-TC-049787.json<br>TC-049788 → TD-TC-049788.json<br>TC-049789 → TD-TC-049789.json<br>TC-049790 → TD-TC-049790.json<br>TC-049795 → TD-TC-049795.json<br>TC-049797 → TD-TC-049797.json<br>TC-049798 → TD-TC-049798.json<br>TC-049799 → TD-TC-049799.step1.purchase.json, TD-TC-049799.step2.reversal.json<br>TC-049800 → TD-TC-049800.step1.purchase.json, TD-TC-049800.step2.timeout-reversal.json<br>TC-049803 → TD-TC-049803.step1.purchase.json, TD-TC-049803.step2.timeout-reversal.json<br>TC-049804 → TD-TC-049804.step1.purchase.json, TD-TC-049804.step2.timeout-reversal.json<br>TC-049805 → TD-TC-049805.step1.purchase.json, TD-TC-049805.step2.timeout-reversal.json, TD-TC-049805.step3.timeout-reversal.json, TD-TC-049805.step4.timeout-reversal.json<br>TC-049806 → TD-TC-049806.step1.purchase.json, TD-TC-049806.step2.reversal.json, TD-TC-049806.step3.totals.json<br>TC-049807 → TD-TC-049807.step1.purchase.json, TD-TC-049807.step2.totals.json<br>TC-049808 → TD-TC-049808.json<br>TC-049809 → TD-TC-049809.json<br>TC-049811 → TD-TC-049811.step1.moto-purchase.json, TD-TC-049811.step2.moto-reversal.json<br>TC-049812 → TD-TC-049812.json<br>TC-049817 → TD-TC-049817.json<br>TC-049818 → TD-TC-049818.step1.moto-purchase.json, TD-TC-049818.step2.moto-reversal.json<br>TC-049819 → TD-TC-049819.step1.moto-purchase.json, TD-TC-049819.step2.timeout-reversal.json<br>TC-049822 → TD-TC-049822.step1.moto-purchase.json, TD-TC-049822.step2.timeout-reversal.json<br>TC-049823 → TD-TC-049823.step1.moto-purchase.json, TD-TC-049823.step2.moto-reversal.json, TD-TC-049823.step3.totals.json<br>TC-049824 → TD-TC-049824.step1.moto-purchase.json, TD-TC-049824.step2.totals.json<br>TC-049827 → TD-TC-049827.json<br>TC-049832 → TD-TC-049832.json<br>TC-049833 → TD-TC-049833.step1.moto-purchase.json, TD-TC-049833.step2.moto-reversal.json<br>TC-049834 → TD-TC-049834.step1.moto-purchase.json, TD-TC-049834.step2.timeout-reversal.json<br>TC-049837 → TD-TC-049837.step1.moto-purchase.json, TD-TC-049837.step2.timeout-reversal.json<br>TC-049838 → TD-TC-049838.step1.moto-purchase.json, TD-TC-049838.step2.moto-reversal.json, TD-TC-049838.step3.totals.json<br>TC-049839 → TD-TC-049839.step1.moto-purchase.json, TD-TC-049839.step2.totals.json<br>TC-049841 → TD-TC-049841.step1.auth-only.json, TD-TC-049841.step2.completion.json<br>TC-049842 → TD-TC-049842.json<br>TC-049845 → TD-TC-049845.step1.auth-only.json, TD-TC-049845.step2.completion.json<br>TC-049846 → TD-TC-049846.step1.auth-only.json, TD-TC-049846.step2.completion.json, TD-TC-049846.step3.reversal.json<br>TC-049847 → TD-TC-049847.step1.auth-only.json, TD-TC-049847.step2.completion.json, TD-TC-049847.step3.timeout-reversal.json<br>TC-049848 → TD-TC-049848.step1.auth-only.json, TD-TC-049848.step2.completion.json<br>TC-049849 → TD-TC-049849.step1.auth-only.json, TD-TC-049849.step2.completion.json<br>TC-049850 → TD-TC-049850.step1.auth-only.json, TD-TC-049850.step2.completion.json, TD-TC-049850.step3.totals.json<br>TC-049851 → TD-TC-049851.step1.auth-only.json, TD-TC-049851.step2.totals.json<br>TC-049855 → TD-TC-049855.json<br>TC-049858 → TD-TC-049858.step1.auth-only.json, TD-TC-049858.step2.completion.json<br>TC-049859 → TD-TC-049859.step1.auth-only.json, TD-TC-049859.step2.completion.json, TD-TC-049859.step3.reversal.json<br>TC-049860 → TD-TC-049860.step1.auth-only.json, TD-TC-049860.step2.completion.json, TD-TC-049860.step3.timeout-reversal.json<br>TC-049861 → TD-TC-049861.step1.auth-only.json, TD-TC-049861.step2.completion.json<br>TC-049862 → TD-TC-049862.step1.auth-only.json, TD-TC-049862.step2.completion.json<br>TC-049863 → TD-TC-049863.step1.auth-only.json, TD-TC-049863.step2.completion.json, TD-TC-049863.step3.totals.json<br>TC-049864 → TD-TC-049864.step1.auth-only.json, TD-TC-049864.step2.totals.json<br>TC-049868 → TD-TC-049868.json<br>TC-049871 → TD-TC-049871.step1.auth-only.json, TD-TC-049871.step2.completion.json<br>TC-049872 → TD-TC-049872.step1.auth-only.json, TD-TC-049872.step2.completion.json, TD-TC-049872.step3.reversal.json<br>TC-049873 → TD-TC-049873.step1.auth-only.json, TD-TC-049873.step2.completion.json, TD-TC-049873.step3.timeout-reversal.json<br>TC-049874 → TD-TC-049874.step1.auth-only.json, TD-TC-049874.step2.completion.json<br>TC-049875 → TD-TC-049875.step1.auth-only.json, TD-TC-049875.step2.completion.json<br>TC-049876 → TD-TC-049876.step1.auth-only.json, TD-TC-049876.step2.completion.json, TD-TC-049876.step3.totals.json<br>TC-049877 → TD-TC-049877.step1.auth-only.json, TD-TC-049877.step2.totals.json<br>TC-049881 → TD-TC-049881.json<br>TC-049884 → TD-TC-049884.step1.auth-only.json, TD-TC-049884.step2.completion.json<br>TC-049885 → TD-TC-049885.step1.auth-only.json, TD-TC-049885.step2.completion.json, TD-TC-049885.step3.reversal.json<br>TC-049886 → TD-TC-049886.step1.auth-only.json, TD-TC-049886.step2.completion.json, TD-TC-049886.step3.timeout-reversal.json<br>TC-049887 → TD-TC-049887.step1.auth-only.json, TD-TC-049887.step2.completion.json<br>TC-049888 → TD-TC-049888.step1.auth-only.json, TD-TC-049888.step2.completion.json<br>TC-049889 → TD-TC-049889.step1.auth-only.json, TD-TC-049889.step2.completion.json, TD-TC-049889.step3.totals.json<br>TC-049890 → TD-TC-049890.step1.auth-only.json, TD-TC-049890.step2.totals.json<br>TC-049894 → TD-TC-049894.json<br>TC-049897 → TD-TC-049897.step1.auth-only.json, TD-TC-049897.step2.completion.json<br>TC-049898 → TD-TC-049898.step1.auth-only.json, TD-TC-049898.step2.completion.json, TD-TC-049898.step3.reversal.json<br>TC-049899 → TD-TC-049899.step1.auth-only.json, TD-TC-049899.step2.completion.json, TD-TC-049899.step3.timeout-reversal.json<br>TC-049900 → TD-TC-049900.step1.auth-only.json, TD-TC-049900.step2.completion.json<br>TC-049901 → TD-TC-049901.step1.auth-only.json, TD-TC-049901.step2.completion.json<br>TC-049902 → TD-TC-049902.step1.auth-only.json, TD-TC-049902.step2.completion.json, TD-TC-049902.step3.totals.json<br>TC-049903 → TD-TC-049903.step1.auth-only.json, TD-TC-049903.step2.totals.json<br>TC-049906 → TD-TC-049906.json<br>TC-049909 → TD-TC-049909.step1.auth-only.json, TD-TC-049909.step2.completion.json<br>TC-049910 → TD-TC-049910.step1.auth-only.json, TD-TC-049910.step2.completion.json, TD-TC-049910.step3.reversal.json<br>TC-049911 → TD-TC-049911.step1.auth-only.json, TD-TC-049911.step2.completion.json, TD-TC-049911.step3.timeout-reversal.json<br>TC-049912 → TD-TC-049912.step1.auth-only.json, TD-TC-049912.step2.completion.json<br>TC-049913 → TD-TC-049913.step1.auth-only.json, TD-TC-049913.step2.completion.json<br>TC-049914 → TD-TC-049914.step1.auth-only.json, TD-TC-049914.step2.completion.json, TD-TC-049914.step3.totals.json<br>TC-049915 → TD-TC-049915.step1.auth-only.json, TD-TC-049915.step2.totals.json<br>TC-049919 → TD-TC-049919.json<br>TC-049922 → TD-TC-049922.step1.moto-auth-only.json, TD-TC-049922.step2.completion.json<br>TC-049923 → TD-TC-049923.step1.moto-auth-only.json, TD-TC-049923.step2.completion.json, TD-TC-049923.step3.totals.json<br>TC-049924 → TD-TC-049924.step1.moto-auth-only.json, TD-TC-049924.step2.totals.json<br>TC-049932 → TD-TC-049932.json<br>TC-049935 → TD-TC-049935.step1.moto-auth-only.json, TD-TC-049935.step2.completion.json<br>TC-049936 → TD-TC-049936.step1.moto-auth-only.json, TD-TC-049936.step2.completion.json, TD-TC-049936.step3.totals.json<br>TC-049937 → TD-TC-049937.step1.moto-auth-only.json, TD-TC-049937.step2.totals.json<br>TC-049940 → TD-TC-049940.step1.return.json, TD-TC-049940.step2.void-return.json<br>TC-049941 → TD-TC-049941.json<br>TC-049944 → TD-TC-049944.step1.return.json, TD-TC-049944.step2.void-return.json<br>TC-049946 → TD-TC-049946.step1.return.json, TD-TC-049946.step2.void-return.json, TD-TC-049946.step3.totals.json<br>TC-049947 → TD-TC-049947.step1.return.json, TD-TC-049947.step2.totals.json<br>TC-049950 → TD-TC-049950.json<br>TC-049953 → TD-TC-049953.step1.return.json, TD-TC-049953.step2.void-return.json<br>TC-049955 → TD-TC-049955.step1.return.json, TD-TC-049955.step2.void-return.json, TD-TC-049955.step3.totals.json<br>TC-049956 → TD-TC-049956.step1.return.json, TD-TC-049956.step2.totals.json<br>TC-049959 → TD-TC-049959.json<br>TC-049962 → TD-TC-049962.step1.return.json, TD-TC-049962.step2.void-return.json<br>TC-049964 → TD-TC-049964.step1.return.json, TD-TC-049964.step2.void-return.json, TD-TC-049964.step3.totals.json<br>TC-049965 → TD-TC-049965.step1.return.json, TD-TC-049965.step2.totals.json<br>TC-049968 → TD-TC-049968.json<br>TC-049971 → TD-TC-049971.step1.return.json, TD-TC-049971.step2.void-return.json<br>TC-049973 → TD-TC-049973.step1.return.json, TD-TC-049973.step2.void-return.json, TD-TC-049973.step3.totals.json<br>TC-049974 → TD-TC-049974.step1.return.json, TD-TC-049974.step2.totals.json<br>TC-049977 → TD-TC-049977.json<br>TC-049980 → TD-TC-049980.step1.return.json, TD-TC-049980.step2.void-return.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-049983 → TD-TC-049983.step1.return.json, TD-TC-049983.step2.totals.json<br>TC-049985 → TD-TC-049985.json<br>TC-049988 → TD-TC-049988.step1.return.json, TD-TC-049988.step2.void-return.json<br>TC-049990 → TD-TC-049990.step1.return.json, TD-TC-049990.step2.void-return.json, TD-TC-049990.step3.totals.json<br>TC-049991 → TD-TC-049991.step1.return.json, TD-TC-049991.step2.totals.json<br>TC-049994 → TD-TC-049994.json<br>TC-049995 → TD-TC-049995.step1.account-verification.json, TD-TC-049995.step2.totals.json<br>TC-049998 → TD-TC-049998.json<br>TC-049999 → TD-TC-049999.step1.account-verification.json, TD-TC-049999.step2.totals.json<br>TC-050002 → TD-TC-050002.json<br>TC-050003 → TD-TC-050003.step1.account-verification.json, TD-TC-050003.step2.totals.json<br>TC-050006 → TD-TC-050006.json<br>TC-050007 → TD-TC-050007.step1.account-verification.json, TD-TC-050007.step2.totals.json<br>TC-050010 → TD-TC-050010.json<br>TC-050011 → TD-TC-050011.step1.account-verification.json, TD-TC-050011.step2.totals.json<br>TC-050013 → TD-TC-050013.json<br>TC-050014 → TD-TC-050014.step1.account-verification.json, TD-TC-050014.step2.totals.json<br>TC-050017 → TD-TC-050017.json<br>TC-050018 → TD-TC-050018.json<br>TC-050019 → TD-TC-050019.json<br>TC-050020 → TD-TC-050020.json<br>TC-050021 → TD-TC-050021.json<br>TC-050022 → TD-TC-050022.json<br>TC-050025 → TD-TC-050025.json<br>TC-050028 → TD-TC-050028.json<br>TC-050031 → TD-TC-050031.json<br>TC-050034 → TD-TC-050034.json<br>TC-050037 → TD-TC-050037.json<br>TC-050039 → TD-TC-050039.json<br>TC-050041 → TD-TC-050041.json<br>TC-050043 → TD-TC-050043.json<br>TC-050045 → TD-TC-050045.json<br>TC-050047 → TD-TC-050047.json<br>TC-050048 → TD-TC-050048.json<br>TC-050049 → TD-TC-050049.json<br>TC-050050 → TD-TC-050050.json<br>TC-050051 → TD-TC-050051.json<br>TC-050058 → TD-TC-050058.json<br>TC-050059 → TD-TC-050059.json<br>TC-050060 → TD-TC-050060.json<br>TC-050061 → TD-TC-050061.json<br>TC-050062 → TD-TC-050062.json<br>TC-050063 → TD-TC-050063.json<br>TC-050064 → TD-TC-050064.json<br>TC-050065 → TD-TC-050065.json<br>TC-050066 → TD-TC-050066.json<br>TC-050067 → TD-TC-050067.json<br>TC-050068 → TD-TC-050068.json<br>TC-050069 → TD-TC-050069.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049628.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049629** (BR93_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049629.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5563136312770878`**<br>• **Card Discretionary Block Data** = **`29021013476237128510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049629.json line 10](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049629.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-049751 → TD-TC-049751.json<br>TC-049752 → TD-TC-049752.json<br>TC-049753 → TD-TC-049753.json<br>TC-049754 → TD-TC-049754.json<br>TC-049755 → TD-TC-049755.json<br>TC-049757 → TD-TC-049757.json<br>TC-049758 → TD-TC-049758.json<br>TC-049759 → TD-TC-049759.json<br>TC-049760 → TD-TC-049760.json<br>TC-049765 → TD-TC-049765.json<br>TC-049766 → TD-TC-049766.json<br>TC-049767 → TD-TC-049767.step1.purchase.json, TD-TC-049767.step2.reversal.json<br>TC-049768 → TD-TC-049768.step1.purchase.json, TD-TC-049768.step2.timeout-reversal.json<br>TC-049771 → TD-TC-049771.step1.purchase.json, TD-TC-049771.step2.timeout-reversal.json<br>TC-049772 → TD-TC-049772.step1.purchase.json, TD-TC-049772.step2.timeout-reversal.json<br>TC-049773 → TD-TC-049773.step1.purchase.json, TD-TC-049773.step2.timeout-reversal.json, TD-TC-049773.step3.timeout-reversal.json, TD-TC-049773.step4.timeout-reversal.json<br>TC-049774 → TD-TC-049774.step1.purchase.json, TD-TC-049774.step2.reversal.json, TD-TC-049774.step3.totals.json<br>TC-049775 → TD-TC-049775.step1.purchase.json, TD-TC-049775.step2.totals.json<br>TC-049776 → TD-TC-049776.json<br>TC-049777 → TD-TC-049777.json<br>TC-049780 → TD-TC-049780.json<br>TC-049827 → TD-TC-049827.json<br>TC-049832 → TD-TC-049832.json<br>TC-049833 → TD-TC-049833.step1.moto-purchase.json, TD-TC-049833.step2.moto-reversal.json<br>TC-049834 → TD-TC-049834.step1.moto-purchase.json, TD-TC-049834.step2.timeout-reversal.json<br>TC-049837 → TD-TC-049837.step1.moto-purchase.json, TD-TC-049837.step2.timeout-reversal.json<br>TC-049838 → TD-TC-049838.step1.moto-purchase.json, TD-TC-049838.step2.moto-reversal.json, TD-TC-049838.step3.totals.json<br>TC-049839 → TD-TC-049839.step1.moto-purchase.json, TD-TC-049839.step2.totals.json<br>TC-049894 → TD-TC-049894.json<br>TC-049897 → TD-TC-049897.step1.auth-only.json, TD-TC-049897.step2.completion.json<br>TC-049898 → TD-TC-049898.step1.auth-only.json, TD-TC-049898.step2.completion.json, TD-TC-049898.step3.reversal.json<br>TC-049899 → TD-TC-049899.step1.auth-only.json, TD-TC-049899.step2.completion.json, TD-TC-049899.step3.timeout-reversal.json<br>TC-049900 → TD-TC-049900.step1.auth-only.json, TD-TC-049900.step2.completion.json<br>TC-049901 → TD-TC-049901.step1.auth-only.json, TD-TC-049901.step2.completion.json<br>TC-049902 → TD-TC-049902.step1.auth-only.json, TD-TC-049902.step2.completion.json, TD-TC-049902.step3.totals.json<br>TC-049903 → TD-TC-049903.step1.auth-only.json, TD-TC-049903.step2.totals.json<br>TC-049932 → TD-TC-049932.json<br>TC-049935 → TD-TC-049935.step1.moto-auth-only.json, TD-TC-049935.step2.completion.json<br>TC-049936 → TD-TC-049936.step1.moto-auth-only.json, TD-TC-049936.step2.completion.json, TD-TC-049936.step3.totals.json<br>TC-049937 → TD-TC-049937.step1.moto-auth-only.json, TD-TC-049937.step2.totals.json<br>TC-049977 → TD-TC-049977.json<br>TC-049980 → TD-TC-049980.step1.return.json, TD-TC-049980.step2.void-return.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-049983 → TD-TC-049983.step1.return.json, TD-TC-049983.step2.totals.json<br>TC-050010 → TD-TC-050010.json<br>TC-050011 → TD-TC-050011.step1.account-verification.json, TD-TC-050011.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560915435297098`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`497511`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-049751.json line 27](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049751.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-049655 → TD-TC-049655.step1.purchase.json, TD-TC-049655.step2.totals.json<br>TC-049687 → TD-TC-049687.step1.purchase.json, TD-TC-049687.step2.totals.json<br>TC-049717 → TD-TC-049717.step1.purchase.json, TD-TC-049717.step2.totals.json<br>TC-049747 → TD-TC-049747.step1.purchase.json, TD-TC-049747.step2.totals.json<br>TC-049775 → TD-TC-049775.step1.purchase.json, TD-TC-049775.step2.totals.json<br>TC-049807 → TD-TC-049807.step1.purchase.json, TD-TC-049807.step2.totals.json<br>TC-049824 → TD-TC-049824.step1.moto-purchase.json, TD-TC-049824.step2.totals.json<br>TC-049839 → TD-TC-049839.step1.moto-purchase.json, TD-TC-049839.step2.totals.json<br>TC-049850 → TD-TC-049850.step1.auth-only.json, TD-TC-049850.step2.completion.json, TD-TC-049850.step3.totals.json<br>TC-049851 → TD-TC-049851.step1.auth-only.json, TD-TC-049851.step2.totals.json<br>TC-049863 → TD-TC-049863.step1.auth-only.json, TD-TC-049863.step2.completion.json, TD-TC-049863.step3.totals.json<br>TC-049864 → TD-TC-049864.step1.auth-only.json, TD-TC-049864.step2.totals.json<br>TC-049876 → TD-TC-049876.step1.auth-only.json, TD-TC-049876.step2.completion.json, TD-TC-049876.step3.totals.json<br>TC-049877 → TD-TC-049877.step1.auth-only.json, TD-TC-049877.step2.totals.json<br>TC-049889 → TD-TC-049889.step1.auth-only.json, TD-TC-049889.step2.completion.json, TD-TC-049889.step3.totals.json<br>TC-049890 → TD-TC-049890.step1.auth-only.json, TD-TC-049890.step2.totals.json<br>TC-049902 → TD-TC-049902.step1.auth-only.json, TD-TC-049902.step2.completion.json, TD-TC-049902.step3.totals.json<br>TC-049903 → TD-TC-049903.step1.auth-only.json, TD-TC-049903.step2.totals.json<br>TC-049914 → TD-TC-049914.step1.auth-only.json, TD-TC-049914.step2.completion.json, TD-TC-049914.step3.totals.json<br>TC-049915 → TD-TC-049915.step1.auth-only.json, TD-TC-049915.step2.totals.json<br>TC-049923 → TD-TC-049923.step1.moto-auth-only.json, TD-TC-049923.step2.completion.json, TD-TC-049923.step3.totals.json<br>TC-049924 → TD-TC-049924.step1.moto-auth-only.json, TD-TC-049924.step2.totals.json<br>TC-049936 → TD-TC-049936.step1.moto-auth-only.json, TD-TC-049936.step2.completion.json, TD-TC-049936.step3.totals.json<br>TC-049937 → TD-TC-049937.step1.moto-auth-only.json, TD-TC-049937.step2.totals.json<br>TC-049946 → TD-TC-049946.step1.return.json, TD-TC-049946.step2.void-return.json, TD-TC-049946.step3.totals.json<br>TC-049947 → TD-TC-049947.step1.return.json, TD-TC-049947.step2.totals.json<br>TC-049955 → TD-TC-049955.step1.return.json, TD-TC-049955.step2.void-return.json, TD-TC-049955.step3.totals.json<br>TC-049956 → TD-TC-049956.step1.return.json, TD-TC-049956.step2.totals.json<br>TC-049964 → TD-TC-049964.step1.return.json, TD-TC-049964.step2.void-return.json, TD-TC-049964.step3.totals.json<br>TC-049965 → TD-TC-049965.step1.return.json, TD-TC-049965.step2.totals.json<br>TC-049973 → TD-TC-049973.step1.return.json, TD-TC-049973.step2.void-return.json, TD-TC-049973.step3.totals.json<br>TC-049974 → TD-TC-049974.step1.return.json, TD-TC-049974.step2.totals.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-049983 → TD-TC-049983.step1.return.json, TD-TC-049983.step2.totals.json<br>TC-049990 → TD-TC-049990.step1.return.json, TD-TC-049990.step2.void-return.json, TD-TC-049990.step3.totals.json<br>TC-049991 → TD-TC-049991.step1.return.json, TD-TC-049991.step2.totals.json<br>TC-049995 → TD-TC-049995.step1.account-verification.json, TD-TC-049995.step2.totals.json<br>TC-049999 → TD-TC-049999.step1.account-verification.json, TD-TC-049999.step2.totals.json<br>TC-050003 → TD-TC-050003.step1.account-verification.json, TD-TC-050003.step2.totals.json<br>TC-050007 → TD-TC-050007.step1.account-verification.json, TD-TC-050007.step2.totals.json<br>TC-050011 → TD-TC-050011.step1.account-verification.json, TD-TC-050011.step2.totals.json<br>TC-050014 → TD-TC-050014.step1.account-verification.json, TD-TC-050014.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049655** (BR93_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-049655.step1.purchase.json`, `TD-TC-049655.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049655.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568295000034875`**<br>• **Card Discretionary Block Data** = **`29111014208166419910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496551`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-049655.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`QUVWZ9SE`**<br>• **Software Version** = **`M20VZ6HW`**<br>• **Firmware Version** = **`ZJ6GWJ24`**<br>• **Sequence Number** = **`496552`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-049655.step2.totals.json line 20](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049655.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-049659 → TD-TC-049659.json<br>TC-050059 → TD-TC-050059.json<br>TC-050065 → TD-TC-050065.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049659** (BR93_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-049659.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5565139528221718`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-049659.json line 23](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_data/TD-TC-049659.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-049647 → TD-TC-049647.step1.purchase.json, TD-TC-049647.step2.reversal.json<br>TC-049648 → TD-TC-049648.step1.purchase.json, TD-TC-049648.step2.timeout-reversal.json<br>TC-049649 → TD-TC-049649.step1.purchase.json, TD-TC-049649.step2.timeout-reversal.json, TD-TC-049649.step3.timeout-reversal.json<br>TC-049651 → TD-TC-049651.step1.purchase.json, TD-TC-049651.step2.timeout-reversal.json<br>TC-049652 → TD-TC-049652.step1.purchase.json, TD-TC-049652.step2.timeout-reversal.json<br>TC-049653 → TD-TC-049653.step1.purchase.json, TD-TC-049653.step2.timeout-reversal.json, TD-TC-049653.step3.timeout-reversal.json, TD-TC-049653.step4.timeout-reversal.json<br>TC-049654 → TD-TC-049654.step1.purchase.json, TD-TC-049654.step2.reversal.json, TD-TC-049654.step3.totals.json<br>TC-049659 → TD-TC-049659.json<br>TC-049679 → TD-TC-049679.step1.purchase.json, TD-TC-049679.step2.reversal.json<br>TC-049680 → TD-TC-049680.step1.purchase.json, TD-TC-049680.step2.timeout-reversal.json<br>TC-049681 → TD-TC-049681.step1.purchase.json, TD-TC-049681.step2.timeout-reversal.json, TD-TC-049681.step3.timeout-reversal.json<br>TC-049683 → TD-TC-049683.step1.purchase.json, TD-TC-049683.step2.timeout-reversal.json<br>TC-049684 → TD-TC-049684.step1.purchase.json, TD-TC-049684.step2.timeout-reversal.json<br>TC-049685 → TD-TC-049685.step1.purchase.json, TD-TC-049685.step2.timeout-reversal.json, TD-TC-049685.step3.timeout-reversal.json, TD-TC-049685.step4.timeout-reversal.json<br>TC-049686 → TD-TC-049686.step1.purchase.json, TD-TC-049686.step2.reversal.json, TD-TC-049686.step3.totals.json<br>TC-049709 → TD-TC-049709.step1.purchase.json, TD-TC-049709.step2.reversal.json<br>TC-049710 → TD-TC-049710.step1.purchase.json, TD-TC-049710.step2.timeout-reversal.json<br>TC-049711 → TD-TC-049711.step1.purchase.json, TD-TC-049711.step2.timeout-reversal.json, TD-TC-049711.step3.timeout-reversal.json<br>TC-049713 → TD-TC-049713.step1.purchase.json, TD-TC-049713.step2.timeout-reversal.json<br>TC-049714 → TD-TC-049714.step1.purchase.json, TD-TC-049714.step2.timeout-reversal.json<br>TC-049715 → TD-TC-049715.step1.purchase.json, TD-TC-049715.step2.timeout-reversal.json, TD-TC-049715.step3.timeout-reversal.json, TD-TC-049715.step4.timeout-reversal.json<br>TC-049716 → TD-TC-049716.step1.purchase.json, TD-TC-049716.step2.reversal.json, TD-TC-049716.step3.totals.json<br>TC-049739 → TD-TC-049739.step1.purchase.json, TD-TC-049739.step2.reversal.json<br>TC-049740 → TD-TC-049740.step1.purchase.json, TD-TC-049740.step2.timeout-reversal.json<br>TC-049741 → TD-TC-049741.step1.purchase.json, TD-TC-049741.step2.timeout-reversal.json, TD-TC-049741.step3.timeout-reversal.json<br>TC-049743 → TD-TC-049743.step1.purchase.json, TD-TC-049743.step2.timeout-reversal.json<br>TC-049744 → TD-TC-049744.step1.purchase.json, TD-TC-049744.step2.timeout-reversal.json<br>TC-049745 → TD-TC-049745.step1.purchase.json, TD-TC-049745.step2.timeout-reversal.json, TD-TC-049745.step3.timeout-reversal.json, TD-TC-049745.step4.timeout-reversal.json<br>TC-049746 → TD-TC-049746.step1.purchase.json, TD-TC-049746.step2.reversal.json, TD-TC-049746.step3.totals.json<br>TC-049767 → TD-TC-049767.step1.purchase.json, TD-TC-049767.step2.reversal.json<br>TC-049768 → TD-TC-049768.step1.purchase.json, TD-TC-049768.step2.timeout-reversal.json<br>TC-049769 → TD-TC-049769.step1.purchase.json, TD-TC-049769.step2.timeout-reversal.json, TD-TC-049769.step3.timeout-reversal.json<br>TC-049771 → TD-TC-049771.step1.purchase.json, TD-TC-049771.step2.timeout-reversal.json<br>TC-049772 → TD-TC-049772.step1.purchase.json, TD-TC-049772.step2.timeout-reversal.json<br>TC-049773 → TD-TC-049773.step1.purchase.json, TD-TC-049773.step2.timeout-reversal.json, TD-TC-049773.step3.timeout-reversal.json, TD-TC-049773.step4.timeout-reversal.json<br>TC-049774 → TD-TC-049774.step1.purchase.json, TD-TC-049774.step2.reversal.json, TD-TC-049774.step3.totals.json<br>TC-049799 → TD-TC-049799.step1.purchase.json, TD-TC-049799.step2.reversal.json<br>TC-049800 → TD-TC-049800.step1.purchase.json, TD-TC-049800.step2.timeout-reversal.json<br>TC-049801 → TD-TC-049801.step1.purchase.json, TD-TC-049801.step2.timeout-reversal.json, TD-TC-049801.step3.timeout-reversal.json<br>TC-049803 → TD-TC-049803.step1.purchase.json, TD-TC-049803.step2.timeout-reversal.json<br>TC-049804 → TD-TC-049804.step1.purchase.json, TD-TC-049804.step2.timeout-reversal.json<br>TC-049805 → TD-TC-049805.step1.purchase.json, TD-TC-049805.step2.timeout-reversal.json, TD-TC-049805.step3.timeout-reversal.json, TD-TC-049805.step4.timeout-reversal.json<br>TC-049806 → TD-TC-049806.step1.purchase.json, TD-TC-049806.step2.reversal.json, TD-TC-049806.step3.totals.json<br>TC-049811 → TD-TC-049811.step1.moto-purchase.json, TD-TC-049811.step2.moto-reversal.json<br>TC-049818 → TD-TC-049818.step1.moto-purchase.json, TD-TC-049818.step2.moto-reversal.json<br>TC-049819 → TD-TC-049819.step1.moto-purchase.json, TD-TC-049819.step2.timeout-reversal.json<br>TC-049820 → TD-TC-049820.step1.moto-purchase.json, TD-TC-049820.step2.moto-reversal.json, TD-TC-049820.step3.moto-reversal.json<br>TC-049821 → TD-TC-049821.step1.moto-purchase.json, TD-TC-049821.step2.timeout-reversal.json, TD-TC-049821.step3.timeout-reversal.json<br>TC-049822 → TD-TC-049822.step1.moto-purchase.json, TD-TC-049822.step2.timeout-reversal.json<br>TC-049823 → TD-TC-049823.step1.moto-purchase.json, TD-TC-049823.step2.moto-reversal.json, TD-TC-049823.step3.totals.json<br>TC-049833 → TD-TC-049833.step1.moto-purchase.json, TD-TC-049833.step2.moto-reversal.json<br>TC-049834 → TD-TC-049834.step1.moto-purchase.json, TD-TC-049834.step2.timeout-reversal.json<br>TC-049835 → TD-TC-049835.step1.moto-purchase.json, TD-TC-049835.step2.moto-reversal.json, TD-TC-049835.step3.moto-reversal.json<br>TC-049836 → TD-TC-049836.step1.moto-purchase.json, TD-TC-049836.step2.timeout-reversal.json, TD-TC-049836.step3.timeout-reversal.json<br>TC-049837 → TD-TC-049837.step1.moto-purchase.json, TD-TC-049837.step2.timeout-reversal.json<br>TC-049838 → TD-TC-049838.step1.moto-purchase.json, TD-TC-049838.step2.moto-reversal.json, TD-TC-049838.step3.totals.json<br>TC-049846 → TD-TC-049846.step1.auth-only.json, TD-TC-049846.step2.completion.json, TD-TC-049846.step3.reversal.json<br>TC-049847 → TD-TC-049847.step1.auth-only.json, TD-TC-049847.step2.completion.json, TD-TC-049847.step3.timeout-reversal.json<br>TC-049859 → TD-TC-049859.step1.auth-only.json, TD-TC-049859.step2.completion.json, TD-TC-049859.step3.reversal.json<br>TC-049860 → TD-TC-049860.step1.auth-only.json, TD-TC-049860.step2.completion.json, TD-TC-049860.step3.timeout-reversal.json<br>TC-049872 → TD-TC-049872.step1.auth-only.json, TD-TC-049872.step2.completion.json, TD-TC-049872.step3.reversal.json<br>TC-049873 → TD-TC-049873.step1.auth-only.json, TD-TC-049873.step2.completion.json, TD-TC-049873.step3.timeout-reversal.json<br>TC-049885 → TD-TC-049885.step1.auth-only.json, TD-TC-049885.step2.completion.json, TD-TC-049885.step3.reversal.json<br>TC-049886 → TD-TC-049886.step1.auth-only.json, TD-TC-049886.step2.completion.json, TD-TC-049886.step3.timeout-reversal.json<br>TC-049898 → TD-TC-049898.step1.auth-only.json, TD-TC-049898.step2.completion.json, TD-TC-049898.step3.reversal.json<br>TC-049899 → TD-TC-049899.step1.auth-only.json, TD-TC-049899.step2.completion.json, TD-TC-049899.step3.timeout-reversal.json<br>TC-049910 → TD-TC-049910.step1.auth-only.json, TD-TC-049910.step2.completion.json, TD-TC-049910.step3.reversal.json<br>TC-049911 → TD-TC-049911.step1.auth-only.json, TD-TC-049911.step2.completion.json, TD-TC-049911.step3.timeout-reversal.json<br>TC-049940 → TD-TC-049940.step1.return.json, TD-TC-049940.step2.void-return.json<br>TC-049941 → TD-TC-049941.json<br>TC-049942 → TD-TC-049942.step1.return.json, TD-TC-049942.step2.void-return.json<br>TC-049943 → TD-TC-049943.step1.return.json, TD-TC-049943.step2.void-return.json<br>TC-049944 → TD-TC-049944.step1.return.json, TD-TC-049944.step2.void-return.json<br>TC-049945 → TD-TC-049945.step1.return.json, TD-TC-049945.step2.void-return.json, TD-TC-049945.step3.void-return.json<br>TC-049946 → TD-TC-049946.step1.return.json, TD-TC-049946.step2.void-return.json, TD-TC-049946.step3.totals.json<br>TC-049947 → TD-TC-049947.step1.return.json, TD-TC-049947.step2.totals.json<br>TC-049950 → TD-TC-049950.json<br>TC-049951 → TD-TC-049951.step1.return.json, TD-TC-049951.step2.void-return.json<br>TC-049952 → TD-TC-049952.step1.return.json, TD-TC-049952.step2.void-return.json<br>TC-049953 → TD-TC-049953.step1.return.json, TD-TC-049953.step2.void-return.json<br>TC-049954 → TD-TC-049954.step1.return.json, TD-TC-049954.step2.void-return.json, TD-TC-049954.step3.void-return.json<br>TC-049955 → TD-TC-049955.step1.return.json, TD-TC-049955.step2.void-return.json, TD-TC-049955.step3.totals.json<br>TC-049956 → TD-TC-049956.step1.return.json, TD-TC-049956.step2.totals.json<br>TC-049959 → TD-TC-049959.json<br>TC-049960 → TD-TC-049960.step1.return.json, TD-TC-049960.step2.void-return.json<br>TC-049961 → TD-TC-049961.step1.return.json, TD-TC-049961.step2.void-return.json<br>TC-049962 → TD-TC-049962.step1.return.json, TD-TC-049962.step2.void-return.json<br>TC-049963 → TD-TC-049963.step1.return.json, TD-TC-049963.step2.void-return.json, TD-TC-049963.step3.void-return.json<br>TC-049964 → TD-TC-049964.step1.return.json, TD-TC-049964.step2.void-return.json, TD-TC-049964.step3.totals.json<br>TC-049965 → TD-TC-049965.step1.return.json, TD-TC-049965.step2.totals.json<br>TC-049968 → TD-TC-049968.json<br>TC-049969 → TD-TC-049969.step1.return.json, TD-TC-049969.step2.void-return.json<br>TC-049970 → TD-TC-049970.step1.return.json, TD-TC-049970.step2.void-return.json<br>TC-049971 → TD-TC-049971.step1.return.json, TD-TC-049971.step2.void-return.json<br>TC-049972 → TD-TC-049972.step1.return.json, TD-TC-049972.step2.void-return.json, TD-TC-049972.step3.void-return.json<br>TC-049973 → TD-TC-049973.step1.return.json, TD-TC-049973.step2.void-return.json, TD-TC-049973.step3.totals.json<br>TC-049974 → TD-TC-049974.step1.return.json, TD-TC-049974.step2.totals.json<br>TC-049977 → TD-TC-049977.json<br>TC-049978 → TD-TC-049978.step1.return.json, TD-TC-049978.step2.void-return.json<br>TC-049979 → TD-TC-049979.step1.return.json, TD-TC-049979.step2.void-return.json<br>TC-049980 → TD-TC-049980.step1.return.json, TD-TC-049980.step2.void-return.json<br>TC-049981 → TD-TC-049981.step1.return.json, TD-TC-049981.step2.void-return.json, TD-TC-049981.step3.void-return.json<br>TC-049982 → TD-TC-049982.step1.return.json, TD-TC-049982.step2.void-return.json, TD-TC-049982.step3.totals.json<br>TC-049983 → TD-TC-049983.step1.return.json, TD-TC-049983.step2.totals.json<br>TC-049985 → TD-TC-049985.json<br>TC-049986 → TD-TC-049986.step1.return.json, TD-TC-049986.step2.void-return.json<br>TC-049987 → TD-TC-049987.step1.return.json, TD-TC-049987.step2.void-return.json<br>TC-049988 → TD-TC-049988.step1.return.json, TD-TC-049988.step2.void-return.json<br>TC-049989 → TD-TC-049989.step1.return.json, TD-TC-049989.step2.void-return.json, TD-TC-049989.step3.void-return.json<br>TC-049990 → TD-TC-049990.step1.return.json, TD-TC-049990.step2.void-return.json, TD-TC-049990.step3.totals.json<br>TC-049991 → TD-TC-049991.step1.return.json, TD-TC-049991.step2.totals.json<br>TC-049994 → TD-TC-049994.json<br>TC-049995 → TD-TC-049995.step1.account-verification.json, TD-TC-049995.step2.totals.json<br>TC-049998 → TD-TC-049998.json<br>TC-049999 → TD-TC-049999.step1.account-verification.json, TD-TC-049999.step2.totals.json<br>TC-050002 → TD-TC-050002.json<br>TC-050003 → TD-TC-050003.step1.account-verification.json, TD-TC-050003.step2.totals.json<br>TC-050006 → TD-TC-050006.json<br>TC-050007 → TD-TC-050007.step1.account-verification.json, TD-TC-050007.step2.totals.json<br>TC-050010 → TD-TC-050010.json<br>TC-050011 → TD-TC-050011.step1.account-verification.json, TD-TC-050011.step2.totals.json<br>TC-050013 → TD-TC-050013.json<br>TC-050014 → TD-TC-050014.step1.account-verification.json, TD-TC-050014.step2.totals.json<br>TC-050023 → TD-TC-050023.step1.purchase.json, TD-TC-050023.step2.reversal.json, TD-TC-050023.step3.reversal.json<br>TC-050026 → TD-TC-050026.step1.purchase.json, TD-TC-050026.step2.reversal.json, TD-TC-050026.step3.reversal.json<br>TC-050029 → TD-TC-050029.step1.purchase.json, TD-TC-050029.step2.reversal.json, TD-TC-050029.step3.reversal.json<br>TC-050032 → TD-TC-050032.step1.purchase.json, TD-TC-050032.step2.reversal.json, TD-TC-050032.step3.reversal.json<br>TC-050035 → TD-TC-050035.step1.purchase.json, TD-TC-050035.step2.reversal.json, TD-TC-050035.step3.reversal.json<br>TC-050047 → TD-TC-050047.json<br>TC-050048 → TD-TC-050048.json<br>TC-050049 → TD-TC-050049.json<br>TC-050050 → TD-TC-050050.json<br>TC-050051 → TD-TC-050051.json<br>TC-050059 → TD-TC-050059.json<br>TC-050065 → TD-TC-050065.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049628.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049647** (BR93_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-049647.step1.purchase.json`, `TD-TC-049647.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049647.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567331914526697`**<br>• **Card Discretionary Block Data** = **`28031016637193418410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496471`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-049647.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567331914526697`**<br>• **Card Discretionary Block Data** = **`2803`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496471`**<br>• **Approval Number** = **`QU0Y8Z`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-049629 → TD-TC-049629.json<br>TC-049635 → TD-TC-049635.json<br>TC-049643 → TD-TC-049643.json<br>TC-049661 → TD-TC-049661.json<br>TC-049667 → TD-TC-049667.json<br>TC-049675 → TD-TC-049675.json<br>TC-049691 → TD-TC-049691.json<br>TC-049697 → TD-TC-049697.json<br>TC-049705 → TD-TC-049705.json<br>TC-049721 → TD-TC-049721.json<br>TC-049727 → TD-TC-049727.json<br>TC-049735 → TD-TC-049735.json<br>TC-049751 → TD-TC-049751.json<br>TC-049757 → TD-TC-049757.json<br>TC-049765 → TD-TC-049765.json<br>TC-049781 → TD-TC-049781.json<br>TC-049787 → TD-TC-049787.json<br>TC-049795 → TD-TC-049795.json<br>TC-050052 → TD-TC-050052.json<br>TC-050053 → TD-TC-050053.json<br>TC-050054 → TD-TC-050054.json<br>TC-050055 → TD-TC-050055.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049629** (BR93_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049629.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563136312770878`**<br>• **Card Discretionary Block Data** = **`29021013476237128510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/alliance_data_systems_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A7 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3<br><br>**Recorded review:** `31958c6d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A8 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `7d9dc45d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A9 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 039 returned only when the request had I-049/26<br><br>**Recorded review:** `ec132642`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when the request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A10 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `159faf9e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A11 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `6a75a11d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A12 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `7718e5a0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A13 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 047 returned only for Visa with I-049/30 in the request<br><br>**Recorded review:** `82a46472`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-049751/049752/049753; Prompt Code 0050 (proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-049751/049752/049753.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30 in the request

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-049639`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-049639 step1/step2; Appendix C-3 (PDF p.506) lists Alliance Data Systems (92) as a Proprietary authorizer, so the validator's 020 Credit is not supported, but 050 is Valero's proprietary code (compendium p.274) - BUYPASS must confirm the Alliance Data card type.<br><br>**Action:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `4403ba7f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049639** (BR93_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049639.step1.purchase.json`, `TD-TC-049639.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (Card Type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-049639 step1/step2; Appendix C-3 (PDF p.506) lists Alliance Data Systems (92) as a Proprietary authorizer, so the validator's 020 Credit is not supported, but 050 is Valero's proprietary code (compendium p.274) - BUYPASS must confirm the Alliance Data card type. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-049628`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened TD-TC-049628 step1/step2; Alliance Data Systems is a Proprietary authorizer (Appendix C-3, PDF p.506), so 020 Credit is not supported, while 050 is another brand's proprietary code - the right card type must be confirmed by BUYPASS.<br><br>**Action:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `4fc92c45`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049628** (BR93_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-049628.step1.purchase.json`, `TD-TC-049628.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (Card Type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-049628 step1/step2; Alliance Data Systems is a Proprietary authorizer (Appendix C-3, PDF p.506), so 020 Credit is not supported, while 050 is another brand's proprietary code - the right card type must be confirmed by BUYPASS. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-049920`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened TD-TC-049920 step1/step2 and the test case (its own SME_QUESTION); Appendix G (code G 6 / B) only names 6 = Mail/Phone Purchase and B = Mail/Phone Authorization Only, no rule states the completion code.<br><br>**Action:** completion transaction type stated by ATL105<br><br>**Recorded review:** `8ade222c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049920** (BR93_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-049920.step1.moto-auth-only.json`, `TD-TC-049920.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050 after B050 Mail/Phone Authorization Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-049920 step1/step2 and the test case (its own SME_QUESTION); Appendix G (code G 6 / B) only names 6 = Mail/Phone Purchase and B = Mail/Phone Authorization Only, no rule states the completion code. ⚠️<br><br>**Step 4: Action.** completion transaction type stated by ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-049628`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened test case TC-049628 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `96185211`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049628** (BR93_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-049628.step1.purchase.json`, `TD-TC-049628.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened test case TC-049628 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-049751`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-049751.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm.<br><br>**Action:** expiry format for stored credentials as stated by BUYPASS<br><br>**Recorded review:** `aa13e0d6`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049751** (BR93_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049751.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0229 with Table 005 = 101 (Credential on File)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-049751.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials as stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-049850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened TD-TC-049850 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion.<br><br>**Action:** to confirm whether the Authorization Only leaves an AO bucket after its completion<br><br>**Recorded review:** `7cbe4f17`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049850** (BR93_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-049850.step1.auth-only.json`, `TD-TC-049850.step2.completion.json`, `TD-TC-049850.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 totals → Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `PR only; no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-049850 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion. ⚠️<br><br>**Step 4: Action.** to confirm whether the Authorization Only leaves an AO bucket after its completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-049947`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened TD-TC-049947 step1 (return 7050, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts, so BUYPASS must confirm.<br><br>**Action:** negative amount (-1500), whose representation ATL105 does not define<br><br>**Recorded review:** `6d639921`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049947** (BR93_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-049947.step1.return.json`, `TD-TC-049947.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 totals → Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened TD-TC-049947 step1 (return 7050, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** negative amount (-1500), whose representation ATL105 does not define

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-049642 → TD-TC-049642.step1.purchase.json, TD-TC-049642.step2.timeout-reversal.json<br>TC-049672 → TD-TC-049672.step1.purchase.json, TD-TC-049672.step2.reversal.json<br>TC-049674 → TD-TC-049674.step1.purchase.json, TD-TC-049674.step2.timeout-reversal.json<br>TC-049702 → TD-TC-049702.step1.purchase.json, TD-TC-049702.step2.reversal.json<br>TC-049704 → TD-TC-049704.step1.purchase.json, TD-TC-049704.step2.timeout-reversal.json<br>TC-049732 → TD-TC-049732.step1.purchase.json, TD-TC-049732.step2.reversal.json<br>TC-049734 → TD-TC-049734.step1.purchase.json, TD-TC-049734.step2.timeout-reversal.json<br>TC-049762 → TD-TC-049762.step1.purchase.json, TD-TC-049762.step2.reversal.json<br>TC-049764 → TD-TC-049764.step1.purchase.json, TD-TC-049764.step2.timeout-reversal.json<br>TC-049792 → TD-TC-049792.step1.purchase.json, TD-TC-049792.step2.reversal.json<br>TC-049794 → TD-TC-049794.step1.purchase.json, TD-TC-049794.step2.timeout-reversal.json<br>TC-049814 → TD-TC-049814.step1.moto-purchase.json, TD-TC-049814.step2.moto-reversal.json<br>TC-049816 → TD-TC-049816.step1.moto-purchase.json, TD-TC-049816.step2.timeout-reversal.json<br>TC-049829 → TD-TC-049829.step1.moto-purchase.json, TD-TC-049829.step2.moto-reversal.json<br>TC-049831 → TD-TC-049831.step1.moto-purchase.json, TD-TC-049831.step2.timeout-reversal.json<br>TC-049844 → TD-TC-049844.step1.auth-only.json, TD-TC-049844.step2.completion.json<br>TC-049857 → TD-TC-049857.step1.auth-only.json, TD-TC-049857.step2.completion.json<br>TC-049870 → TD-TC-049870.step1.auth-only.json, TD-TC-049870.step2.completion.json<br>TC-049883 → TD-TC-049883.step1.auth-only.json, TD-TC-049883.step2.completion.json<br>TC-049896 → TD-TC-049896.step1.auth-only.json, TD-TC-049896.step2.completion.json<br>TC-049908 → TD-TC-049908.step1.auth-only.json, TD-TC-049908.step2.completion.json<br>TC-049921 → TD-TC-049921.step1.moto-auth-only.json, TD-TC-049921.step2.completion.json<br>TC-049934 → TD-TC-049934.step1.moto-auth-only.json, TD-TC-049934.step2.completion.json<br>TC-049943 → TD-TC-049943.step1.return.json, TD-TC-049943.step2.void-return.json<br>TC-049952 → TD-TC-049952.step1.return.json, TD-TC-049952.step2.void-return.json<br>TC-049961 → TD-TC-049961.step1.return.json, TD-TC-049961.step2.void-return.json<br>TC-049970 → TD-TC-049970.step1.return.json, TD-TC-049970.step2.void-return.json<br>TC-049979 → TD-TC-049979.step1.return.json, TD-TC-049979.step2.void-return.json<br>TC-049987 → TD-TC-049987.step1.return.json, TD-TC-049987.step2.void-return.json<br>TC-050053 → TD-TC-050053.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049642** (BR93_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049642.step1.purchase.json`, `TD-TC-049642.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-049642.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-049640`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened TD-TC-049640 step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br><br>**Conclusion:** a second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `8526a65a`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/alliance_data_systems_proprietary/Alliance_Data_Systems_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049640** (BR93_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-049640.step1.purchase.json`, `TD-TC-049640.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-049640 step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
