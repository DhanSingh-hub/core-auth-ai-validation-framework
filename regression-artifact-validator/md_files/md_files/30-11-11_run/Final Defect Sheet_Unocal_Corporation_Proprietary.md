# Run Set 30-11-2026: Defect Sheet (Unocal Corporation Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-43b37c48d7`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `unocal_corporation_proprietary:main:20261201-155933-f1e439` (status `finalized`)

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

**Main:** [Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-25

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

26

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (12 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

26

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `unocal_corporation_proprietary@20261201-155933-f1e439`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-050654 → TD-TC-050654.step1.purchase.json, TD-TC-050654.step2.reversal.json<br>TC-050655 → TD-TC-050655.step1.purchase.json, TD-TC-050655.step2.reversal.json<br>TC-050656 → TD-TC-050656.step1.purchase.json, TD-TC-050656.step2.timeout-reversal.json<br>TC-050657 → TD-TC-050657.step1.purchase.json, TD-TC-050657.step2.timeout-reversal.json<br>TC-050662 → TD-TC-050662.step1.purchase.json, TD-TC-050662.step2.reversal.json<br>TC-050663 → TD-TC-050663.step1.purchase.json, TD-TC-050663.step2.timeout-reversal.json<br>TC-050664 → TD-TC-050664.step1.purchase.json, TD-TC-050664.step2.timeout-reversal.json, TD-TC-050664.step3.timeout-reversal.json<br>TC-050665 → TD-TC-050665.step1.purchase.json, TD-TC-050665.step2.timeout-reversal.json<br>TC-050666 → TD-TC-050666.step1.purchase.json, TD-TC-050666.step2.timeout-reversal.json<br>TC-050667 → TD-TC-050667.step1.purchase.json, TD-TC-050667.step2.timeout-reversal.json<br>TC-050668 → TD-TC-050668.step1.purchase.json, TD-TC-050668.step2.timeout-reversal.json, TD-TC-050668.step3.timeout-reversal.json, TD-TC-050668.step4.timeout-reversal.json<br>TC-050669 → TD-TC-050669.step1.purchase.json, TD-TC-050669.step2.reversal.json, TD-TC-050669.step3.totals.json<br>TC-050684 → TD-TC-050684.step1.purchase.json, TD-TC-050684.step2.reversal.json<br>TC-050685 → TD-TC-050685.step1.purchase.json, TD-TC-050685.step2.reversal.json<br>TC-050686 → TD-TC-050686.step1.purchase.json, TD-TC-050686.step2.timeout-reversal.json<br>TC-050687 → TD-TC-050687.step1.purchase.json, TD-TC-050687.step2.timeout-reversal.json<br>TC-050692 → TD-TC-050692.step1.purchase.json, TD-TC-050692.step2.reversal.json<br>TC-050693 → TD-TC-050693.step1.purchase.json, TD-TC-050693.step2.timeout-reversal.json<br>TC-050694 → TD-TC-050694.step1.purchase.json, TD-TC-050694.step2.timeout-reversal.json, TD-TC-050694.step3.timeout-reversal.json<br>TC-050695 → TD-TC-050695.step1.purchase.json, TD-TC-050695.step2.timeout-reversal.json<br>TC-050696 → TD-TC-050696.step1.purchase.json, TD-TC-050696.step2.timeout-reversal.json<br>TC-050697 → TD-TC-050697.step1.purchase.json, TD-TC-050697.step2.timeout-reversal.json<br>TC-050698 → TD-TC-050698.step1.purchase.json, TD-TC-050698.step2.timeout-reversal.json, TD-TC-050698.step3.timeout-reversal.json, TD-TC-050698.step4.timeout-reversal.json<br>TC-050699 → TD-TC-050699.step1.purchase.json, TD-TC-050699.step2.reversal.json, TD-TC-050699.step3.totals.json<br>TC-050714 → TD-TC-050714.step1.purchase.json, TD-TC-050714.step2.reversal.json<br>TC-050715 → TD-TC-050715.step1.purchase.json, TD-TC-050715.step2.reversal.json<br>TC-050716 → TD-TC-050716.step1.purchase.json, TD-TC-050716.step2.timeout-reversal.json<br>TC-050717 → TD-TC-050717.step1.purchase.json, TD-TC-050717.step2.timeout-reversal.json<br>TC-050720 → TD-TC-050720.step1.purchase.json, TD-TC-050720.step2.reversal.json<br>TC-050721 → TD-TC-050721.step1.purchase.json, TD-TC-050721.step2.timeout-reversal.json<br>TC-050722 → TD-TC-050722.step1.purchase.json, TD-TC-050722.step2.timeout-reversal.json, TD-TC-050722.step3.timeout-reversal.json<br>TC-050723 → TD-TC-050723.step1.purchase.json, TD-TC-050723.step2.timeout-reversal.json<br>TC-050724 → TD-TC-050724.step1.purchase.json, TD-TC-050724.step2.timeout-reversal.json<br>TC-050725 → TD-TC-050725.step1.purchase.json, TD-TC-050725.step2.timeout-reversal.json<br>TC-050726 → TD-TC-050726.step1.purchase.json, TD-TC-050726.step2.timeout-reversal.json, TD-TC-050726.step3.timeout-reversal.json, TD-TC-050726.step4.timeout-reversal.json<br>TC-050727 → TD-TC-050727.step1.purchase.json, TD-TC-050727.step2.reversal.json, TD-TC-050727.step3.totals.json<br>TC-050764 → TD-TC-050764.step1.moto-purchase.json, TD-TC-050764.step2.moto-reversal.json<br>TC-050766 → TD-TC-050766.step1.moto-purchase.json, TD-TC-050766.step2.moto-reversal.json<br>TC-050767 → TD-TC-050767.step1.moto-purchase.json, TD-TC-050767.step2.moto-reversal.json<br>TC-050768 → TD-TC-050768.step1.moto-purchase.json, TD-TC-050768.step2.timeout-reversal.json<br>TC-050769 → TD-TC-050769.step1.moto-purchase.json, TD-TC-050769.step2.timeout-reversal.json<br>TC-050771 → TD-TC-050771.step1.moto-purchase.json, TD-TC-050771.step2.moto-reversal.json<br>TC-050772 → TD-TC-050772.step1.moto-purchase.json, TD-TC-050772.step2.timeout-reversal.json<br>TC-050773 → TD-TC-050773.step1.moto-purchase.json, TD-TC-050773.step2.moto-reversal.json, TD-TC-050773.step3.moto-reversal.json<br>TC-050774 → TD-TC-050774.step1.moto-purchase.json, TD-TC-050774.step2.timeout-reversal.json, TD-TC-050774.step3.timeout-reversal.json<br>TC-050775 → TD-TC-050775.step1.moto-purchase.json, TD-TC-050775.step2.timeout-reversal.json<br>TC-050776 → TD-TC-050776.step1.moto-purchase.json, TD-TC-050776.step2.moto-reversal.json, TD-TC-050776.step3.totals.json<br>TC-050781 → TD-TC-050781.step1.moto-purchase.json, TD-TC-050781.step2.moto-reversal.json<br>TC-050782 → TD-TC-050782.step1.moto-purchase.json, TD-TC-050782.step2.moto-reversal.json<br>TC-050783 → TD-TC-050783.step1.moto-purchase.json, TD-TC-050783.step2.timeout-reversal.json<br>TC-050784 → TD-TC-050784.step1.moto-purchase.json, TD-TC-050784.step2.timeout-reversal.json<br>TC-050786 → TD-TC-050786.step1.moto-purchase.json, TD-TC-050786.step2.moto-reversal.json<br>TC-050787 → TD-TC-050787.step1.moto-purchase.json, TD-TC-050787.step2.timeout-reversal.json<br>TC-050788 → TD-TC-050788.step1.moto-purchase.json, TD-TC-050788.step2.moto-reversal.json, TD-TC-050788.step3.moto-reversal.json<br>TC-050789 → TD-TC-050789.step1.moto-purchase.json, TD-TC-050789.step2.timeout-reversal.json, TD-TC-050789.step3.timeout-reversal.json<br>TC-050790 → TD-TC-050790.step1.moto-purchase.json, TD-TC-050790.step2.timeout-reversal.json<br>TC-050791 → TD-TC-050791.step1.moto-purchase.json, TD-TC-050791.step2.moto-reversal.json, TD-TC-050791.step3.totals.json<br>TC-050825 → TD-TC-050825.step1.auth-only.json, TD-TC-050825.step2.completion.json, TD-TC-050825.step3.reversal.json<br>TC-050826 → TD-TC-050826.step1.auth-only.json, TD-TC-050826.step2.completion.json, TD-TC-050826.step3.timeout-reversal.json<br>TC-050838 → TD-TC-050838.step1.auth-only.json, TD-TC-050838.step2.completion.json, TD-TC-050838.step3.reversal.json<br>TC-050839 → TD-TC-050839.step1.auth-only.json, TD-TC-050839.step2.completion.json, TD-TC-050839.step3.timeout-reversal.json<br>TC-050851 → TD-TC-050851.step1.auth-only.json, TD-TC-050851.step2.completion.json, TD-TC-050851.step3.reversal.json<br>TC-050852 → TD-TC-050852.step1.auth-only.json, TD-TC-050852.step2.completion.json, TD-TC-050852.step3.timeout-reversal.json<br>TC-050913 → TD-TC-050913.step1.return.json, TD-TC-050913.step2.void-return.json<br>TC-050914 → TD-TC-050914.step1.return.json, TD-TC-050914.step2.void-return.json<br>TC-050915 → TD-TC-050915.step1.return.json, TD-TC-050915.step2.void-return.json<br>TC-050916 → TD-TC-050916.step1.return.json, TD-TC-050916.step2.void-return.json, TD-TC-050916.step3.void-return.json<br>TC-050917 → TD-TC-050917.step1.return.json, TD-TC-050917.step2.void-return.json, TD-TC-050917.step3.totals.json<br>TC-050922 → TD-TC-050922.step1.return.json, TD-TC-050922.step2.void-return.json<br>TC-050923 → TD-TC-050923.step1.return.json, TD-TC-050923.step2.void-return.json<br>TC-050924 → TD-TC-050924.step1.return.json, TD-TC-050924.step2.void-return.json<br>TC-050925 → TD-TC-050925.step1.return.json, TD-TC-050925.step2.void-return.json, TD-TC-050925.step3.void-return.json<br>TC-050926 → TD-TC-050926.step1.return.json, TD-TC-050926.step2.void-return.json, TD-TC-050926.step3.totals.json<br>TC-050931 → TD-TC-050931.step1.return.json, TD-TC-050931.step2.void-return.json<br>TC-050932 → TD-TC-050932.step1.return.json, TD-TC-050932.step2.void-return.json<br>TC-050933 → TD-TC-050933.step1.return.json, TD-TC-050933.step2.void-return.json<br>TC-050934 → TD-TC-050934.step1.return.json, TD-TC-050934.step2.void-return.json, TD-TC-050934.step3.void-return.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050982 → TD-TC-050982.step1.purchase.json, TD-TC-050982.step2.reversal.json, TD-TC-050982.step3.reversal.json<br>TC-050985 → TD-TC-050985.step1.purchase.json, TD-TC-050985.step2.reversal.json, TD-TC-050985.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-050654.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3010 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050654** (BR95_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050654.step1.purchase.json`, `TD-TC-050654.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050654.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533649019931871`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`506541`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050654.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533649019931871`**<br>• **Card Discretionary Block Data** = **`1030`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`C2BFTJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-050654.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `1030` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3010` - the expiry as YYMM (the original's MMYY `1030` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3010 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-050654.step2.reversal.json line 15](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050654.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**102 TCs** (Main)<br>TC-050592 → TD-TC-050592.step1.purchase.json, TD-TC-050592.step2.reversal.json<br>TC-050593 → TD-TC-050593.step1.purchase.json, TD-TC-050593.step2.reversal.json<br>TC-050594 → TD-TC-050594.step1.purchase.json, TD-TC-050594.step2.timeout-reversal.json<br>TC-050595 → TD-TC-050595.step1.purchase.json, TD-TC-050595.step2.timeout-reversal.json<br>TC-050602 → TD-TC-050602.step1.purchase.json, TD-TC-050602.step2.timeout-reversal.json, TD-TC-050602.step3.timeout-reversal.json<br>TC-050603 → TD-TC-050603.step1.purchase.json, TD-TC-050603.step2.timeout-reversal.json<br>TC-050613 → TD-TC-050613.json<br>TC-050624 → TD-TC-050624.step1.purchase.json, TD-TC-050624.step2.reversal.json<br>TC-050625 → TD-TC-050625.step1.purchase.json, TD-TC-050625.step2.reversal.json<br>TC-050626 → TD-TC-050626.step1.purchase.json, TD-TC-050626.step2.timeout-reversal.json<br>TC-050627 → TD-TC-050627.step1.purchase.json, TD-TC-050627.step2.timeout-reversal.json<br>TC-050634 → TD-TC-050634.step1.purchase.json, TD-TC-050634.step2.timeout-reversal.json, TD-TC-050634.step3.timeout-reversal.json<br>TC-050635 → TD-TC-050635.step1.purchase.json, TD-TC-050635.step2.timeout-reversal.json<br>TC-050654 → TD-TC-050654.step1.purchase.json, TD-TC-050654.step2.reversal.json<br>TC-050655 → TD-TC-050655.step1.purchase.json, TD-TC-050655.step2.reversal.json<br>TC-050656 → TD-TC-050656.step1.purchase.json, TD-TC-050656.step2.timeout-reversal.json<br>TC-050657 → TD-TC-050657.step1.purchase.json, TD-TC-050657.step2.timeout-reversal.json<br>TC-050664 → TD-TC-050664.step1.purchase.json, TD-TC-050664.step2.timeout-reversal.json, TD-TC-050664.step3.timeout-reversal.json<br>TC-050665 → TD-TC-050665.step1.purchase.json, TD-TC-050665.step2.timeout-reversal.json<br>TC-050684 → TD-TC-050684.step1.purchase.json, TD-TC-050684.step2.reversal.json<br>TC-050685 → TD-TC-050685.step1.purchase.json, TD-TC-050685.step2.reversal.json<br>TC-050686 → TD-TC-050686.step1.purchase.json, TD-TC-050686.step2.timeout-reversal.json<br>TC-050687 → TD-TC-050687.step1.purchase.json, TD-TC-050687.step2.timeout-reversal.json<br>TC-050694 → TD-TC-050694.step1.purchase.json, TD-TC-050694.step2.timeout-reversal.json, TD-TC-050694.step3.timeout-reversal.json<br>TC-050695 → TD-TC-050695.step1.purchase.json, TD-TC-050695.step2.timeout-reversal.json<br>TC-050714 → TD-TC-050714.step1.purchase.json, TD-TC-050714.step2.reversal.json<br>TC-050715 → TD-TC-050715.step1.purchase.json, TD-TC-050715.step2.reversal.json<br>TC-050716 → TD-TC-050716.step1.purchase.json, TD-TC-050716.step2.timeout-reversal.json<br>TC-050717 → TD-TC-050717.step1.purchase.json, TD-TC-050717.step2.timeout-reversal.json<br>TC-050722 → TD-TC-050722.step1.purchase.json, TD-TC-050722.step2.timeout-reversal.json, TD-TC-050722.step3.timeout-reversal.json<br>TC-050723 → TD-TC-050723.step1.purchase.json, TD-TC-050723.step2.timeout-reversal.json<br>TC-050744 → TD-TC-050744.step1.purchase.json, TD-TC-050744.step2.reversal.json<br>TC-050745 → TD-TC-050745.step1.purchase.json, TD-TC-050745.step2.reversal.json<br>TC-050746 → TD-TC-050746.step1.purchase.json, TD-TC-050746.step2.timeout-reversal.json<br>TC-050747 → TD-TC-050747.step1.purchase.json, TD-TC-050747.step2.timeout-reversal.json<br>TC-050754 → TD-TC-050754.step1.purchase.json, TD-TC-050754.step2.timeout-reversal.json, TD-TC-050754.step3.timeout-reversal.json<br>TC-050755 → TD-TC-050755.step1.purchase.json, TD-TC-050755.step2.timeout-reversal.json<br>TC-050766 → TD-TC-050766.step1.moto-purchase.json, TD-TC-050766.step2.moto-reversal.json<br>TC-050767 → TD-TC-050767.step1.moto-purchase.json, TD-TC-050767.step2.moto-reversal.json<br>TC-050768 → TD-TC-050768.step1.moto-purchase.json, TD-TC-050768.step2.timeout-reversal.json<br>TC-050769 → TD-TC-050769.step1.moto-purchase.json, TD-TC-050769.step2.timeout-reversal.json<br>TC-050773 → TD-TC-050773.step1.moto-purchase.json, TD-TC-050773.step2.moto-reversal.json, TD-TC-050773.step3.moto-reversal.json<br>TC-050774 → TD-TC-050774.step1.moto-purchase.json, TD-TC-050774.step2.timeout-reversal.json, TD-TC-050774.step3.timeout-reversal.json<br>TC-050781 → TD-TC-050781.step1.moto-purchase.json, TD-TC-050781.step2.moto-reversal.json<br>TC-050782 → TD-TC-050782.step1.moto-purchase.json, TD-TC-050782.step2.moto-reversal.json<br>TC-050783 → TD-TC-050783.step1.moto-purchase.json, TD-TC-050783.step2.timeout-reversal.json<br>TC-050784 → TD-TC-050784.step1.moto-purchase.json, TD-TC-050784.step2.timeout-reversal.json<br>TC-050788 → TD-TC-050788.step1.moto-purchase.json, TD-TC-050788.step2.moto-reversal.json, TD-TC-050788.step3.moto-reversal.json<br>TC-050789 → TD-TC-050789.step1.moto-purchase.json, TD-TC-050789.step2.timeout-reversal.json, TD-TC-050789.step3.timeout-reversal.json<br>TC-050796 → TD-TC-050796.step1.auth-only.json, TD-TC-050796.step2.completion.json<br>TC-050797 → TD-TC-050797.step1.auth-only.json, TD-TC-050797.step2.completion.json<br>TC-050806 → TD-TC-050806.step1.auth-only.json, TD-TC-050806.step2.completion.json<br>TC-050809 → TD-TC-050809.step1.auth-only.json, TD-TC-050809.step2.completion.json<br>TC-050810 → TD-TC-050810.step1.auth-only.json, TD-TC-050810.step2.completion.json<br>TC-050819 → TD-TC-050819.step1.auth-only.json, TD-TC-050819.step2.completion.json<br>TC-050822 → TD-TC-050822.step1.auth-only.json, TD-TC-050822.step2.completion.json<br>TC-050823 → TD-TC-050823.step1.auth-only.json, TD-TC-050823.step2.completion.json<br>TC-050832 → TD-TC-050832.step1.auth-only.json, TD-TC-050832.step2.completion.json<br>TC-050835 → TD-TC-050835.step1.auth-only.json, TD-TC-050835.step2.completion.json<br>TC-050836 → TD-TC-050836.step1.auth-only.json, TD-TC-050836.step2.completion.json<br>TC-050845 → TD-TC-050845.step1.auth-only.json, TD-TC-050845.step2.completion.json<br>TC-050848 → TD-TC-050848.step1.auth-only.json, TD-TC-050848.step2.completion.json<br>TC-050849 → TD-TC-050849.step1.auth-only.json, TD-TC-050849.step2.completion.json<br>TC-050857 → TD-TC-050857.step1.auth-only.json, TD-TC-050857.step2.completion.json<br>TC-050860 → TD-TC-050860.step1.auth-only.json, TD-TC-050860.step2.completion.json<br>TC-050861 → TD-TC-050861.step1.auth-only.json, TD-TC-050861.step2.completion.json<br>TC-050870 → TD-TC-050870.step1.auth-only.json, TD-TC-050870.step2.completion.json<br>TC-050873 → TD-TC-050873.step1.moto-auth-only.json, TD-TC-050873.step2.completion.json<br>TC-050874 → TD-TC-050874.step1.moto-auth-only.json, TD-TC-050874.step2.completion.json<br>TC-050879 → TD-TC-050879.step1.moto-auth-only.json, TD-TC-050879.step2.completion.json<br>TC-050881 → TD-TC-050881.json<br>TC-050882 → TD-TC-050882.json<br>TC-050883 → TD-TC-050883.json<br>TC-050884 → TD-TC-050884.json<br>TC-050886 → TD-TC-050886.step1.moto-auth-only.json, TD-TC-050886.step2.completion.json<br>TC-050887 → TD-TC-050887.step1.moto-auth-only.json, TD-TC-050887.step2.completion.json<br>TC-050891 → TD-TC-050891.step1.moto-auth-only.json, TD-TC-050891.step2.completion.json<br>TC-050895 → TD-TC-050895.step1.return.json, TD-TC-050895.step2.void-return.json<br>TC-050896 → TD-TC-050896.step1.return.json, TD-TC-050896.step2.void-return.json<br>TC-050898 → TD-TC-050898.step1.return.json, TD-TC-050898.step2.void-return.json, TD-TC-050898.step3.void-return.json<br>TC-050904 → TD-TC-050904.step1.return.json, TD-TC-050904.step2.void-return.json<br>TC-050905 → TD-TC-050905.step1.return.json, TD-TC-050905.step2.void-return.json<br>TC-050907 → TD-TC-050907.step1.return.json, TD-TC-050907.step2.void-return.json, TD-TC-050907.step3.void-return.json<br>TC-050913 → TD-TC-050913.step1.return.json, TD-TC-050913.step2.void-return.json<br>TC-050914 → TD-TC-050914.step1.return.json, TD-TC-050914.step2.void-return.json<br>TC-050916 → TD-TC-050916.step1.return.json, TD-TC-050916.step2.void-return.json, TD-TC-050916.step3.void-return.json<br>TC-050922 → TD-TC-050922.step1.return.json, TD-TC-050922.step2.void-return.json<br>TC-050923 → TD-TC-050923.step1.return.json, TD-TC-050923.step2.void-return.json<br>TC-050925 → TD-TC-050925.step1.return.json, TD-TC-050925.step2.void-return.json, TD-TC-050925.step3.void-return.json<br>TC-050931 → TD-TC-050931.step1.return.json, TD-TC-050931.step2.void-return.json<br>TC-050932 → TD-TC-050932.step1.return.json, TD-TC-050932.step2.void-return.json<br>TC-050934 → TD-TC-050934.step1.return.json, TD-TC-050934.step2.void-return.json, TD-TC-050934.step3.void-return.json<br>TC-050939 → TD-TC-050939.step1.return.json, TD-TC-050939.step2.void-return.json<br>TC-050940 → TD-TC-050940.step1.return.json, TD-TC-050940.step2.void-return.json<br>TC-050942 → TD-TC-050942.step1.return.json, TD-TC-050942.step2.void-return.json, TD-TC-050942.step3.void-return.json<br>TC-050976 → TD-TC-050976.step1.purchase.json, TD-TC-050976.step2.reversal.json, TD-TC-050976.step3.reversal.json<br>TC-050979 → TD-TC-050979.step1.purchase.json, TD-TC-050979.step2.reversal.json, TD-TC-050979.step3.reversal.json<br>TC-050982 → TD-TC-050982.step1.purchase.json, TD-TC-050982.step2.reversal.json, TD-TC-050982.step3.reversal.json<br>TC-050985 → TD-TC-050985.step1.purchase.json, TD-TC-050985.step2.reversal.json, TD-TC-050985.step3.reversal.json<br>TC-050988 → TD-TC-050988.step1.purchase.json, TD-TC-050988.step2.reversal.json, TD-TC-050988.step3.reversal.json<br>TC-051005 → TD-TC-051005.json<br>TC-051006 → TD-TC-051006.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 0077 (Unocal Proprietary)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050592** (BR95_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050592.step1.purchase.json`, `TD-TC-050592.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050592.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ❌<br>• **Account Number** = **`5568332027125608`**<br>• **Card Discretionary Block Data** = **`28051017699499153110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050592.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5568332027125608`**<br>• **Card Discretionary Block Data** = **`2805`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`JE6WA8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** '0050' has Card Type '050', not 020 (Credit). ❌<br>• **Actual** = `0050` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** 0077 (Unocal Proprietary)<br><br>**Check by hand:** step 1, [TD-TC-050592.step1.purchase.json line 10](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050592.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-050803 → TD-TC-050803.step1.auth-only.json, TD-TC-050803.step2.completion.json, TD-TC-050803.step3.totals.json<br>TC-050804 → TD-TC-050804.step1.auth-only.json, TD-TC-050804.step2.totals.json<br>TC-050816 → TD-TC-050816.step1.auth-only.json, TD-TC-050816.step2.completion.json, TD-TC-050816.step3.totals.json<br>TC-050817 → TD-TC-050817.step1.auth-only.json, TD-TC-050817.step2.totals.json<br>TC-050829 → TD-TC-050829.step1.auth-only.json, TD-TC-050829.step2.completion.json, TD-TC-050829.step3.totals.json<br>TC-050830 → TD-TC-050830.step1.auth-only.json, TD-TC-050830.step2.totals.json<br>TC-050842 → TD-TC-050842.step1.auth-only.json, TD-TC-050842.step2.completion.json, TD-TC-050842.step3.totals.json<br>TC-050843 → TD-TC-050843.step1.auth-only.json, TD-TC-050843.step2.totals.json<br>TC-050855 → TD-TC-050855.step1.auth-only.json, TD-TC-050855.step2.completion.json, TD-TC-050855.step3.totals.json<br>TC-050856 → TD-TC-050856.step1.auth-only.json, TD-TC-050856.step2.totals.json<br>TC-050867 → TD-TC-050867.step1.auth-only.json, TD-TC-050867.step2.completion.json, TD-TC-050867.step3.totals.json<br>TC-050868 → TD-TC-050868.step1.auth-only.json, TD-TC-050868.step2.totals.json<br>TC-050876 → TD-TC-050876.step1.moto-auth-only.json, TD-TC-050876.step2.completion.json, TD-TC-050876.step3.totals.json<br>TC-050877 → TD-TC-050877.step1.moto-auth-only.json, TD-TC-050877.step2.totals.json<br>TC-050889 → TD-TC-050889.step1.moto-auth-only.json, TD-TC-050889.step2.completion.json, TD-TC-050889.step3.totals.json<br>TC-050890 → TD-TC-050890.step1.moto-auth-only.json, TD-TC-050890.step2.totals.json<br>TC-050899 → TD-TC-050899.step1.return.json, TD-TC-050899.step2.void-return.json, TD-TC-050899.step3.totals.json<br>TC-050908 → TD-TC-050908.step1.return.json, TD-TC-050908.step2.void-return.json, TD-TC-050908.step3.totals.json<br>TC-050917 → TD-TC-050917.step1.return.json, TD-TC-050917.step2.void-return.json, TD-TC-050917.step3.totals.json<br>TC-050926 → TD-TC-050926.step1.return.json, TD-TC-050926.step2.void-return.json, TD-TC-050926.step3.totals.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050943 → TD-TC-050943.step1.return.json, TD-TC-050943.step2.void-return.json, TD-TC-050943.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050803** (BR95_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-050803.step1.auth-only.json`, `TD-TC-050803.step2.completion.json`, `TD-TC-050803.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050803.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5567883443889673`**<br>• **Card Discretionary Block Data** = **`32031014775638799410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`508031`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050803.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567883443889673`**<br>• **Card Discretionary Block Data** = **`3203`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`508031`**<br>• **Approval Number** = **`BN43PS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-050803.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MAJ4S5YN`**<br>• **Software Version** = **`DSB3SYHK`**<br>• **Firmware Version** = **`K5RO5DSB`**<br>• **Sequence Number** = **`508032`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-050803.step3.totals.json line 5](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050803.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**269 TCs** (Main)<br>TC-050581 → TD-TC-050581.step1.purchase.json, TD-TC-050581.step2.reversal.json<br>TC-050582 → TD-TC-050582.json<br>TC-050583 → TD-TC-050583.json<br>TC-050584 → TD-TC-050584.json<br>TC-050585 → TD-TC-050585.json<br>TC-050586 → TD-TC-050586.json<br>TC-050588 → TD-TC-050588.json<br>TC-050589 → TD-TC-050589.json<br>TC-050590 → TD-TC-050590.json<br>TC-050591 → TD-TC-050591.json<br>TC-050596 → TD-TC-050596.json<br>TC-050598 → TD-TC-050598.json<br>TC-050599 → TD-TC-050599.json<br>TC-050600 → TD-TC-050600.step1.purchase.json, TD-TC-050600.step2.reversal.json<br>TC-050601 → TD-TC-050601.step1.purchase.json, TD-TC-050601.step2.timeout-reversal.json<br>TC-050604 → TD-TC-050604.step1.purchase.json, TD-TC-050604.step2.timeout-reversal.json<br>TC-050605 → TD-TC-050605.step1.purchase.json, TD-TC-050605.step2.timeout-reversal.json<br>TC-050606 → TD-TC-050606.step1.purchase.json, TD-TC-050606.step2.timeout-reversal.json, TD-TC-050606.step3.timeout-reversal.json, TD-TC-050606.step4.timeout-reversal.json<br>TC-050607 → TD-TC-050607.step1.purchase.json, TD-TC-050607.step2.reversal.json, TD-TC-050607.step3.totals.json<br>TC-050608 → TD-TC-050608.step1.purchase.json, TD-TC-050608.step2.totals.json<br>TC-050609 → TD-TC-050609.json<br>TC-050610 → TD-TC-050610.json<br>TC-050612 → TD-TC-050612.json<br>TC-050614 → TD-TC-050614.json<br>TC-050615 → TD-TC-050615.json<br>TC-050616 → TD-TC-050616.json<br>TC-050617 → TD-TC-050617.json<br>TC-050618 → TD-TC-050618.json<br>TC-050620 → TD-TC-050620.json<br>TC-050621 → TD-TC-050621.json<br>TC-050622 → TD-TC-050622.json<br>TC-050623 → TD-TC-050623.json<br>TC-050628 → TD-TC-050628.json<br>TC-050630 → TD-TC-050630.json<br>TC-050631 → TD-TC-050631.json<br>TC-050632 → TD-TC-050632.step1.purchase.json, TD-TC-050632.step2.reversal.json<br>TC-050633 → TD-TC-050633.step1.purchase.json, TD-TC-050633.step2.timeout-reversal.json<br>TC-050636 → TD-TC-050636.step1.purchase.json, TD-TC-050636.step2.timeout-reversal.json<br>TC-050637 → TD-TC-050637.step1.purchase.json, TD-TC-050637.step2.timeout-reversal.json<br>TC-050638 → TD-TC-050638.step1.purchase.json, TD-TC-050638.step2.timeout-reversal.json, TD-TC-050638.step3.timeout-reversal.json, TD-TC-050638.step4.timeout-reversal.json<br>TC-050639 → TD-TC-050639.step1.purchase.json, TD-TC-050639.step2.reversal.json, TD-TC-050639.step3.totals.json<br>TC-050640 → TD-TC-050640.step1.purchase.json, TD-TC-050640.step2.totals.json<br>TC-050641 → TD-TC-050641.json<br>TC-050642 → TD-TC-050642.json<br>TC-050644 → TD-TC-050644.json<br>TC-050645 → TD-TC-050645.json<br>TC-050646 → TD-TC-050646.json<br>TC-050647 → TD-TC-050647.json<br>TC-050648 → TD-TC-050648.json<br>TC-050650 → TD-TC-050650.json<br>TC-050651 → TD-TC-050651.json<br>TC-050652 → TD-TC-050652.json<br>TC-050653 → TD-TC-050653.json<br>TC-050658 → TD-TC-050658.json<br>TC-050660 → TD-TC-050660.json<br>TC-050661 → TD-TC-050661.json<br>TC-050662 → TD-TC-050662.step1.purchase.json, TD-TC-050662.step2.reversal.json<br>TC-050663 → TD-TC-050663.step1.purchase.json, TD-TC-050663.step2.timeout-reversal.json<br>TC-050666 → TD-TC-050666.step1.purchase.json, TD-TC-050666.step2.timeout-reversal.json<br>TC-050667 → TD-TC-050667.step1.purchase.json, TD-TC-050667.step2.timeout-reversal.json<br>TC-050668 → TD-TC-050668.step1.purchase.json, TD-TC-050668.step2.timeout-reversal.json, TD-TC-050668.step3.timeout-reversal.json, TD-TC-050668.step4.timeout-reversal.json<br>TC-050669 → TD-TC-050669.step1.purchase.json, TD-TC-050669.step2.reversal.json, TD-TC-050669.step3.totals.json<br>TC-050670 → TD-TC-050670.step1.purchase.json, TD-TC-050670.step2.totals.json<br>TC-050671 → TD-TC-050671.json<br>TC-050672 → TD-TC-050672.json<br>TC-050674 → TD-TC-050674.json<br>TC-050675 → TD-TC-050675.json<br>TC-050676 → TD-TC-050676.json<br>TC-050677 → TD-TC-050677.json<br>TC-050678 → TD-TC-050678.json<br>TC-050680 → TD-TC-050680.json<br>TC-050681 → TD-TC-050681.json<br>TC-050682 → TD-TC-050682.json<br>TC-050683 → TD-TC-050683.json<br>TC-050688 → TD-TC-050688.json<br>TC-050690 → TD-TC-050690.json<br>TC-050691 → TD-TC-050691.json<br>TC-050692 → TD-TC-050692.step1.purchase.json, TD-TC-050692.step2.reversal.json<br>TC-050693 → TD-TC-050693.step1.purchase.json, TD-TC-050693.step2.timeout-reversal.json<br>TC-050696 → TD-TC-050696.step1.purchase.json, TD-TC-050696.step2.timeout-reversal.json<br>TC-050697 → TD-TC-050697.step1.purchase.json, TD-TC-050697.step2.timeout-reversal.json<br>TC-050698 → TD-TC-050698.step1.purchase.json, TD-TC-050698.step2.timeout-reversal.json, TD-TC-050698.step3.timeout-reversal.json, TD-TC-050698.step4.timeout-reversal.json<br>TC-050699 → TD-TC-050699.step1.purchase.json, TD-TC-050699.step2.reversal.json, TD-TC-050699.step3.totals.json<br>TC-050700 → TD-TC-050700.step1.purchase.json, TD-TC-050700.step2.totals.json<br>TC-050701 → TD-TC-050701.json<br>TC-050702 → TD-TC-050702.json<br>TC-050704 → TD-TC-050704.json<br>TC-050705 → TD-TC-050705.json<br>TC-050706 → TD-TC-050706.json<br>TC-050707 → TD-TC-050707.json<br>TC-050708 → TD-TC-050708.json<br>TC-050710 → TD-TC-050710.json<br>TC-050711 → TD-TC-050711.json<br>TC-050712 → TD-TC-050712.json<br>TC-050713 → TD-TC-050713.json<br>TC-050718 → TD-TC-050718.json<br>TC-050719 → TD-TC-050719.json<br>TC-050720 → TD-TC-050720.step1.purchase.json, TD-TC-050720.step2.reversal.json<br>TC-050721 → TD-TC-050721.step1.purchase.json, TD-TC-050721.step2.timeout-reversal.json<br>TC-050724 → TD-TC-050724.step1.purchase.json, TD-TC-050724.step2.timeout-reversal.json<br>TC-050725 → TD-TC-050725.step1.purchase.json, TD-TC-050725.step2.timeout-reversal.json<br>TC-050726 → TD-TC-050726.step1.purchase.json, TD-TC-050726.step2.timeout-reversal.json, TD-TC-050726.step3.timeout-reversal.json, TD-TC-050726.step4.timeout-reversal.json<br>TC-050727 → TD-TC-050727.step1.purchase.json, TD-TC-050727.step2.reversal.json, TD-TC-050727.step3.totals.json<br>TC-050728 → TD-TC-050728.step1.purchase.json, TD-TC-050728.step2.totals.json<br>TC-050729 → TD-TC-050729.json<br>TC-050730 → TD-TC-050730.json<br>TC-050733 → TD-TC-050733.json<br>TC-050734 → TD-TC-050734.json<br>TC-050735 → TD-TC-050735.json<br>TC-050736 → TD-TC-050736.json<br>TC-050737 → TD-TC-050737.json<br>TC-050738 → TD-TC-050738.json<br>TC-050740 → TD-TC-050740.json<br>TC-050741 → TD-TC-050741.json<br>TC-050742 → TD-TC-050742.json<br>TC-050743 → TD-TC-050743.json<br>TC-050748 → TD-TC-050748.json<br>TC-050750 → TD-TC-050750.json<br>TC-050751 → TD-TC-050751.json<br>TC-050752 → TD-TC-050752.step1.purchase.json, TD-TC-050752.step2.reversal.json<br>TC-050753 → TD-TC-050753.step1.purchase.json, TD-TC-050753.step2.timeout-reversal.json<br>TC-050756 → TD-TC-050756.step1.purchase.json, TD-TC-050756.step2.timeout-reversal.json<br>TC-050757 → TD-TC-050757.step1.purchase.json, TD-TC-050757.step2.timeout-reversal.json<br>TC-050758 → TD-TC-050758.step1.purchase.json, TD-TC-050758.step2.timeout-reversal.json, TD-TC-050758.step3.timeout-reversal.json, TD-TC-050758.step4.timeout-reversal.json<br>TC-050759 → TD-TC-050759.step1.purchase.json, TD-TC-050759.step2.reversal.json, TD-TC-050759.step3.totals.json<br>TC-050760 → TD-TC-050760.step1.purchase.json, TD-TC-050760.step2.totals.json<br>TC-050761 → TD-TC-050761.json<br>TC-050762 → TD-TC-050762.json<br>TC-050764 → TD-TC-050764.step1.moto-purchase.json, TD-TC-050764.step2.moto-reversal.json<br>TC-050765 → TD-TC-050765.json<br>TC-050770 → TD-TC-050770.json<br>TC-050771 → TD-TC-050771.step1.moto-purchase.json, TD-TC-050771.step2.moto-reversal.json<br>TC-050772 → TD-TC-050772.step1.moto-purchase.json, TD-TC-050772.step2.timeout-reversal.json<br>TC-050775 → TD-TC-050775.step1.moto-purchase.json, TD-TC-050775.step2.timeout-reversal.json<br>TC-050776 → TD-TC-050776.step1.moto-purchase.json, TD-TC-050776.step2.moto-reversal.json, TD-TC-050776.step3.totals.json<br>TC-050777 → TD-TC-050777.step1.moto-purchase.json, TD-TC-050777.step2.totals.json<br>TC-050780 → TD-TC-050780.json<br>TC-050785 → TD-TC-050785.json<br>TC-050786 → TD-TC-050786.step1.moto-purchase.json, TD-TC-050786.step2.moto-reversal.json<br>TC-050787 → TD-TC-050787.step1.moto-purchase.json, TD-TC-050787.step2.timeout-reversal.json<br>TC-050790 → TD-TC-050790.step1.moto-purchase.json, TD-TC-050790.step2.timeout-reversal.json<br>TC-050791 → TD-TC-050791.step1.moto-purchase.json, TD-TC-050791.step2.moto-reversal.json, TD-TC-050791.step3.totals.json<br>TC-050792 → TD-TC-050792.step1.moto-purchase.json, TD-TC-050792.step2.totals.json<br>TC-050794 → TD-TC-050794.step1.auth-only.json, TD-TC-050794.step2.completion.json<br>TC-050795 → TD-TC-050795.json<br>TC-050798 → TD-TC-050798.step1.auth-only.json, TD-TC-050798.step2.completion.json<br>TC-050799 → TD-TC-050799.step1.auth-only.json, TD-TC-050799.step2.completion.json, TD-TC-050799.step3.reversal.json<br>TC-050800 → TD-TC-050800.step1.auth-only.json, TD-TC-050800.step2.completion.json, TD-TC-050800.step3.timeout-reversal.json<br>TC-050801 → TD-TC-050801.step1.auth-only.json, TD-TC-050801.step2.completion.json<br>TC-050802 → TD-TC-050802.step1.auth-only.json, TD-TC-050802.step2.completion.json<br>TC-050803 → TD-TC-050803.step1.auth-only.json, TD-TC-050803.step2.completion.json, TD-TC-050803.step3.totals.json<br>TC-050804 → TD-TC-050804.step1.auth-only.json, TD-TC-050804.step2.totals.json<br>TC-050808 → TD-TC-050808.json<br>TC-050811 → TD-TC-050811.step1.auth-only.json, TD-TC-050811.step2.completion.json<br>TC-050812 → TD-TC-050812.step1.auth-only.json, TD-TC-050812.step2.completion.json, TD-TC-050812.step3.reversal.json<br>TC-050813 → TD-TC-050813.step1.auth-only.json, TD-TC-050813.step2.completion.json, TD-TC-050813.step3.timeout-reversal.json<br>TC-050814 → TD-TC-050814.step1.auth-only.json, TD-TC-050814.step2.completion.json<br>TC-050815 → TD-TC-050815.step1.auth-only.json, TD-TC-050815.step2.completion.json<br>TC-050816 → TD-TC-050816.step1.auth-only.json, TD-TC-050816.step2.completion.json, TD-TC-050816.step3.totals.json<br>TC-050817 → TD-TC-050817.step1.auth-only.json, TD-TC-050817.step2.totals.json<br>TC-050821 → TD-TC-050821.json<br>TC-050824 → TD-TC-050824.step1.auth-only.json, TD-TC-050824.step2.completion.json<br>TC-050825 → TD-TC-050825.step1.auth-only.json, TD-TC-050825.step2.completion.json, TD-TC-050825.step3.reversal.json<br>TC-050826 → TD-TC-050826.step1.auth-only.json, TD-TC-050826.step2.completion.json, TD-TC-050826.step3.timeout-reversal.json<br>TC-050827 → TD-TC-050827.step1.auth-only.json, TD-TC-050827.step2.completion.json<br>TC-050828 → TD-TC-050828.step1.auth-only.json, TD-TC-050828.step2.completion.json<br>TC-050829 → TD-TC-050829.step1.auth-only.json, TD-TC-050829.step2.completion.json, TD-TC-050829.step3.totals.json<br>TC-050830 → TD-TC-050830.step1.auth-only.json, TD-TC-050830.step2.totals.json<br>TC-050834 → TD-TC-050834.json<br>TC-050837 → TD-TC-050837.step1.auth-only.json, TD-TC-050837.step2.completion.json<br>TC-050838 → TD-TC-050838.step1.auth-only.json, TD-TC-050838.step2.completion.json, TD-TC-050838.step3.reversal.json<br>TC-050839 → TD-TC-050839.step1.auth-only.json, TD-TC-050839.step2.completion.json, TD-TC-050839.step3.timeout-reversal.json<br>TC-050840 → TD-TC-050840.step1.auth-only.json, TD-TC-050840.step2.completion.json<br>TC-050841 → TD-TC-050841.step1.auth-only.json, TD-TC-050841.step2.completion.json<br>TC-050842 → TD-TC-050842.step1.auth-only.json, TD-TC-050842.step2.completion.json, TD-TC-050842.step3.totals.json<br>TC-050843 → TD-TC-050843.step1.auth-only.json, TD-TC-050843.step2.totals.json<br>TC-050847 → TD-TC-050847.json<br>TC-050850 → TD-TC-050850.step1.auth-only.json, TD-TC-050850.step2.completion.json<br>TC-050851 → TD-TC-050851.step1.auth-only.json, TD-TC-050851.step2.completion.json, TD-TC-050851.step3.reversal.json<br>TC-050852 → TD-TC-050852.step1.auth-only.json, TD-TC-050852.step2.completion.json, TD-TC-050852.step3.timeout-reversal.json<br>TC-050853 → TD-TC-050853.step1.auth-only.json, TD-TC-050853.step2.completion.json<br>TC-050854 → TD-TC-050854.step1.auth-only.json, TD-TC-050854.step2.completion.json<br>TC-050855 → TD-TC-050855.step1.auth-only.json, TD-TC-050855.step2.completion.json, TD-TC-050855.step3.totals.json<br>TC-050856 → TD-TC-050856.step1.auth-only.json, TD-TC-050856.step2.totals.json<br>TC-050859 → TD-TC-050859.json<br>TC-050862 → TD-TC-050862.step1.auth-only.json, TD-TC-050862.step2.completion.json<br>TC-050863 → TD-TC-050863.step1.auth-only.json, TD-TC-050863.step2.completion.json, TD-TC-050863.step3.reversal.json<br>TC-050864 → TD-TC-050864.step1.auth-only.json, TD-TC-050864.step2.completion.json, TD-TC-050864.step3.timeout-reversal.json<br>TC-050865 → TD-TC-050865.step1.auth-only.json, TD-TC-050865.step2.completion.json<br>TC-050866 → TD-TC-050866.step1.auth-only.json, TD-TC-050866.step2.completion.json<br>TC-050867 → TD-TC-050867.step1.auth-only.json, TD-TC-050867.step2.completion.json, TD-TC-050867.step3.totals.json<br>TC-050868 → TD-TC-050868.step1.auth-only.json, TD-TC-050868.step2.totals.json<br>TC-050872 → TD-TC-050872.json<br>TC-050875 → TD-TC-050875.step1.moto-auth-only.json, TD-TC-050875.step2.completion.json<br>TC-050876 → TD-TC-050876.step1.moto-auth-only.json, TD-TC-050876.step2.completion.json, TD-TC-050876.step3.totals.json<br>TC-050877 → TD-TC-050877.step1.moto-auth-only.json, TD-TC-050877.step2.totals.json<br>TC-050885 → TD-TC-050885.json<br>TC-050888 → TD-TC-050888.step1.moto-auth-only.json, TD-TC-050888.step2.completion.json<br>TC-050889 → TD-TC-050889.step1.moto-auth-only.json, TD-TC-050889.step2.completion.json, TD-TC-050889.step3.totals.json<br>TC-050890 → TD-TC-050890.step1.moto-auth-only.json, TD-TC-050890.step2.totals.json<br>TC-050893 → TD-TC-050893.step1.return.json, TD-TC-050893.step2.void-return.json<br>TC-050894 → TD-TC-050894.json<br>TC-050897 → TD-TC-050897.step1.return.json, TD-TC-050897.step2.void-return.json<br>TC-050899 → TD-TC-050899.step1.return.json, TD-TC-050899.step2.void-return.json, TD-TC-050899.step3.totals.json<br>TC-050900 → TD-TC-050900.step1.return.json, TD-TC-050900.step2.totals.json<br>TC-050903 → TD-TC-050903.json<br>TC-050906 → TD-TC-050906.step1.return.json, TD-TC-050906.step2.void-return.json<br>TC-050908 → TD-TC-050908.step1.return.json, TD-TC-050908.step2.void-return.json, TD-TC-050908.step3.totals.json<br>TC-050909 → TD-TC-050909.step1.return.json, TD-TC-050909.step2.totals.json<br>TC-050912 → TD-TC-050912.json<br>TC-050915 → TD-TC-050915.step1.return.json, TD-TC-050915.step2.void-return.json<br>TC-050917 → TD-TC-050917.step1.return.json, TD-TC-050917.step2.void-return.json, TD-TC-050917.step3.totals.json<br>TC-050918 → TD-TC-050918.step1.return.json, TD-TC-050918.step2.totals.json<br>TC-050921 → TD-TC-050921.json<br>TC-050924 → TD-TC-050924.step1.return.json, TD-TC-050924.step2.void-return.json<br>TC-050926 → TD-TC-050926.step1.return.json, TD-TC-050926.step2.void-return.json, TD-TC-050926.step3.totals.json<br>TC-050927 → TD-TC-050927.step1.return.json, TD-TC-050927.step2.totals.json<br>TC-050930 → TD-TC-050930.json<br>TC-050933 → TD-TC-050933.step1.return.json, TD-TC-050933.step2.void-return.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050936 → TD-TC-050936.step1.return.json, TD-TC-050936.step2.totals.json<br>TC-050938 → TD-TC-050938.json<br>TC-050941 → TD-TC-050941.step1.return.json, TD-TC-050941.step2.void-return.json<br>TC-050943 → TD-TC-050943.step1.return.json, TD-TC-050943.step2.void-return.json, TD-TC-050943.step3.totals.json<br>TC-050944 → TD-TC-050944.step1.return.json, TD-TC-050944.step2.totals.json<br>TC-050947 → TD-TC-050947.json<br>TC-050948 → TD-TC-050948.step1.account-verification.json, TD-TC-050948.step2.totals.json<br>TC-050951 → TD-TC-050951.json<br>TC-050952 → TD-TC-050952.step1.account-verification.json, TD-TC-050952.step2.totals.json<br>TC-050955 → TD-TC-050955.json<br>TC-050956 → TD-TC-050956.step1.account-verification.json, TD-TC-050956.step2.totals.json<br>TC-050959 → TD-TC-050959.json<br>TC-050960 → TD-TC-050960.step1.account-verification.json, TD-TC-050960.step2.totals.json<br>TC-050963 → TD-TC-050963.json<br>TC-050964 → TD-TC-050964.step1.account-verification.json, TD-TC-050964.step2.totals.json<br>TC-050966 → TD-TC-050966.json<br>TC-050967 → TD-TC-050967.step1.account-verification.json, TD-TC-050967.step2.totals.json<br>TC-050970 → TD-TC-050970.json<br>TC-050971 → TD-TC-050971.json<br>TC-050972 → TD-TC-050972.json<br>TC-050973 → TD-TC-050973.json<br>TC-050974 → TD-TC-050974.json<br>TC-050975 → TD-TC-050975.json<br>TC-050978 → TD-TC-050978.json<br>TC-050981 → TD-TC-050981.json<br>TC-050984 → TD-TC-050984.json<br>TC-050987 → TD-TC-050987.json<br>TC-050990 → TD-TC-050990.json<br>TC-050992 → TD-TC-050992.json<br>TC-050994 → TD-TC-050994.json<br>TC-050996 → TD-TC-050996.json<br>TC-050998 → TD-TC-050998.json<br>TC-051000 → TD-TC-051000.json<br>TC-051001 → TD-TC-051001.json<br>TC-051002 → TD-TC-051002.json<br>TC-051003 → TD-TC-051003.json<br>TC-051004 → TD-TC-051004.json<br>TC-051011 → TD-TC-051011.json<br>TC-051012 → TD-TC-051012.json<br>TC-051013 → TD-TC-051013.json<br>TC-051014 → TD-TC-051014.json<br>TC-051015 → TD-TC-051015.json<br>TC-051016 → TD-TC-051016.json<br>TC-051017 → TD-TC-051017.json<br>TC-051018 → TD-TC-051018.json<br>TC-051019 → TD-TC-051019.json<br>TC-051020 → TD-TC-051020.json<br>TC-051021 → TD-TC-051021.json<br>TC-051022 → TD-TC-051022.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 0077 (Unocal Proprietary)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050581** (BR95_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-050581.step1.purchase.json`, `TD-TC-050581.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050581.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ❌<br>• **Account Number** = **`5561136885897621`**<br>• **Card Discretionary Block Data** = **`29091013291125464310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br><br>**Step 2 file: `TD-TC-050581.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5561136885897621`**<br>• **Card Discretionary Block Data** = **`2909`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505811`**<br>• **Approval Number** = **`OBXFHN`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**What is wrong.** '0050' has Card Type '050', not 020 (Credit). ❌<br>• **Actual** = `0050` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** 0077 (Unocal Proprietary)<br><br>**Check by hand:** step 1, [TD-TC-050581.step1.purchase.json line 10](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050581.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-050714 → TD-TC-050714.step1.purchase.json, TD-TC-050714.step2.reversal.json<br>TC-050715 → TD-TC-050715.step1.purchase.json, TD-TC-050715.step2.reversal.json<br>TC-050716 → TD-TC-050716.step1.purchase.json, TD-TC-050716.step2.timeout-reversal.json<br>TC-050717 → TD-TC-050717.step1.purchase.json, TD-TC-050717.step2.timeout-reversal.json<br>TC-050722 → TD-TC-050722.step1.purchase.json, TD-TC-050722.step2.timeout-reversal.json, TD-TC-050722.step3.timeout-reversal.json<br>TC-050723 → TD-TC-050723.step1.purchase.json, TD-TC-050723.step2.timeout-reversal.json<br>TC-050781 → TD-TC-050781.step1.moto-purchase.json, TD-TC-050781.step2.moto-reversal.json<br>TC-050782 → TD-TC-050782.step1.moto-purchase.json, TD-TC-050782.step2.moto-reversal.json<br>TC-050783 → TD-TC-050783.step1.moto-purchase.json, TD-TC-050783.step2.timeout-reversal.json<br>TC-050784 → TD-TC-050784.step1.moto-purchase.json, TD-TC-050784.step2.timeout-reversal.json<br>TC-050788 → TD-TC-050788.step1.moto-purchase.json, TD-TC-050788.step2.moto-reversal.json, TD-TC-050788.step3.moto-reversal.json<br>TC-050789 → TD-TC-050789.step1.moto-purchase.json, TD-TC-050789.step2.timeout-reversal.json, TD-TC-050789.step3.timeout-reversal.json<br>TC-050848 → TD-TC-050848.step1.auth-only.json, TD-TC-050848.step2.completion.json<br>TC-050849 → TD-TC-050849.step1.auth-only.json, TD-TC-050849.step2.completion.json<br>TC-050857 → TD-TC-050857.step1.auth-only.json, TD-TC-050857.step2.completion.json<br>TC-050886 → TD-TC-050886.step1.moto-auth-only.json, TD-TC-050886.step2.completion.json<br>TC-050887 → TD-TC-050887.step1.moto-auth-only.json, TD-TC-050887.step2.completion.json<br>TC-050891 → TD-TC-050891.step1.moto-auth-only.json, TD-TC-050891.step2.completion.json<br>TC-050931 → TD-TC-050931.step1.return.json, TD-TC-050931.step2.void-return.json<br>TC-050932 → TD-TC-050932.step1.return.json, TD-TC-050932.step2.void-return.json<br>TC-050934 → TD-TC-050934.step1.return.json, TD-TC-050934.step2.void-return.json, TD-TC-050934.step3.void-return.json<br>TC-051005 → TD-TC-051005.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050714** (BR95_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050714.step1.purchase.json`, `TD-TC-050714.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050714.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532636461939289`**<br>• **Card Discretionary Block Data** = **`0531`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`507141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-050714.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532636461939289`**<br>• **Card Discretionary Block Data** = **`0531`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`QFA3GE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-050714.step1.purchase.json line 27](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050714.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-051005 → TD-TC-051005.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051005** (BR95_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-051005.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5532397047790932`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-051005.json line 27](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-051005.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-051007 → TD-TC-051007.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051007** (BR95_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-051007.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5564138168619430`**<br>• **Card Discretionary Block Data** = **`27091018109196555710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510071`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-051007.json line 24](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-051007.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-050704 → TD-TC-050704.json<br>TC-050705 → TD-TC-050705.json<br>TC-050706 → TD-TC-050706.json<br>TC-050707 → TD-TC-050707.json<br>TC-050708 → TD-TC-050708.json<br>TC-050710 → TD-TC-050710.json<br>TC-050711 → TD-TC-050711.json<br>TC-050712 → TD-TC-050712.json<br>TC-050713 → TD-TC-050713.json<br>TC-050718 → TD-TC-050718.json<br>TC-050719 → TD-TC-050719.json<br>TC-050720 → TD-TC-050720.step1.purchase.json, TD-TC-050720.step2.reversal.json<br>TC-050721 → TD-TC-050721.step1.purchase.json, TD-TC-050721.step2.timeout-reversal.json<br>TC-050724 → TD-TC-050724.step1.purchase.json, TD-TC-050724.step2.timeout-reversal.json<br>TC-050725 → TD-TC-050725.step1.purchase.json, TD-TC-050725.step2.timeout-reversal.json<br>TC-050726 → TD-TC-050726.step1.purchase.json, TD-TC-050726.step2.timeout-reversal.json, TD-TC-050726.step3.timeout-reversal.json, TD-TC-050726.step4.timeout-reversal.json<br>TC-050727 → TD-TC-050727.step1.purchase.json, TD-TC-050727.step2.reversal.json, TD-TC-050727.step3.totals.json<br>TC-050728 → TD-TC-050728.step1.purchase.json, TD-TC-050728.step2.totals.json<br>TC-050729 → TD-TC-050729.json<br>TC-050730 → TD-TC-050730.json<br>TC-050733 → TD-TC-050733.json<br>TC-050780 → TD-TC-050780.json<br>TC-050785 → TD-TC-050785.json<br>TC-050786 → TD-TC-050786.step1.moto-purchase.json, TD-TC-050786.step2.moto-reversal.json<br>TC-050787 → TD-TC-050787.step1.moto-purchase.json, TD-TC-050787.step2.timeout-reversal.json<br>TC-050790 → TD-TC-050790.step1.moto-purchase.json, TD-TC-050790.step2.timeout-reversal.json<br>TC-050791 → TD-TC-050791.step1.moto-purchase.json, TD-TC-050791.step2.moto-reversal.json, TD-TC-050791.step3.totals.json<br>TC-050792 → TD-TC-050792.step1.moto-purchase.json, TD-TC-050792.step2.totals.json<br>TC-050847 → TD-TC-050847.json<br>TC-050850 → TD-TC-050850.step1.auth-only.json, TD-TC-050850.step2.completion.json<br>TC-050851 → TD-TC-050851.step1.auth-only.json, TD-TC-050851.step2.completion.json, TD-TC-050851.step3.reversal.json<br>TC-050852 → TD-TC-050852.step1.auth-only.json, TD-TC-050852.step2.completion.json, TD-TC-050852.step3.timeout-reversal.json<br>TC-050853 → TD-TC-050853.step1.auth-only.json, TD-TC-050853.step2.completion.json<br>TC-050854 → TD-TC-050854.step1.auth-only.json, TD-TC-050854.step2.completion.json<br>TC-050855 → TD-TC-050855.step1.auth-only.json, TD-TC-050855.step2.completion.json, TD-TC-050855.step3.totals.json<br>TC-050856 → TD-TC-050856.step1.auth-only.json, TD-TC-050856.step2.totals.json<br>TC-050885 → TD-TC-050885.json<br>TC-050888 → TD-TC-050888.step1.moto-auth-only.json, TD-TC-050888.step2.completion.json<br>TC-050889 → TD-TC-050889.step1.moto-auth-only.json, TD-TC-050889.step2.completion.json, TD-TC-050889.step3.totals.json<br>TC-050890 → TD-TC-050890.step1.moto-auth-only.json, TD-TC-050890.step2.totals.json<br>TC-050930 → TD-TC-050930.json<br>TC-050933 → TD-TC-050933.step1.return.json, TD-TC-050933.step2.void-return.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050936 → TD-TC-050936.step1.return.json, TD-TC-050936.step2.totals.json<br>TC-050963 → TD-TC-050963.json<br>TC-050964 → TD-TC-050964.step1.account-verification.json, TD-TC-050964.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050704** (BR95_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-050704.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561877023022503`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`507041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-050704.json line 27](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050704.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-050608 → TD-TC-050608.step1.purchase.json, TD-TC-050608.step2.totals.json<br>TC-050640 → TD-TC-050640.step1.purchase.json, TD-TC-050640.step2.totals.json<br>TC-050670 → TD-TC-050670.step1.purchase.json, TD-TC-050670.step2.totals.json<br>TC-050700 → TD-TC-050700.step1.purchase.json, TD-TC-050700.step2.totals.json<br>TC-050728 → TD-TC-050728.step1.purchase.json, TD-TC-050728.step2.totals.json<br>TC-050760 → TD-TC-050760.step1.purchase.json, TD-TC-050760.step2.totals.json<br>TC-050777 → TD-TC-050777.step1.moto-purchase.json, TD-TC-050777.step2.totals.json<br>TC-050792 → TD-TC-050792.step1.moto-purchase.json, TD-TC-050792.step2.totals.json<br>TC-050803 → TD-TC-050803.step1.auth-only.json, TD-TC-050803.step2.completion.json, TD-TC-050803.step3.totals.json<br>TC-050804 → TD-TC-050804.step1.auth-only.json, TD-TC-050804.step2.totals.json<br>TC-050816 → TD-TC-050816.step1.auth-only.json, TD-TC-050816.step2.completion.json, TD-TC-050816.step3.totals.json<br>TC-050817 → TD-TC-050817.step1.auth-only.json, TD-TC-050817.step2.totals.json<br>TC-050829 → TD-TC-050829.step1.auth-only.json, TD-TC-050829.step2.completion.json, TD-TC-050829.step3.totals.json<br>TC-050830 → TD-TC-050830.step1.auth-only.json, TD-TC-050830.step2.totals.json<br>TC-050842 → TD-TC-050842.step1.auth-only.json, TD-TC-050842.step2.completion.json, TD-TC-050842.step3.totals.json<br>TC-050843 → TD-TC-050843.step1.auth-only.json, TD-TC-050843.step2.totals.json<br>TC-050855 → TD-TC-050855.step1.auth-only.json, TD-TC-050855.step2.completion.json, TD-TC-050855.step3.totals.json<br>TC-050856 → TD-TC-050856.step1.auth-only.json, TD-TC-050856.step2.totals.json<br>TC-050867 → TD-TC-050867.step1.auth-only.json, TD-TC-050867.step2.completion.json, TD-TC-050867.step3.totals.json<br>TC-050868 → TD-TC-050868.step1.auth-only.json, TD-TC-050868.step2.totals.json<br>TC-050876 → TD-TC-050876.step1.moto-auth-only.json, TD-TC-050876.step2.completion.json, TD-TC-050876.step3.totals.json<br>TC-050877 → TD-TC-050877.step1.moto-auth-only.json, TD-TC-050877.step2.totals.json<br>TC-050889 → TD-TC-050889.step1.moto-auth-only.json, TD-TC-050889.step2.completion.json, TD-TC-050889.step3.totals.json<br>TC-050890 → TD-TC-050890.step1.moto-auth-only.json, TD-TC-050890.step2.totals.json<br>TC-050899 → TD-TC-050899.step1.return.json, TD-TC-050899.step2.void-return.json, TD-TC-050899.step3.totals.json<br>TC-050900 → TD-TC-050900.step1.return.json, TD-TC-050900.step2.totals.json<br>TC-050908 → TD-TC-050908.step1.return.json, TD-TC-050908.step2.void-return.json, TD-TC-050908.step3.totals.json<br>TC-050909 → TD-TC-050909.step1.return.json, TD-TC-050909.step2.totals.json<br>TC-050917 → TD-TC-050917.step1.return.json, TD-TC-050917.step2.void-return.json, TD-TC-050917.step3.totals.json<br>TC-050918 → TD-TC-050918.step1.return.json, TD-TC-050918.step2.totals.json<br>TC-050926 → TD-TC-050926.step1.return.json, TD-TC-050926.step2.void-return.json, TD-TC-050926.step3.totals.json<br>TC-050927 → TD-TC-050927.step1.return.json, TD-TC-050927.step2.totals.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050936 → TD-TC-050936.step1.return.json, TD-TC-050936.step2.totals.json<br>TC-050943 → TD-TC-050943.step1.return.json, TD-TC-050943.step2.void-return.json, TD-TC-050943.step3.totals.json<br>TC-050944 → TD-TC-050944.step1.return.json, TD-TC-050944.step2.totals.json<br>TC-050948 → TD-TC-050948.step1.account-verification.json, TD-TC-050948.step2.totals.json<br>TC-050952 → TD-TC-050952.step1.account-verification.json, TD-TC-050952.step2.totals.json<br>TC-050956 → TD-TC-050956.step1.account-verification.json, TD-TC-050956.step2.totals.json<br>TC-050960 → TD-TC-050960.step1.account-verification.json, TD-TC-050960.step2.totals.json<br>TC-050964 → TD-TC-050964.step1.account-verification.json, TD-TC-050964.step2.totals.json<br>TC-050967 → TD-TC-050967.step1.account-verification.json, TD-TC-050967.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050608** (BR95_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-050608.step1.purchase.json`, `TD-TC-050608.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050608.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569588231385952`**<br>• **Card Discretionary Block Data** = **`29091016906260883710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`506081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050608.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`QQFAUL8E`**<br>• **Software Version** = **`0Y38PN12`**<br>• **Firmware Version** = **`RDE3WKL4`**<br>• **Sequence Number** = **`506082`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-050608.step2.totals.json line 20](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050608.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-050612 → TD-TC-050612.json<br>TC-051012 → TD-TC-051012.json<br>TC-051018 → TD-TC-051018.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050612** (BR95_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-050612.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560878144105715`**<br>• **Card Discretionary Block Data** = **`2806`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`506121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-050612.json line 23](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_data/TD-TC-050612.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-050600 → TD-TC-050600.step1.purchase.json, TD-TC-050600.step2.reversal.json<br>TC-050601 → TD-TC-050601.step1.purchase.json, TD-TC-050601.step2.timeout-reversal.json<br>TC-050602 → TD-TC-050602.step1.purchase.json, TD-TC-050602.step2.timeout-reversal.json, TD-TC-050602.step3.timeout-reversal.json<br>TC-050604 → TD-TC-050604.step1.purchase.json, TD-TC-050604.step2.timeout-reversal.json<br>TC-050605 → TD-TC-050605.step1.purchase.json, TD-TC-050605.step2.timeout-reversal.json<br>TC-050606 → TD-TC-050606.step1.purchase.json, TD-TC-050606.step2.timeout-reversal.json, TD-TC-050606.step3.timeout-reversal.json, TD-TC-050606.step4.timeout-reversal.json<br>TC-050607 → TD-TC-050607.step1.purchase.json, TD-TC-050607.step2.reversal.json, TD-TC-050607.step3.totals.json<br>TC-050612 → TD-TC-050612.json<br>TC-050632 → TD-TC-050632.step1.purchase.json, TD-TC-050632.step2.reversal.json<br>TC-050633 → TD-TC-050633.step1.purchase.json, TD-TC-050633.step2.timeout-reversal.json<br>TC-050634 → TD-TC-050634.step1.purchase.json, TD-TC-050634.step2.timeout-reversal.json, TD-TC-050634.step3.timeout-reversal.json<br>TC-050636 → TD-TC-050636.step1.purchase.json, TD-TC-050636.step2.timeout-reversal.json<br>TC-050637 → TD-TC-050637.step1.purchase.json, TD-TC-050637.step2.timeout-reversal.json<br>TC-050638 → TD-TC-050638.step1.purchase.json, TD-TC-050638.step2.timeout-reversal.json, TD-TC-050638.step3.timeout-reversal.json, TD-TC-050638.step4.timeout-reversal.json<br>TC-050639 → TD-TC-050639.step1.purchase.json, TD-TC-050639.step2.reversal.json, TD-TC-050639.step3.totals.json<br>TC-050662 → TD-TC-050662.step1.purchase.json, TD-TC-050662.step2.reversal.json<br>TC-050663 → TD-TC-050663.step1.purchase.json, TD-TC-050663.step2.timeout-reversal.json<br>TC-050664 → TD-TC-050664.step1.purchase.json, TD-TC-050664.step2.timeout-reversal.json, TD-TC-050664.step3.timeout-reversal.json<br>TC-050666 → TD-TC-050666.step1.purchase.json, TD-TC-050666.step2.timeout-reversal.json<br>TC-050667 → TD-TC-050667.step1.purchase.json, TD-TC-050667.step2.timeout-reversal.json<br>TC-050668 → TD-TC-050668.step1.purchase.json, TD-TC-050668.step2.timeout-reversal.json, TD-TC-050668.step3.timeout-reversal.json, TD-TC-050668.step4.timeout-reversal.json<br>TC-050669 → TD-TC-050669.step1.purchase.json, TD-TC-050669.step2.reversal.json, TD-TC-050669.step3.totals.json<br>TC-050692 → TD-TC-050692.step1.purchase.json, TD-TC-050692.step2.reversal.json<br>TC-050693 → TD-TC-050693.step1.purchase.json, TD-TC-050693.step2.timeout-reversal.json<br>TC-050694 → TD-TC-050694.step1.purchase.json, TD-TC-050694.step2.timeout-reversal.json, TD-TC-050694.step3.timeout-reversal.json<br>TC-050696 → TD-TC-050696.step1.purchase.json, TD-TC-050696.step2.timeout-reversal.json<br>TC-050697 → TD-TC-050697.step1.purchase.json, TD-TC-050697.step2.timeout-reversal.json<br>TC-050698 → TD-TC-050698.step1.purchase.json, TD-TC-050698.step2.timeout-reversal.json, TD-TC-050698.step3.timeout-reversal.json, TD-TC-050698.step4.timeout-reversal.json<br>TC-050699 → TD-TC-050699.step1.purchase.json, TD-TC-050699.step2.reversal.json, TD-TC-050699.step3.totals.json<br>TC-050720 → TD-TC-050720.step1.purchase.json, TD-TC-050720.step2.reversal.json<br>TC-050721 → TD-TC-050721.step1.purchase.json, TD-TC-050721.step2.timeout-reversal.json<br>TC-050722 → TD-TC-050722.step1.purchase.json, TD-TC-050722.step2.timeout-reversal.json, TD-TC-050722.step3.timeout-reversal.json<br>TC-050724 → TD-TC-050724.step1.purchase.json, TD-TC-050724.step2.timeout-reversal.json<br>TC-050725 → TD-TC-050725.step1.purchase.json, TD-TC-050725.step2.timeout-reversal.json<br>TC-050726 → TD-TC-050726.step1.purchase.json, TD-TC-050726.step2.timeout-reversal.json, TD-TC-050726.step3.timeout-reversal.json, TD-TC-050726.step4.timeout-reversal.json<br>TC-050727 → TD-TC-050727.step1.purchase.json, TD-TC-050727.step2.reversal.json, TD-TC-050727.step3.totals.json<br>TC-050752 → TD-TC-050752.step1.purchase.json, TD-TC-050752.step2.reversal.json<br>TC-050753 → TD-TC-050753.step1.purchase.json, TD-TC-050753.step2.timeout-reversal.json<br>TC-050754 → TD-TC-050754.step1.purchase.json, TD-TC-050754.step2.timeout-reversal.json, TD-TC-050754.step3.timeout-reversal.json<br>TC-050756 → TD-TC-050756.step1.purchase.json, TD-TC-050756.step2.timeout-reversal.json<br>TC-050757 → TD-TC-050757.step1.purchase.json, TD-TC-050757.step2.timeout-reversal.json<br>TC-050758 → TD-TC-050758.step1.purchase.json, TD-TC-050758.step2.timeout-reversal.json, TD-TC-050758.step3.timeout-reversal.json, TD-TC-050758.step4.timeout-reversal.json<br>TC-050759 → TD-TC-050759.step1.purchase.json, TD-TC-050759.step2.reversal.json, TD-TC-050759.step3.totals.json<br>TC-050764 → TD-TC-050764.step1.moto-purchase.json, TD-TC-050764.step2.moto-reversal.json<br>TC-050771 → TD-TC-050771.step1.moto-purchase.json, TD-TC-050771.step2.moto-reversal.json<br>TC-050772 → TD-TC-050772.step1.moto-purchase.json, TD-TC-050772.step2.timeout-reversal.json<br>TC-050773 → TD-TC-050773.step1.moto-purchase.json, TD-TC-050773.step2.moto-reversal.json, TD-TC-050773.step3.moto-reversal.json<br>TC-050774 → TD-TC-050774.step1.moto-purchase.json, TD-TC-050774.step2.timeout-reversal.json, TD-TC-050774.step3.timeout-reversal.json<br>TC-050775 → TD-TC-050775.step1.moto-purchase.json, TD-TC-050775.step2.timeout-reversal.json<br>TC-050776 → TD-TC-050776.step1.moto-purchase.json, TD-TC-050776.step2.moto-reversal.json, TD-TC-050776.step3.totals.json<br>TC-050786 → TD-TC-050786.step1.moto-purchase.json, TD-TC-050786.step2.moto-reversal.json<br>TC-050787 → TD-TC-050787.step1.moto-purchase.json, TD-TC-050787.step2.timeout-reversal.json<br>TC-050788 → TD-TC-050788.step1.moto-purchase.json, TD-TC-050788.step2.moto-reversal.json, TD-TC-050788.step3.moto-reversal.json<br>TC-050789 → TD-TC-050789.step1.moto-purchase.json, TD-TC-050789.step2.timeout-reversal.json, TD-TC-050789.step3.timeout-reversal.json<br>TC-050790 → TD-TC-050790.step1.moto-purchase.json, TD-TC-050790.step2.timeout-reversal.json<br>TC-050791 → TD-TC-050791.step1.moto-purchase.json, TD-TC-050791.step2.moto-reversal.json, TD-TC-050791.step3.totals.json<br>TC-050799 → TD-TC-050799.step1.auth-only.json, TD-TC-050799.step2.completion.json, TD-TC-050799.step3.reversal.json<br>TC-050800 → TD-TC-050800.step1.auth-only.json, TD-TC-050800.step2.completion.json, TD-TC-050800.step3.timeout-reversal.json<br>TC-050812 → TD-TC-050812.step1.auth-only.json, TD-TC-050812.step2.completion.json, TD-TC-050812.step3.reversal.json<br>TC-050813 → TD-TC-050813.step1.auth-only.json, TD-TC-050813.step2.completion.json, TD-TC-050813.step3.timeout-reversal.json<br>TC-050825 → TD-TC-050825.step1.auth-only.json, TD-TC-050825.step2.completion.json, TD-TC-050825.step3.reversal.json<br>TC-050826 → TD-TC-050826.step1.auth-only.json, TD-TC-050826.step2.completion.json, TD-TC-050826.step3.timeout-reversal.json<br>TC-050838 → TD-TC-050838.step1.auth-only.json, TD-TC-050838.step2.completion.json, TD-TC-050838.step3.reversal.json<br>TC-050839 → TD-TC-050839.step1.auth-only.json, TD-TC-050839.step2.completion.json, TD-TC-050839.step3.timeout-reversal.json<br>TC-050851 → TD-TC-050851.step1.auth-only.json, TD-TC-050851.step2.completion.json, TD-TC-050851.step3.reversal.json<br>TC-050852 → TD-TC-050852.step1.auth-only.json, TD-TC-050852.step2.completion.json, TD-TC-050852.step3.timeout-reversal.json<br>TC-050863 → TD-TC-050863.step1.auth-only.json, TD-TC-050863.step2.completion.json, TD-TC-050863.step3.reversal.json<br>TC-050864 → TD-TC-050864.step1.auth-only.json, TD-TC-050864.step2.completion.json, TD-TC-050864.step3.timeout-reversal.json<br>TC-050893 → TD-TC-050893.step1.return.json, TD-TC-050893.step2.void-return.json<br>TC-050894 → TD-TC-050894.json<br>TC-050895 → TD-TC-050895.step1.return.json, TD-TC-050895.step2.void-return.json<br>TC-050896 → TD-TC-050896.step1.return.json, TD-TC-050896.step2.void-return.json<br>TC-050897 → TD-TC-050897.step1.return.json, TD-TC-050897.step2.void-return.json<br>TC-050898 → TD-TC-050898.step1.return.json, TD-TC-050898.step2.void-return.json, TD-TC-050898.step3.void-return.json<br>TC-050899 → TD-TC-050899.step1.return.json, TD-TC-050899.step2.void-return.json, TD-TC-050899.step3.totals.json<br>TC-050900 → TD-TC-050900.step1.return.json, TD-TC-050900.step2.totals.json<br>TC-050903 → TD-TC-050903.json<br>TC-050904 → TD-TC-050904.step1.return.json, TD-TC-050904.step2.void-return.json<br>TC-050905 → TD-TC-050905.step1.return.json, TD-TC-050905.step2.void-return.json<br>TC-050906 → TD-TC-050906.step1.return.json, TD-TC-050906.step2.void-return.json<br>TC-050907 → TD-TC-050907.step1.return.json, TD-TC-050907.step2.void-return.json, TD-TC-050907.step3.void-return.json<br>TC-050908 → TD-TC-050908.step1.return.json, TD-TC-050908.step2.void-return.json, TD-TC-050908.step3.totals.json<br>TC-050909 → TD-TC-050909.step1.return.json, TD-TC-050909.step2.totals.json<br>TC-050912 → TD-TC-050912.json<br>TC-050913 → TD-TC-050913.step1.return.json, TD-TC-050913.step2.void-return.json<br>TC-050914 → TD-TC-050914.step1.return.json, TD-TC-050914.step2.void-return.json<br>TC-050915 → TD-TC-050915.step1.return.json, TD-TC-050915.step2.void-return.json<br>TC-050916 → TD-TC-050916.step1.return.json, TD-TC-050916.step2.void-return.json, TD-TC-050916.step3.void-return.json<br>TC-050917 → TD-TC-050917.step1.return.json, TD-TC-050917.step2.void-return.json, TD-TC-050917.step3.totals.json<br>TC-050918 → TD-TC-050918.step1.return.json, TD-TC-050918.step2.totals.json<br>TC-050921 → TD-TC-050921.json<br>TC-050922 → TD-TC-050922.step1.return.json, TD-TC-050922.step2.void-return.json<br>TC-050923 → TD-TC-050923.step1.return.json, TD-TC-050923.step2.void-return.json<br>TC-050924 → TD-TC-050924.step1.return.json, TD-TC-050924.step2.void-return.json<br>TC-050925 → TD-TC-050925.step1.return.json, TD-TC-050925.step2.void-return.json, TD-TC-050925.step3.void-return.json<br>TC-050926 → TD-TC-050926.step1.return.json, TD-TC-050926.step2.void-return.json, TD-TC-050926.step3.totals.json<br>TC-050927 → TD-TC-050927.step1.return.json, TD-TC-050927.step2.totals.json<br>TC-050930 → TD-TC-050930.json<br>TC-050931 → TD-TC-050931.step1.return.json, TD-TC-050931.step2.void-return.json<br>TC-050932 → TD-TC-050932.step1.return.json, TD-TC-050932.step2.void-return.json<br>TC-050933 → TD-TC-050933.step1.return.json, TD-TC-050933.step2.void-return.json<br>TC-050934 → TD-TC-050934.step1.return.json, TD-TC-050934.step2.void-return.json, TD-TC-050934.step3.void-return.json<br>TC-050935 → TD-TC-050935.step1.return.json, TD-TC-050935.step2.void-return.json, TD-TC-050935.step3.totals.json<br>TC-050936 → TD-TC-050936.step1.return.json, TD-TC-050936.step2.totals.json<br>TC-050938 → TD-TC-050938.json<br>TC-050939 → TD-TC-050939.step1.return.json, TD-TC-050939.step2.void-return.json<br>TC-050940 → TD-TC-050940.step1.return.json, TD-TC-050940.step2.void-return.json<br>TC-050941 → TD-TC-050941.step1.return.json, TD-TC-050941.step2.void-return.json<br>TC-050942 → TD-TC-050942.step1.return.json, TD-TC-050942.step2.void-return.json, TD-TC-050942.step3.void-return.json<br>TC-050943 → TD-TC-050943.step1.return.json, TD-TC-050943.step2.void-return.json, TD-TC-050943.step3.totals.json<br>TC-050944 → TD-TC-050944.step1.return.json, TD-TC-050944.step2.totals.json<br>TC-050947 → TD-TC-050947.json<br>TC-050948 → TD-TC-050948.step1.account-verification.json, TD-TC-050948.step2.totals.json<br>TC-050951 → TD-TC-050951.json<br>TC-050952 → TD-TC-050952.step1.account-verification.json, TD-TC-050952.step2.totals.json<br>TC-050955 → TD-TC-050955.json<br>TC-050956 → TD-TC-050956.step1.account-verification.json, TD-TC-050956.step2.totals.json<br>TC-050959 → TD-TC-050959.json<br>TC-050960 → TD-TC-050960.step1.account-verification.json, TD-TC-050960.step2.totals.json<br>TC-050963 → TD-TC-050963.json<br>TC-050964 → TD-TC-050964.step1.account-verification.json, TD-TC-050964.step2.totals.json<br>TC-050966 → TD-TC-050966.json<br>TC-050967 → TD-TC-050967.step1.account-verification.json, TD-TC-050967.step2.totals.json<br>TC-050976 → TD-TC-050976.step1.purchase.json, TD-TC-050976.step2.reversal.json, TD-TC-050976.step3.reversal.json<br>TC-050979 → TD-TC-050979.step1.purchase.json, TD-TC-050979.step2.reversal.json, TD-TC-050979.step3.reversal.json<br>TC-050982 → TD-TC-050982.step1.purchase.json, TD-TC-050982.step2.reversal.json, TD-TC-050982.step3.reversal.json<br>TC-050985 → TD-TC-050985.step1.purchase.json, TD-TC-050985.step2.reversal.json, TD-TC-050985.step3.reversal.json<br>TC-050988 → TD-TC-050988.step1.purchase.json, TD-TC-050988.step2.reversal.json, TD-TC-050988.step3.reversal.json<br>TC-051000 → TD-TC-051000.json<br>TC-051001 → TD-TC-051001.json<br>TC-051002 → TD-TC-051002.json<br>TC-051003 → TD-TC-051003.json<br>TC-051004 → TD-TC-051004.json<br>TC-051012 → TD-TC-051012.json<br>TC-051018 → TD-TC-051018.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-050581.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050600** (BR95_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-050600.step1.purchase.json`, `TD-TC-050600.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050600.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567234577593576`**<br>• **Card Discretionary Block Data** = **`30031012292933778710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`506001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050600.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567234577593576`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`506001`**<br>• **Approval Number** = **`XWH6I9`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-050582 → TD-TC-050582.json<br>TC-050588 → TD-TC-050588.json<br>TC-050596 → TD-TC-050596.json<br>TC-050614 → TD-TC-050614.json<br>TC-050620 → TD-TC-050620.json<br>TC-050628 → TD-TC-050628.json<br>TC-050644 → TD-TC-050644.json<br>TC-050650 → TD-TC-050650.json<br>TC-050658 → TD-TC-050658.json<br>TC-050674 → TD-TC-050674.json<br>TC-050680 → TD-TC-050680.json<br>TC-050688 → TD-TC-050688.json<br>TC-050704 → TD-TC-050704.json<br>TC-050710 → TD-TC-050710.json<br>TC-050718 → TD-TC-050718.json<br>TC-050734 → TD-TC-050734.json<br>TC-050740 → TD-TC-050740.json<br>TC-050748 → TD-TC-050748.json<br>TC-051005 → TD-TC-051005.json<br>TC-051006 → TD-TC-051006.json<br>TC-051007 → TD-TC-051007.json<br>TC-051008 → TD-TC-051008.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050582** (BR95_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-050582.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560918994931164`**<br>• **Card Discretionary Block Data** = **`30051017674680241410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/unocal_corporation_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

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

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 034 per ADDINFO-RULE-046<br><br>**Recorded review:** `b3220d74`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 per ADDINFO-RULE-046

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

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 038 per ADDINFO-RULE-051<br><br>**Recorded review:** `7ec720ac`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 038 per ADDINFO-RULE-051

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

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 039 per ADDINFO-RULE-058<br><br>**Recorded review:** `5fb2ebda`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 039 per ADDINFO-RULE-058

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

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 044 per ADDINFO-RULE-060<br><br>**Recorded review:** `3092df2b`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 044 per ADDINFO-RULE-060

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

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 045 per ADDINFO-RULE-061<br><br>**Recorded review:** `921441e6`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 045 per ADDINFO-RULE-061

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

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 046 per ADDINFO-RULE-062<br><br>**Recorded review:** `09b244b7`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 046 per ADDINFO-RULE-062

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

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 047 per ADDINFO-RULE-063<br><br>**Recorded review:** `a8487158`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-050704, TC-050705, TC-050706: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 047 per ADDINFO-RULE-063

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-050873`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened TD-TC-050873 step1 (Mail/Phone Auth Only, type B) and step2 (type 6); the test case's own SME_QUESTION says the spec does not state this completion or its transaction code (precedent S-xx).<br><br>**Action:** completion code to confirm<br><br>**Recorded review:** `04ed8a1f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050873** (BR95_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050873.step1.moto-auth-only.json`, `TD-TC-050873.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (step 2)`<br><br>**Step 2: What the test data sends / setup.** `6050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-050873 step1 (Mail/Phone Auth Only, type B) and step2 (type 6); the test case's own SME_QUESTION says the spec does not state this completion or its transaction code (precedent S-xx). ⚠️<br><br>**Step 4: Action.** completion code to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-050581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-050581 record: response_code INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without stated host setup (precedent C-04).<br><br>**Action:** one stated response code<br><br>**Recorded review:** `5ff67f89`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050581** (BR95_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-050581.step1.purchase.json`, `TD-TC-050581.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-050581 record: response_code INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated response code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-050704`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-050704.json: COF purchase (Table 005 = 101) sends expiry 1127; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** format to confirm<br><br>**Recorded review:** `7b3bb205`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050704** (BR95_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-050704.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1127` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-050704.json: COF purchase (Table 005 = 101) sends expiry 1127; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** format to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-050803`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-050803 steps 1-3 (auth only, completion, totals with PR only); CODE-RULE-053 says the grand total excludes AO but does not decide whether the AO bucket is sent after a completion.<br><br>**Action:** AO bucket to confirm<br><br>**Recorded review:** `86c11465`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050803** (BR95_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-050803.step1.auth-only.json`, `TD-TC-050803.step2.completion.json`, `TD-TC-050803.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `PR only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-050803 steps 1-3 (auth only, completion, totals with PR only); CODE-RULE-053 says the grand total excludes AO but does not decide whether the AO bucket is sent after a completion. ⚠️<br><br>**Step 4: Action.** AO bucket to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-050900`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-050900 steps 1-2: Merchandise Return 1500 then totals (PR count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts.<br><br>**Action:** negative net - sign undefined<br><br>**Recorded review:** `90f261a7`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050900** (BR95_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-050900.step1.return.json`, `TD-TC-050900.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → PR bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-050900 steps 1-2: Merchandise Return 1500 then totals (PR count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** negative net - sign undefined

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-050595 → TD-TC-050595.step1.purchase.json, TD-TC-050595.step2.timeout-reversal.json<br>TC-050625 → TD-TC-050625.step1.purchase.json, TD-TC-050625.step2.reversal.json<br>TC-050627 → TD-TC-050627.step1.purchase.json, TD-TC-050627.step2.timeout-reversal.json<br>TC-050655 → TD-TC-050655.step1.purchase.json, TD-TC-050655.step2.reversal.json<br>TC-050657 → TD-TC-050657.step1.purchase.json, TD-TC-050657.step2.timeout-reversal.json<br>TC-050685 → TD-TC-050685.step1.purchase.json, TD-TC-050685.step2.reversal.json<br>TC-050687 → TD-TC-050687.step1.purchase.json, TD-TC-050687.step2.timeout-reversal.json<br>TC-050715 → TD-TC-050715.step1.purchase.json, TD-TC-050715.step2.reversal.json<br>TC-050717 → TD-TC-050717.step1.purchase.json, TD-TC-050717.step2.timeout-reversal.json<br>TC-050745 → TD-TC-050745.step1.purchase.json, TD-TC-050745.step2.reversal.json<br>TC-050747 → TD-TC-050747.step1.purchase.json, TD-TC-050747.step2.timeout-reversal.json<br>TC-050767 → TD-TC-050767.step1.moto-purchase.json, TD-TC-050767.step2.moto-reversal.json<br>TC-050769 → TD-TC-050769.step1.moto-purchase.json, TD-TC-050769.step2.timeout-reversal.json<br>TC-050782 → TD-TC-050782.step1.moto-purchase.json, TD-TC-050782.step2.moto-reversal.json<br>TC-050784 → TD-TC-050784.step1.moto-purchase.json, TD-TC-050784.step2.timeout-reversal.json<br>TC-050797 → TD-TC-050797.step1.auth-only.json, TD-TC-050797.step2.completion.json<br>TC-050810 → TD-TC-050810.step1.auth-only.json, TD-TC-050810.step2.completion.json<br>TC-050823 → TD-TC-050823.step1.auth-only.json, TD-TC-050823.step2.completion.json<br>TC-050836 → TD-TC-050836.step1.auth-only.json, TD-TC-050836.step2.completion.json<br>TC-050849 → TD-TC-050849.step1.auth-only.json, TD-TC-050849.step2.completion.json<br>TC-050861 → TD-TC-050861.step1.auth-only.json, TD-TC-050861.step2.completion.json<br>TC-050874 → TD-TC-050874.step1.moto-auth-only.json, TD-TC-050874.step2.completion.json<br>TC-050887 → TD-TC-050887.step1.moto-auth-only.json, TD-TC-050887.step2.completion.json<br>TC-050896 → TD-TC-050896.step1.return.json, TD-TC-050896.step2.void-return.json<br>TC-050905 → TD-TC-050905.step1.return.json, TD-TC-050905.step2.void-return.json<br>TC-050914 → TD-TC-050914.step1.return.json, TD-TC-050914.step2.void-return.json<br>TC-050923 → TD-TC-050923.step1.return.json, TD-TC-050923.step2.void-return.json<br>TC-050932 → TD-TC-050932.step1.return.json, TD-TC-050932.step2.void-return.json<br>TC-050940 → TD-TC-050940.step1.return.json, TD-TC-050940.step2.void-return.json<br>TC-051006 → TD-TC-051006.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050595** (BR95_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-050595.step1.purchase.json`, `TD-TC-050595.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-050595.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-050593`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-050593 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br><br>**Conclusion:** generated environment value (not a defect)<br><br>**Recorded review:** `3f556a6d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/unocal_corporation_proprietary/Unocal_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050593** (BR95_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-050593.step1.purchase.json`, `TD-TC-050593.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-050593 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** generated environment value (not a defect)

</td>
</tr>
</tbody>
</table>
