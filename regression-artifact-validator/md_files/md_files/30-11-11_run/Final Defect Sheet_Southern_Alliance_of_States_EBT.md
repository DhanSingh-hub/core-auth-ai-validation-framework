# Run Set 30-11-2026: Defect Sheet (Southern Alliance of States EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-42c0a208d9`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `southern_alliance_of_states_ebt:main:20261201-155356-c71264` (status `finalized`)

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

**Main:** [Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md>) · easy-read: [Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md>)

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

26-28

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

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

26-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `southern_alliance_of_states_ebt@20261201-155356-c71264`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-041786 → TD-TC-041786.step1.purchase.json, TD-TC-041786.step2.reversal.json<br>TC-041787 → TD-TC-041787.step1.purchase.json, TD-TC-041787.step2.reversal.json<br>TC-041788 → TD-TC-041788.step1.purchase.json, TD-TC-041788.step2.timeout-reversal.json<br>TC-041789 → TD-TC-041789.step1.purchase.json, TD-TC-041789.step2.timeout-reversal.json<br>TC-041794 → TD-TC-041794.step1.purchase.json, TD-TC-041794.step2.reversal.json<br>TC-041795 → TD-TC-041795.step1.purchase.json, TD-TC-041795.step2.timeout-reversal.json<br>TC-041796 → TD-TC-041796.step1.purchase.json, TD-TC-041796.step2.timeout-reversal.json, TD-TC-041796.step3.timeout-reversal.json<br>TC-041797 → TD-TC-041797.step1.purchase.json, TD-TC-041797.step2.timeout-reversal.json<br>TC-041798 → TD-TC-041798.step1.purchase.json, TD-TC-041798.step2.timeout-reversal.json<br>TC-041799 → TD-TC-041799.step1.purchase.json, TD-TC-041799.step2.timeout-reversal.json<br>TC-041800 → TD-TC-041800.step1.purchase.json, TD-TC-041800.step2.timeout-reversal.json, TD-TC-041800.step3.timeout-reversal.json, TD-TC-041800.step4.timeout-reversal.json<br>TC-041801 → TD-TC-041801.step1.purchase.json, TD-TC-041801.step2.reversal.json, TD-TC-041801.step3.totals.json<br>TC-041819 → TD-TC-041819.step1.purchase.json, TD-TC-041819.step2.reversal.json<br>TC-041820 → TD-TC-041820.step1.purchase.json, TD-TC-041820.step2.reversal.json<br>TC-041821 → TD-TC-041821.step1.purchase.json, TD-TC-041821.step2.timeout-reversal.json<br>TC-041822 → TD-TC-041822.step1.purchase.json, TD-TC-041822.step2.timeout-reversal.json<br>TC-041827 → TD-TC-041827.step1.purchase.json, TD-TC-041827.step2.reversal.json<br>TC-041828 → TD-TC-041828.step1.purchase.json, TD-TC-041828.step2.timeout-reversal.json<br>TC-041829 → TD-TC-041829.step1.purchase.json, TD-TC-041829.step2.timeout-reversal.json, TD-TC-041829.step3.timeout-reversal.json<br>TC-041830 → TD-TC-041830.step1.purchase.json, TD-TC-041830.step2.timeout-reversal.json<br>TC-041831 → TD-TC-041831.step1.purchase.json, TD-TC-041831.step2.timeout-reversal.json<br>TC-041832 → TD-TC-041832.step1.purchase.json, TD-TC-041832.step2.timeout-reversal.json<br>TC-041833 → TD-TC-041833.step1.purchase.json, TD-TC-041833.step2.timeout-reversal.json, TD-TC-041833.step3.timeout-reversal.json, TD-TC-041833.step4.timeout-reversal.json<br>TC-041834 → TD-TC-041834.step1.purchase.json, TD-TC-041834.step2.reversal.json, TD-TC-041834.step3.totals.json<br>TC-041852 → TD-TC-041852.step1.purchase.json, TD-TC-041852.step2.reversal.json<br>TC-041853 → TD-TC-041853.step1.purchase.json, TD-TC-041853.step2.reversal.json<br>TC-041854 → TD-TC-041854.step1.purchase.json, TD-TC-041854.step2.timeout-reversal.json<br>TC-041855 → TD-TC-041855.step1.purchase.json, TD-TC-041855.step2.timeout-reversal.json<br>TC-041859 → TD-TC-041859.step1.purchase.json, TD-TC-041859.step2.reversal.json<br>TC-041860 → TD-TC-041860.step1.purchase.json, TD-TC-041860.step2.timeout-reversal.json<br>TC-041861 → TD-TC-041861.step1.purchase.json, TD-TC-041861.step2.timeout-reversal.json, TD-TC-041861.step3.timeout-reversal.json<br>TC-041862 → TD-TC-041862.step1.purchase.json, TD-TC-041862.step2.timeout-reversal.json<br>TC-041863 → TD-TC-041863.step1.purchase.json, TD-TC-041863.step2.timeout-reversal.json<br>TC-041864 → TD-TC-041864.step1.purchase.json, TD-TC-041864.step2.timeout-reversal.json<br>TC-041865 → TD-TC-041865.step1.purchase.json, TD-TC-041865.step2.timeout-reversal.json, TD-TC-041865.step3.timeout-reversal.json, TD-TC-041865.step4.timeout-reversal.json<br>TC-041866 → TD-TC-041866.step1.purchase.json, TD-TC-041866.step2.reversal.json, TD-TC-041866.step3.totals.json<br>TC-041943 → TD-TC-041943.step1.return.json, TD-TC-041943.step2.void-return.json<br>TC-041944 → TD-TC-041944.step1.return.json, TD-TC-041944.step2.void-return.json<br>TC-041945 → TD-TC-041945.step1.return.json, TD-TC-041945.step2.void-return.json<br>TC-041946 → TD-TC-041946.step1.return.json, TD-TC-041946.step2.void-return.json, TD-TC-041946.step3.void-return.json<br>TC-041947 → TD-TC-041947.step1.return.json, TD-TC-041947.step2.void-return.json, TD-TC-041947.step3.totals.json<br>TC-041951 → TD-TC-041951.step1.return.json, TD-TC-041951.step2.void-return.json<br>TC-041952 → TD-TC-041952.step1.return.json, TD-TC-041952.step2.void-return.json<br>TC-041953 → TD-TC-041953.step1.return.json, TD-TC-041953.step2.void-return.json<br>TC-041954 → TD-TC-041954.step1.return.json, TD-TC-041954.step2.void-return.json, TD-TC-041954.step3.void-return.json<br>TC-041955 → TD-TC-041955.step1.return.json, TD-TC-041955.step2.void-return.json, TD-TC-041955.step3.totals.json<br>TC-041959 → TD-TC-041959.step1.return.json, TD-TC-041959.step2.void-return.json<br>TC-041960 → TD-TC-041960.step1.return.json, TD-TC-041960.step2.void-return.json<br>TC-041961 → TD-TC-041961.step1.return.json, TD-TC-041961.step2.void-return.json<br>TC-041962 → TD-TC-041962.step1.return.json, TD-TC-041962.step2.void-return.json, TD-TC-041962.step3.void-return.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-042018 → TD-TC-042018.step1.purchase.json, TD-TC-042018.step2.reversal.json, TD-TC-042018.step3.reversal.json<br>TC-042020 → TD-TC-042020.step1.purchase.json, TD-TC-042020.step2.reversal.json, TD-TC-042020.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-041786.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0931' (September 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3109'; the file repeats '0931', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a format-valid YYMM stand-in, e.g. 3109<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041786** (BR73_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041786.step1.purchase.json`, `TD-TC-041786.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041786.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562399733247808`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Encrypted PIN Block Data** = **`E190FFBE814BB8B7D5632C2E98A9DCE3E57A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`417861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-041786.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562399733247808`**<br>• **Card Discretionary Block Data** = **`0931`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`78CDTY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-041786.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0931' (September 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3109'; the file repeats '0931', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0931` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3109` - the expiry as YYMM (the original's MMYY `0931` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** a format-valid YYMM stand-in, e.g. 3109<br><br>**Check by hand:** step 2, [TD-TC-041786.step2.reversal.json line 15](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041786.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-041642 → TD-TC-041642.step1.purchase.json, TD-TC-041642.step2.reversal.json<br>TC-041643 → TD-TC-041643.step1.purchase.json, TD-TC-041643.step2.timeout-reversal.json<br>TC-041644 → TD-TC-041644.step1.purchase.json, TD-TC-041644.step2.timeout-reversal.json<br>TC-041651 → TD-TC-041651.step1.purchase.json, TD-TC-041651.step2.timeout-reversal.json, TD-TC-041651.step3.timeout-reversal.json<br>TC-041652 → TD-TC-041652.step1.purchase.json, TD-TC-041652.step2.timeout-reversal.json<br>TC-041678 → TD-TC-041678.step1.purchase.json, TD-TC-041678.step2.reversal.json<br>TC-041679 → TD-TC-041679.step1.purchase.json, TD-TC-041679.step2.reversal.json<br>TC-041680 → TD-TC-041680.step1.purchase.json, TD-TC-041680.step2.timeout-reversal.json<br>TC-041681 → TD-TC-041681.step1.purchase.json, TD-TC-041681.step2.timeout-reversal.json<br>TC-041689 → TD-TC-041689.step1.purchase.json, TD-TC-041689.step2.timeout-reversal.json, TD-TC-041689.step3.timeout-reversal.json<br>TC-041690 → TD-TC-041690.step1.purchase.json, TD-TC-041690.step2.timeout-reversal.json<br>TC-041714 → TD-TC-041714.step1.purchase.json, TD-TC-041714.step2.reversal.json<br>TC-041715 → TD-TC-041715.step1.purchase.json, TD-TC-041715.step2.reversal.json<br>TC-041716 → TD-TC-041716.step1.purchase.json, TD-TC-041716.step2.timeout-reversal.json<br>TC-041717 → TD-TC-041717.step1.purchase.json, TD-TC-041717.step2.timeout-reversal.json<br>TC-041724 → TD-TC-041724.step1.purchase.json, TD-TC-041724.step2.timeout-reversal.json, TD-TC-041724.step3.timeout-reversal.json<br>TC-041725 → TD-TC-041725.step1.purchase.json, TD-TC-041725.step2.timeout-reversal.json<br>TC-041739 → TD-TC-041739.json<br>TC-041753 → TD-TC-041753.step1.purchase.json, TD-TC-041753.step2.reversal.json<br>TC-041754 → TD-TC-041754.step1.purchase.json, TD-TC-041754.step2.reversal.json<br>TC-041755 → TD-TC-041755.step1.purchase.json, TD-TC-041755.step2.timeout-reversal.json<br>TC-041756 → TD-TC-041756.step1.purchase.json, TD-TC-041756.step2.timeout-reversal.json<br>TC-041763 → TD-TC-041763.step1.purchase.json, TD-TC-041763.step2.timeout-reversal.json, TD-TC-041763.step3.timeout-reversal.json<br>TC-041764 → TD-TC-041764.step1.purchase.json, TD-TC-041764.step2.timeout-reversal.json<br>TC-041786 → TD-TC-041786.step1.purchase.json, TD-TC-041786.step2.reversal.json<br>TC-041787 → TD-TC-041787.step1.purchase.json, TD-TC-041787.step2.reversal.json<br>TC-041788 → TD-TC-041788.step1.purchase.json, TD-TC-041788.step2.timeout-reversal.json<br>TC-041789 → TD-TC-041789.step1.purchase.json, TD-TC-041789.step2.timeout-reversal.json<br>TC-041796 → TD-TC-041796.step1.purchase.json, TD-TC-041796.step2.timeout-reversal.json, TD-TC-041796.step3.timeout-reversal.json<br>TC-041797 → TD-TC-041797.step1.purchase.json, TD-TC-041797.step2.timeout-reversal.json<br>TC-041819 → TD-TC-041819.step1.purchase.json, TD-TC-041819.step2.reversal.json<br>TC-041820 → TD-TC-041820.step1.purchase.json, TD-TC-041820.step2.reversal.json<br>TC-041821 → TD-TC-041821.step1.purchase.json, TD-TC-041821.step2.timeout-reversal.json<br>TC-041822 → TD-TC-041822.step1.purchase.json, TD-TC-041822.step2.timeout-reversal.json<br>TC-041829 → TD-TC-041829.step1.purchase.json, TD-TC-041829.step2.timeout-reversal.json, TD-TC-041829.step3.timeout-reversal.json<br>TC-041830 → TD-TC-041830.step1.purchase.json, TD-TC-041830.step2.timeout-reversal.json<br>TC-041852 → TD-TC-041852.step1.purchase.json, TD-TC-041852.step2.reversal.json<br>TC-041853 → TD-TC-041853.step1.purchase.json, TD-TC-041853.step2.reversal.json<br>TC-041854 → TD-TC-041854.step1.purchase.json, TD-TC-041854.step2.timeout-reversal.json<br>TC-041855 → TD-TC-041855.step1.purchase.json, TD-TC-041855.step2.timeout-reversal.json<br>TC-041861 → TD-TC-041861.step1.purchase.json, TD-TC-041861.step2.timeout-reversal.json, TD-TC-041861.step3.timeout-reversal.json<br>TC-041862 → TD-TC-041862.step1.purchase.json, TD-TC-041862.step2.timeout-reversal.json<br>TC-041885 → TD-TC-041885.step1.purchase.json, TD-TC-041885.step2.reversal.json<br>TC-041886 → TD-TC-041886.step1.purchase.json, TD-TC-041886.step2.reversal.json<br>TC-041887 → TD-TC-041887.step1.purchase.json, TD-TC-041887.step2.timeout-reversal.json<br>TC-041888 → TD-TC-041888.step1.purchase.json, TD-TC-041888.step2.timeout-reversal.json<br>TC-041895 → TD-TC-041895.step1.purchase.json, TD-TC-041895.step2.timeout-reversal.json, TD-TC-041895.step3.timeout-reversal.json<br>TC-041896 → TD-TC-041896.step1.purchase.json, TD-TC-041896.step2.timeout-reversal.json<br>TC-041908 → TD-TC-041908.step1.return.json, TD-TC-041908.step2.void-return.json<br>TC-041909 → TD-TC-041909.step1.return.json, TD-TC-041909.step2.void-return.json<br>TC-041911 → TD-TC-041911.step1.return.json, TD-TC-041911.step2.void-return.json, TD-TC-041911.step3.void-return.json<br>TC-041917 → TD-TC-041917.step1.return.json, TD-TC-041917.step2.void-return.json<br>TC-041918 → TD-TC-041918.step1.return.json, TD-TC-041918.step2.void-return.json<br>TC-041920 → TD-TC-041920.step1.return.json, TD-TC-041920.step2.void-return.json, TD-TC-041920.step3.void-return.json<br>TC-041927 → TD-TC-041927.step1.return.json, TD-TC-041927.step2.void-return.json<br>TC-041928 → TD-TC-041928.step1.return.json, TD-TC-041928.step2.void-return.json<br>TC-041930 → TD-TC-041930.step1.return.json, TD-TC-041930.step2.void-return.json, TD-TC-041930.step3.void-return.json<br>TC-041935 → TD-TC-041935.step1.return.json, TD-TC-041935.step2.void-return.json<br>TC-041936 → TD-TC-041936.step1.return.json, TD-TC-041936.step2.void-return.json<br>TC-041938 → TD-TC-041938.step1.return.json, TD-TC-041938.step2.void-return.json, TD-TC-041938.step3.void-return.json<br>TC-041943 → TD-TC-041943.step1.return.json, TD-TC-041943.step2.void-return.json<br>TC-041944 → TD-TC-041944.step1.return.json, TD-TC-041944.step2.void-return.json<br>TC-041946 → TD-TC-041946.step1.return.json, TD-TC-041946.step2.void-return.json, TD-TC-041946.step3.void-return.json<br>TC-041951 → TD-TC-041951.step1.return.json, TD-TC-041951.step2.void-return.json<br>TC-041952 → TD-TC-041952.step1.return.json, TD-TC-041952.step2.void-return.json<br>TC-041954 → TD-TC-041954.step1.return.json, TD-TC-041954.step2.void-return.json, TD-TC-041954.step3.void-return.json<br>TC-041959 → TD-TC-041959.step1.return.json, TD-TC-041959.step2.void-return.json<br>TC-041960 → TD-TC-041960.step1.return.json, TD-TC-041960.step2.void-return.json<br>TC-041962 → TD-TC-041962.step1.return.json, TD-TC-041962.step2.void-return.json, TD-TC-041962.step3.void-return.json<br>TC-041967 → TD-TC-041967.step1.return.json, TD-TC-041967.step2.void-return.json<br>TC-041968 → TD-TC-041968.step1.return.json, TD-TC-041968.step2.void-return.json<br>TC-041970 → TD-TC-041970.step1.return.json, TD-TC-041970.step2.void-return.json, TD-TC-041970.step3.void-return.json<br>TC-042008 → TD-TC-042008.step1.purchase.json, TD-TC-042008.step2.reversal.json, TD-TC-042008.step3.reversal.json<br>TC-042011 → TD-TC-042011.step1.purchase.json, TD-TC-042011.step2.reversal.json, TD-TC-042011.step3.reversal.json<br>TC-042014 → TD-TC-042014.step1.purchase.json, TD-TC-042014.step2.reversal.json, TD-TC-042014.step3.reversal.json<br>TC-042016 → TD-TC-042016.step1.purchase.json, TD-TC-042016.step2.reversal.json, TD-TC-042016.step3.reversal.json<br>TC-042018 → TD-TC-042018.step1.purchase.json, TD-TC-042018.step2.reversal.json, TD-TC-042018.step3.reversal.json<br>TC-042020 → TD-TC-042020.step1.purchase.json, TD-TC-042020.step2.reversal.json, TD-TC-042020.step3.reversal.json<br>TC-042022 → TD-TC-042022.step1.purchase.json, TD-TC-042022.step2.reversal.json, TD-TC-042022.step3.reversal.json<br>TC-042037 → TD-TC-042037.json<br>TC-042038 → TD-TC-042038.json<br>TC-042039 → TD-TC-042039.json<br>TC-042040 → TD-TC-042040.json<br>TC-042041 → TD-TC-042041.json<br>TC-042042 → TD-TC-042042.json<br>TC-042043 → TD-TC-042043.json<br>TC-042048 → TD-TC-042048.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-041641.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041642** (BR73_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041642.step1.purchase.json`, `TD-TC-041642.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041642.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5562846330848552`**<br>• **Card Discretionary Block Data** = **`32012013859294600510`**<br>• **Encrypted PIN Block Data** = **`9BEEED90C05FE8805BF78C48418BEEC65481`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416421`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041642.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562846330848552`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416421`**<br>• **Approval Number** = **`W21N03`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-041642.step1.purchase.json line 10](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041642.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-041852 → TD-TC-041852.step1.purchase.json, TD-TC-041852.step2.reversal.json<br>TC-041853 → TD-TC-041853.step1.purchase.json, TD-TC-041853.step2.reversal.json<br>TC-041854 → TD-TC-041854.step1.purchase.json, TD-TC-041854.step2.timeout-reversal.json<br>TC-041855 → TD-TC-041855.step1.purchase.json, TD-TC-041855.step2.timeout-reversal.json<br>TC-041861 → TD-TC-041861.step1.purchase.json, TD-TC-041861.step2.timeout-reversal.json, TD-TC-041861.step3.timeout-reversal.json<br>TC-041862 → TD-TC-041862.step1.purchase.json, TD-TC-041862.step2.timeout-reversal.json<br>TC-041959 → TD-TC-041959.step1.return.json, TD-TC-041959.step2.void-return.json<br>TC-041960 → TD-TC-041960.step1.return.json, TD-TC-041960.step2.void-return.json<br>TC-041962 → TD-TC-041962.step1.return.json, TD-TC-041962.step2.void-return.json, TD-TC-041962.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041852** (BR73_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041852.step1.purchase.json`, `TD-TC-041852.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041852.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560838572740441`**<br>• **Card Discretionary Block Data** = **`0831`**<br>• **Encrypted PIN Block Data** = **`B6C747D6ABC2B5E2FDF1E2804AA8D91BFBBF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`418521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-041852.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560838572740441`**<br>• **Card Discretionary Block Data** = **`0831`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`D8A8FW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041852.step1.purchase.json line 27](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041852.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-041921 → TD-TC-041921.step1.return.json, TD-TC-041921.step2.void-return.json, TD-TC-041921.step3.totals.json<br>TC-041931 → TD-TC-041931.step1.return.json, TD-TC-041931.step2.void-return.json, TD-TC-041931.step3.totals.json<br>TC-041939 → TD-TC-041939.step1.return.json, TD-TC-041939.step2.void-return.json, TD-TC-041939.step3.totals.json<br>TC-041947 → TD-TC-041947.step1.return.json, TD-TC-041947.step2.void-return.json, TD-TC-041947.step3.totals.json<br>TC-041955 → TD-TC-041955.step1.return.json, TD-TC-041955.step2.void-return.json, TD-TC-041955.step3.totals.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-041971 → TD-TC-041971.step1.return.json, TD-TC-041971.step2.void-return.json, TD-TC-041971.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-041912.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041921** (BR73_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-041921.step1.return.json`, `TD-TC-041921.step2.void-return.json`, `TD-TC-041921.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041921.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5567919153030700`**<br>• **Card Discretionary Block Data** = **`32012014516315749310`**<br>• **Encrypted PIN Block Data** = **`A794145B7D6E3B76376010394CB2F97FB6BA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`419211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041921.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5567919153030700`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`419211`**<br>• **Approval Number** = **`HCQKNT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-041921.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`2C580I0W`**<br>• **Software Version** = **`QH2BX78A`**<br>• **Firmware Version** = **`CK08KBAC`**<br>• **Sequence Number** = **`419212`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-041921.step3.totals.json line 5](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041921.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-041630 → TD-TC-041630.json<br>TC-041631 → TD-TC-041631.json<br>TC-041632 → TD-TC-041632.json<br>TC-041633 → TD-TC-041633.json<br>TC-041634 → TD-TC-041634.json<br>TC-041635 → TD-TC-041635.json<br>TC-041636 → TD-TC-041636.json<br>TC-041637 → TD-TC-041637.json<br>TC-041638 → TD-TC-041638.json<br>TC-041639 → TD-TC-041639.json<br>TC-041640 → TD-TC-041640.json<br>TC-041645 → TD-TC-041645.json<br>TC-041646 → TD-TC-041646.json<br>TC-041647 → TD-TC-041647.json<br>TC-041648 → TD-TC-041648.json<br>TC-041649 → TD-TC-041649.step1.purchase.json, TD-TC-041649.step2.reversal.json<br>TC-041650 → TD-TC-041650.step1.purchase.json, TD-TC-041650.step2.timeout-reversal.json<br>TC-041653 → TD-TC-041653.step1.purchase.json, TD-TC-041653.step2.timeout-reversal.json<br>TC-041654 → TD-TC-041654.step1.purchase.json, TD-TC-041654.step2.timeout-reversal.json<br>TC-041655 → TD-TC-041655.step1.purchase.json, TD-TC-041655.step2.timeout-reversal.json, TD-TC-041655.step3.timeout-reversal.json, TD-TC-041655.step4.timeout-reversal.json<br>TC-041656 → TD-TC-041656.step1.purchase.json, TD-TC-041656.step2.reversal.json, TD-TC-041656.step3.totals.json<br>TC-041657 → TD-TC-041657.step1.purchase.json, TD-TC-041657.step2.totals.json<br>TC-041658 → TD-TC-041658.json<br>TC-041659 → TD-TC-041659.json<br>TC-041660 → TD-TC-041660.json<br>TC-041661 → TD-TC-041661.json<br>TC-041662 → TD-TC-041662.json<br>TC-041663 → TD-TC-041663.json<br>TC-041665 → TD-TC-041665.json<br>TC-041666 → TD-TC-041666.json<br>TC-041667 → TD-TC-041667.json<br>TC-041668 → TD-TC-041668.json<br>TC-041669 → TD-TC-041669.json<br>TC-041670 → TD-TC-041670.json<br>TC-041671 → TD-TC-041671.json<br>TC-041672 → TD-TC-041672.json<br>TC-041673 → TD-TC-041673.json<br>TC-041674 → TD-TC-041674.json<br>TC-041675 → TD-TC-041675.json<br>TC-041676 → TD-TC-041676.json<br>TC-041677 → TD-TC-041677.json<br>TC-041682 → TD-TC-041682.json<br>TC-041683 → TD-TC-041683.json<br>TC-041684 → TD-TC-041684.json<br>TC-041685 → TD-TC-041685.json<br>TC-041686 → TD-TC-041686.json<br>TC-041687 → TD-TC-041687.step1.purchase.json, TD-TC-041687.step2.reversal.json<br>TC-041688 → TD-TC-041688.step1.purchase.json, TD-TC-041688.step2.timeout-reversal.json<br>TC-041691 → TD-TC-041691.step1.purchase.json, TD-TC-041691.step2.timeout-reversal.json<br>TC-041692 → TD-TC-041692.step1.purchase.json, TD-TC-041692.step2.timeout-reversal.json<br>TC-041693 → TD-TC-041693.step1.purchase.json, TD-TC-041693.step2.timeout-reversal.json, TD-TC-041693.step3.timeout-reversal.json, TD-TC-041693.step4.timeout-reversal.json<br>TC-041694 → TD-TC-041694.step1.purchase.json, TD-TC-041694.step2.reversal.json, TD-TC-041694.step3.totals.json<br>TC-041695 → TD-TC-041695.step1.purchase.json, TD-TC-041695.step2.totals.json<br>TC-041696 → TD-TC-041696.json<br>TC-041697 → TD-TC-041697.json<br>TC-041698 → TD-TC-041698.json<br>TC-041699 → TD-TC-041699.json<br>TC-041701 → TD-TC-041701.json<br>TC-041702 → TD-TC-041702.step1.purchase.json, TD-TC-041702.step2.reversal.json<br>TC-041703 → TD-TC-041703.json<br>TC-041705 → TD-TC-041705.json<br>TC-041706 → TD-TC-041706.json<br>TC-041707 → TD-TC-041707.json<br>TC-041708 → TD-TC-041708.json<br>TC-041710 → TD-TC-041710.json<br>TC-041711 → TD-TC-041711.json<br>TC-041712 → TD-TC-041712.json<br>TC-041713 → TD-TC-041713.json<br>TC-041718 → TD-TC-041718.json<br>TC-041720 → TD-TC-041720.json<br>TC-041721 → TD-TC-041721.json<br>TC-041722 → TD-TC-041722.step1.purchase.json, TD-TC-041722.step2.reversal.json<br>TC-041723 → TD-TC-041723.step1.purchase.json, TD-TC-041723.step2.timeout-reversal.json<br>TC-041726 → TD-TC-041726.step1.purchase.json, TD-TC-041726.step2.timeout-reversal.json<br>TC-041727 → TD-TC-041727.step1.purchase.json, TD-TC-041727.step2.timeout-reversal.json<br>TC-041728 → TD-TC-041728.step1.purchase.json, TD-TC-041728.step2.timeout-reversal.json, TD-TC-041728.step3.timeout-reversal.json, TD-TC-041728.step4.timeout-reversal.json<br>TC-041729 → TD-TC-041729.step1.purchase.json, TD-TC-041729.step2.reversal.json, TD-TC-041729.step3.totals.json<br>TC-041730 → TD-TC-041730.step1.purchase.json, TD-TC-041730.step2.totals.json<br>TC-041732 → TD-TC-041732.json<br>TC-041733 → TD-TC-041733.json<br>TC-041736 → TD-TC-041736.json<br>TC-041737 → TD-TC-041737.json<br>TC-041738 → TD-TC-041738.json<br>TC-041740 → TD-TC-041740.json<br>TC-041741 → TD-TC-041741.json<br>TC-041742 → TD-TC-041742.json<br>TC-041744 → TD-TC-041744.json<br>TC-041745 → TD-TC-041745.json<br>TC-041746 → TD-TC-041746.json<br>TC-041747 → TD-TC-041747.json<br>TC-041749 → TD-TC-041749.json<br>TC-041750 → TD-TC-041750.json<br>TC-041751 → TD-TC-041751.json<br>TC-041752 → TD-TC-041752.json<br>TC-041757 → TD-TC-041757.json<br>TC-041759 → TD-TC-041759.json<br>TC-041760 → TD-TC-041760.json<br>TC-041761 → TD-TC-041761.step1.purchase.json, TD-TC-041761.step2.reversal.json<br>TC-041762 → TD-TC-041762.step1.purchase.json, TD-TC-041762.step2.timeout-reversal.json<br>TC-041765 → TD-TC-041765.step1.purchase.json, TD-TC-041765.step2.timeout-reversal.json<br>TC-041766 → TD-TC-041766.step1.purchase.json, TD-TC-041766.step2.timeout-reversal.json<br>TC-041767 → TD-TC-041767.step1.purchase.json, TD-TC-041767.step2.timeout-reversal.json, TD-TC-041767.step3.timeout-reversal.json, TD-TC-041767.step4.timeout-reversal.json<br>TC-041768 → TD-TC-041768.step1.purchase.json, TD-TC-041768.step2.reversal.json, TD-TC-041768.step3.totals.json<br>TC-041769 → TD-TC-041769.step1.purchase.json, TD-TC-041769.step2.totals.json<br>TC-041771 → TD-TC-041771.json<br>TC-041772 → TD-TC-041772.json<br>TC-041775 → TD-TC-041775.json<br>TC-041777 → TD-TC-041777.json<br>TC-041778 → TD-TC-041778.json<br>TC-041779 → TD-TC-041779.json<br>TC-041780 → TD-TC-041780.json<br>TC-041782 → TD-TC-041782.json<br>TC-041783 → TD-TC-041783.json<br>TC-041784 → TD-TC-041784.json<br>TC-041785 → TD-TC-041785.json<br>TC-041790 → TD-TC-041790.json<br>TC-041792 → TD-TC-041792.json<br>TC-041793 → TD-TC-041793.json<br>TC-041794 → TD-TC-041794.step1.purchase.json, TD-TC-041794.step2.reversal.json<br>TC-041795 → TD-TC-041795.step1.purchase.json, TD-TC-041795.step2.timeout-reversal.json<br>TC-041798 → TD-TC-041798.step1.purchase.json, TD-TC-041798.step2.timeout-reversal.json<br>TC-041799 → TD-TC-041799.step1.purchase.json, TD-TC-041799.step2.timeout-reversal.json<br>TC-041800 → TD-TC-041800.step1.purchase.json, TD-TC-041800.step2.timeout-reversal.json, TD-TC-041800.step3.timeout-reversal.json, TD-TC-041800.step4.timeout-reversal.json<br>TC-041801 → TD-TC-041801.step1.purchase.json, TD-TC-041801.step2.reversal.json, TD-TC-041801.step3.totals.json<br>TC-041802 → TD-TC-041802.step1.purchase.json, TD-TC-041802.step2.totals.json<br>TC-041804 → TD-TC-041804.json<br>TC-041805 → TD-TC-041805.json<br>TC-041808 → TD-TC-041808.json<br>TC-041810 → TD-TC-041810.json<br>TC-041811 → TD-TC-041811.json<br>TC-041812 → TD-TC-041812.json<br>TC-041813 → TD-TC-041813.json<br>TC-041815 → TD-TC-041815.json<br>TC-041816 → TD-TC-041816.json<br>TC-041817 → TD-TC-041817.json<br>TC-041818 → TD-TC-041818.json<br>TC-041823 → TD-TC-041823.json<br>TC-041825 → TD-TC-041825.json<br>TC-041826 → TD-TC-041826.json<br>TC-041827 → TD-TC-041827.step1.purchase.json, TD-TC-041827.step2.reversal.json<br>TC-041828 → TD-TC-041828.step1.purchase.json, TD-TC-041828.step2.timeout-reversal.json<br>TC-041831 → TD-TC-041831.step1.purchase.json, TD-TC-041831.step2.timeout-reversal.json<br>TC-041832 → TD-TC-041832.step1.purchase.json, TD-TC-041832.step2.timeout-reversal.json<br>TC-041833 → TD-TC-041833.step1.purchase.json, TD-TC-041833.step2.timeout-reversal.json, TD-TC-041833.step3.timeout-reversal.json, TD-TC-041833.step4.timeout-reversal.json<br>TC-041834 → TD-TC-041834.step1.purchase.json, TD-TC-041834.step2.reversal.json, TD-TC-041834.step3.totals.json<br>TC-041835 → TD-TC-041835.step1.purchase.json, TD-TC-041835.step2.totals.json<br>TC-041837 → TD-TC-041837.json<br>TC-041838 → TD-TC-041838.json<br>TC-041841 → TD-TC-041841.json<br>TC-041843 → TD-TC-041843.json<br>TC-041844 → TD-TC-041844.json<br>TC-041845 → TD-TC-041845.json<br>TC-041846 → TD-TC-041846.json<br>TC-041848 → TD-TC-041848.json<br>TC-041849 → TD-TC-041849.json<br>TC-041850 → TD-TC-041850.json<br>TC-041851 → TD-TC-041851.json<br>TC-041856 → TD-TC-041856.json<br>TC-041857 → TD-TC-041857.json<br>TC-041858 → TD-TC-041858.json<br>TC-041859 → TD-TC-041859.step1.purchase.json, TD-TC-041859.step2.reversal.json<br>TC-041860 → TD-TC-041860.step1.purchase.json, TD-TC-041860.step2.timeout-reversal.json<br>TC-041863 → TD-TC-041863.step1.purchase.json, TD-TC-041863.step2.timeout-reversal.json<br>TC-041864 → TD-TC-041864.step1.purchase.json, TD-TC-041864.step2.timeout-reversal.json<br>TC-041865 → TD-TC-041865.step1.purchase.json, TD-TC-041865.step2.timeout-reversal.json, TD-TC-041865.step3.timeout-reversal.json, TD-TC-041865.step4.timeout-reversal.json<br>TC-041866 → TD-TC-041866.step1.purchase.json, TD-TC-041866.step2.reversal.json, TD-TC-041866.step3.totals.json<br>TC-041867 → TD-TC-041867.step1.purchase.json, TD-TC-041867.step2.totals.json<br>TC-041868 → TD-TC-041868.json<br>TC-041869 → TD-TC-041869.json<br>TC-041873 → TD-TC-041873.json<br>TC-041874 → TD-TC-041874.json<br>TC-041876 → TD-TC-041876.json<br>TC-041877 → TD-TC-041877.json<br>TC-041878 → TD-TC-041878.json<br>TC-041879 → TD-TC-041879.json<br>TC-041881 → TD-TC-041881.json<br>TC-041882 → TD-TC-041882.json<br>TC-041883 → TD-TC-041883.json<br>TC-041884 → TD-TC-041884.json<br>TC-041889 → TD-TC-041889.json<br>TC-041891 → TD-TC-041891.json<br>TC-041892 → TD-TC-041892.json<br>TC-041893 → TD-TC-041893.step1.purchase.json, TD-TC-041893.step2.reversal.json<br>TC-041894 → TD-TC-041894.step1.purchase.json, TD-TC-041894.step2.timeout-reversal.json<br>TC-041897 → TD-TC-041897.step1.purchase.json, TD-TC-041897.step2.timeout-reversal.json<br>TC-041898 → TD-TC-041898.step1.purchase.json, TD-TC-041898.step2.timeout-reversal.json<br>TC-041899 → TD-TC-041899.step1.purchase.json, TD-TC-041899.step2.timeout-reversal.json, TD-TC-041899.step3.timeout-reversal.json, TD-TC-041899.step4.timeout-reversal.json<br>TC-041900 → TD-TC-041900.step1.purchase.json, TD-TC-041900.step2.reversal.json, TD-TC-041900.step3.totals.json<br>TC-041901 → TD-TC-041901.step1.purchase.json, TD-TC-041901.step2.totals.json<br>TC-041903 → TD-TC-041903.json<br>TC-041904 → TD-TC-041904.json<br>TC-041907 → TD-TC-041907.json<br>TC-041910 → TD-TC-041910.step1.return.json, TD-TC-041910.step2.void-return.json<br>TC-041912 → TD-TC-041912.step1.return.json, TD-TC-041912.step2.void-return.json, TD-TC-041912.step3.totals.json<br>TC-041913 → TD-TC-041913.step1.return.json, TD-TC-041913.step2.totals.json<br>TC-041914 → TD-TC-041914.json<br>TC-041916 → TD-TC-041916.json<br>TC-041919 → TD-TC-041919.step1.return.json, TD-TC-041919.step2.void-return.json<br>TC-041921 → TD-TC-041921.step1.return.json, TD-TC-041921.step2.void-return.json, TD-TC-041921.step3.totals.json<br>TC-041922 → TD-TC-041922.step1.return.json, TD-TC-041922.step2.totals.json<br>TC-041923 → TD-TC-041923.json<br>TC-041925 → TD-TC-041925.step1.return.json, TD-TC-041925.step2.void-return.json<br>TC-041926 → TD-TC-041926.json<br>TC-041929 → TD-TC-041929.step1.return.json, TD-TC-041929.step2.void-return.json<br>TC-041931 → TD-TC-041931.step1.return.json, TD-TC-041931.step2.void-return.json, TD-TC-041931.step3.totals.json<br>TC-041932 → TD-TC-041932.step1.return.json, TD-TC-041932.step2.totals.json<br>TC-041934 → TD-TC-041934.json<br>TC-041937 → TD-TC-041937.step1.return.json, TD-TC-041937.step2.void-return.json<br>TC-041939 → TD-TC-041939.step1.return.json, TD-TC-041939.step2.void-return.json, TD-TC-041939.step3.totals.json<br>TC-041940 → TD-TC-041940.step1.return.json, TD-TC-041940.step2.totals.json<br>TC-041942 → TD-TC-041942.json<br>TC-041945 → TD-TC-041945.step1.return.json, TD-TC-041945.step2.void-return.json<br>TC-041947 → TD-TC-041947.step1.return.json, TD-TC-041947.step2.void-return.json, TD-TC-041947.step3.totals.json<br>TC-041948 → TD-TC-041948.step1.return.json, TD-TC-041948.step2.totals.json<br>TC-041950 → TD-TC-041950.json<br>TC-041953 → TD-TC-041953.step1.return.json, TD-TC-041953.step2.void-return.json<br>TC-041955 → TD-TC-041955.step1.return.json, TD-TC-041955.step2.void-return.json, TD-TC-041955.step3.totals.json<br>TC-041956 → TD-TC-041956.step1.return.json, TD-TC-041956.step2.totals.json<br>TC-041958 → TD-TC-041958.json<br>TC-041961 → TD-TC-041961.step1.return.json, TD-TC-041961.step2.void-return.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-041964 → TD-TC-041964.step1.return.json, TD-TC-041964.step2.totals.json<br>TC-041966 → TD-TC-041966.json<br>TC-041969 → TD-TC-041969.step1.return.json, TD-TC-041969.step2.void-return.json<br>TC-041971 → TD-TC-041971.step1.return.json, TD-TC-041971.step2.void-return.json, TD-TC-041971.step3.totals.json<br>TC-041972 → TD-TC-041972.step1.return.json, TD-TC-041972.step2.totals.json<br>TC-041974 → TD-TC-041974.json<br>TC-041975 → TD-TC-041975.step1.balance-inquiry.json, TD-TC-041975.step2.totals.json<br>TC-041976 → TD-TC-041976.json<br>TC-041978 → TD-TC-041978.json<br>TC-041979 → TD-TC-041979.step1.balance-inquiry.json, TD-TC-041979.step2.totals.json<br>TC-041980 → TD-TC-041980.json<br>TC-041982 → TD-TC-041982.json<br>TC-041983 → TD-TC-041983.step1.balance-inquiry.json, TD-TC-041983.step2.totals.json<br>TC-041985 → TD-TC-041985.json<br>TC-041986 → TD-TC-041986.step1.balance-inquiry.json, TD-TC-041986.step2.totals.json<br>TC-041988 → TD-TC-041988.json<br>TC-041989 → TD-TC-041989.step1.balance-inquiry.json, TD-TC-041989.step2.totals.json<br>TC-041991 → TD-TC-041991.json<br>TC-041992 → TD-TC-041992.step1.balance-inquiry.json, TD-TC-041992.step2.totals.json<br>TC-041994 → TD-TC-041994.json<br>TC-041995 → TD-TC-041995.step1.balance-inquiry.json, TD-TC-041995.step2.totals.json<br>TC-041997 → TD-TC-041997.json<br>TC-041998 → TD-TC-041998.step1.balance-inquiry.json, TD-TC-041998.step2.totals.json<br>TC-042000 → TD-TC-042000.json<br>TC-042001 → TD-TC-042001.json<br>TC-042002 → TD-TC-042002.json<br>TC-042003 → TD-TC-042003.json<br>TC-042004 → TD-TC-042004.json<br>TC-042005 → TD-TC-042005.json<br>TC-042006 → TD-TC-042006.json<br>TC-042007 → TD-TC-042007.json<br>TC-042009 → TD-TC-042009.json<br>TC-042010 → TD-TC-042010.json<br>TC-042012 → TD-TC-042012.json<br>TC-042013 → TD-TC-042013.json<br>TC-042015 → TD-TC-042015.json<br>TC-042017 → TD-TC-042017.json<br>TC-042019 → TD-TC-042019.json<br>TC-042021 → TD-TC-042021.json<br>TC-042023 → TD-TC-042023.json<br>TC-042024 → TD-TC-042024.json<br>TC-042025 → TD-TC-042025.json<br>TC-042026 → TD-TC-042026.json<br>TC-042027 → TD-TC-042027.json<br>TC-042028 → TD-TC-042028.json<br>TC-042029 → TD-TC-042029.json<br>TC-042030 → TD-TC-042030.json<br>TC-042031 → TD-TC-042031.json<br>TC-042032 → TD-TC-042032.json<br>TC-042033 → TD-TC-042033.json<br>TC-042034 → TD-TC-042034.json<br>TC-042035 → TD-TC-042035.json<br>TC-042036 → TD-TC-042036.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-041629.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041630** (BR73_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-041630.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5568390713625166`**<br>• **Card Discretionary Block Data** = **`29082010511506858910`**<br>• **Encrypted PIN Block Data** = **`D97325BF922DBB05CD3BFF85F8304F2ECDC0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416301`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-041630.json line 10](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041630.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-041657 → TD-TC-041657.step1.purchase.json, TD-TC-041657.step2.totals.json<br>TC-041695 → TD-TC-041695.step1.purchase.json, TD-TC-041695.step2.totals.json<br>TC-041730 → TD-TC-041730.step1.purchase.json, TD-TC-041730.step2.totals.json<br>TC-041769 → TD-TC-041769.step1.purchase.json, TD-TC-041769.step2.totals.json<br>TC-041802 → TD-TC-041802.step1.purchase.json, TD-TC-041802.step2.totals.json<br>TC-041835 → TD-TC-041835.step1.purchase.json, TD-TC-041835.step2.totals.json<br>TC-041867 → TD-TC-041867.step1.purchase.json, TD-TC-041867.step2.totals.json<br>TC-041901 → TD-TC-041901.step1.purchase.json, TD-TC-041901.step2.totals.json<br>TC-041912 → TD-TC-041912.step1.return.json, TD-TC-041912.step2.void-return.json, TD-TC-041912.step3.totals.json<br>TC-041913 → TD-TC-041913.step1.return.json, TD-TC-041913.step2.totals.json<br>TC-041921 → TD-TC-041921.step1.return.json, TD-TC-041921.step2.void-return.json, TD-TC-041921.step3.totals.json<br>TC-041922 → TD-TC-041922.step1.return.json, TD-TC-041922.step2.totals.json<br>TC-041931 → TD-TC-041931.step1.return.json, TD-TC-041931.step2.void-return.json, TD-TC-041931.step3.totals.json<br>TC-041932 → TD-TC-041932.step1.return.json, TD-TC-041932.step2.totals.json<br>TC-041939 → TD-TC-041939.step1.return.json, TD-TC-041939.step2.void-return.json, TD-TC-041939.step3.totals.json<br>TC-041940 → TD-TC-041940.step1.return.json, TD-TC-041940.step2.totals.json<br>TC-041947 → TD-TC-041947.step1.return.json, TD-TC-041947.step2.void-return.json, TD-TC-041947.step3.totals.json<br>TC-041948 → TD-TC-041948.step1.return.json, TD-TC-041948.step2.totals.json<br>TC-041955 → TD-TC-041955.step1.return.json, TD-TC-041955.step2.void-return.json, TD-TC-041955.step3.totals.json<br>TC-041956 → TD-TC-041956.step1.return.json, TD-TC-041956.step2.totals.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-041964 → TD-TC-041964.step1.return.json, TD-TC-041964.step2.totals.json<br>TC-041971 → TD-TC-041971.step1.return.json, TD-TC-041971.step2.void-return.json, TD-TC-041971.step3.totals.json<br>TC-041972 → TD-TC-041972.step1.return.json, TD-TC-041972.step2.totals.json<br>TC-041975 → TD-TC-041975.step1.balance-inquiry.json, TD-TC-041975.step2.totals.json<br>TC-041979 → TD-TC-041979.step1.balance-inquiry.json, TD-TC-041979.step2.totals.json<br>TC-041983 → TD-TC-041983.step1.balance-inquiry.json, TD-TC-041983.step2.totals.json<br>TC-041986 → TD-TC-041986.step1.balance-inquiry.json, TD-TC-041986.step2.totals.json<br>TC-041989 → TD-TC-041989.step1.balance-inquiry.json, TD-TC-041989.step2.totals.json<br>TC-041992 → TD-TC-041992.step1.balance-inquiry.json, TD-TC-041992.step2.totals.json<br>TC-041995 → TD-TC-041995.step1.balance-inquiry.json, TD-TC-041995.step2.totals.json<br>TC-041998 → TD-TC-041998.step1.balance-inquiry.json, TD-TC-041998.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041657** (BR73_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-041657.step1.purchase.json`, `TD-TC-041657.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041657.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533512582231170`**<br>• **Card Discretionary Block Data** = **`31072015057164961410`**<br>• **Encrypted PIN Block Data** = **`30F74AA4138C7A56DED4BA465BA1110910C1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416571`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041657.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`OYYE2YOG`**<br>• **Software Version** = **`V35XBCJU`**<br>• **Firmware Version** = **`B167O64E`**<br>• **Sequence Number** = **`416572`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-041657.step2.totals.json line 20](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041657.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-041841 → TD-TC-041841.json<br>TC-041843 → TD-TC-041843.json<br>TC-041844 → TD-TC-041844.json<br>TC-041845 → TD-TC-041845.json<br>TC-041846 → TD-TC-041846.json<br>TC-041848 → TD-TC-041848.json<br>TC-041849 → TD-TC-041849.json<br>TC-041850 → TD-TC-041850.json<br>TC-041851 → TD-TC-041851.json<br>TC-041856 → TD-TC-041856.json<br>TC-041857 → TD-TC-041857.json<br>TC-041858 → TD-TC-041858.json<br>TC-041859 → TD-TC-041859.step1.purchase.json, TD-TC-041859.step2.reversal.json<br>TC-041860 → TD-TC-041860.step1.purchase.json, TD-TC-041860.step2.timeout-reversal.json<br>TC-041863 → TD-TC-041863.step1.purchase.json, TD-TC-041863.step2.timeout-reversal.json<br>TC-041864 → TD-TC-041864.step1.purchase.json, TD-TC-041864.step2.timeout-reversal.json<br>TC-041865 → TD-TC-041865.step1.purchase.json, TD-TC-041865.step2.timeout-reversal.json, TD-TC-041865.step3.timeout-reversal.json, TD-TC-041865.step4.timeout-reversal.json<br>TC-041866 → TD-TC-041866.step1.purchase.json, TD-TC-041866.step2.reversal.json, TD-TC-041866.step3.totals.json<br>TC-041867 → TD-TC-041867.step1.purchase.json, TD-TC-041867.step2.totals.json<br>TC-041868 → TD-TC-041868.json<br>TC-041869 → TD-TC-041869.json<br>TC-041873 → TD-TC-041873.json<br>TC-041958 → TD-TC-041958.json<br>TC-041961 → TD-TC-041961.step1.return.json, TD-TC-041961.step2.void-return.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-041964 → TD-TC-041964.step1.return.json, TD-TC-041964.step2.totals.json<br>TC-041994 → TD-TC-041994.json<br>TC-041995 → TD-TC-041995.step1.balance-inquiry.json, TD-TC-041995.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569314527676172`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Encrypted PIN Block Data** = **`90365E6A8571E593AB538810D7B4F431EA5D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`418411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041841.json line 27](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041841.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041740 → TD-TC-041740.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041740** (BR73_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-041740.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5560845562376714`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`417401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-041740.json line 23](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_data/TD-TC-041740.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042038 → TD-TC-042038.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-041739.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042038** (BR73_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-042038.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568646490785097`**<br>• **Card Discretionary Block Data** = **`31042012638080406510`**<br>• **Encrypted PIN Block Data** = **`7AE88277E2F95A3004E55D8083851DA4EBBA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420381`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-041649 → TD-TC-041649.step1.purchase.json, TD-TC-041649.step2.reversal.json<br>TC-041650 → TD-TC-041650.step1.purchase.json, TD-TC-041650.step2.timeout-reversal.json<br>TC-041651 → TD-TC-041651.step1.purchase.json, TD-TC-041651.step2.timeout-reversal.json, TD-TC-041651.step3.timeout-reversal.json<br>TC-041653 → TD-TC-041653.step1.purchase.json, TD-TC-041653.step2.timeout-reversal.json<br>TC-041654 → TD-TC-041654.step1.purchase.json, TD-TC-041654.step2.timeout-reversal.json<br>TC-041655 → TD-TC-041655.step1.purchase.json, TD-TC-041655.step2.timeout-reversal.json, TD-TC-041655.step3.timeout-reversal.json, TD-TC-041655.step4.timeout-reversal.json<br>TC-041656 → TD-TC-041656.step1.purchase.json, TD-TC-041656.step2.reversal.json, TD-TC-041656.step3.totals.json<br>TC-041687 → TD-TC-041687.step1.purchase.json, TD-TC-041687.step2.reversal.json<br>TC-041688 → TD-TC-041688.step1.purchase.json, TD-TC-041688.step2.timeout-reversal.json<br>TC-041689 → TD-TC-041689.step1.purchase.json, TD-TC-041689.step2.timeout-reversal.json, TD-TC-041689.step3.timeout-reversal.json<br>TC-041691 → TD-TC-041691.step1.purchase.json, TD-TC-041691.step2.timeout-reversal.json<br>TC-041692 → TD-TC-041692.step1.purchase.json, TD-TC-041692.step2.timeout-reversal.json<br>TC-041693 → TD-TC-041693.step1.purchase.json, TD-TC-041693.step2.timeout-reversal.json, TD-TC-041693.step3.timeout-reversal.json, TD-TC-041693.step4.timeout-reversal.json<br>TC-041694 → TD-TC-041694.step1.purchase.json, TD-TC-041694.step2.reversal.json, TD-TC-041694.step3.totals.json<br>TC-041702 → TD-TC-041702.step1.purchase.json, TD-TC-041702.step2.reversal.json<br>TC-041722 → TD-TC-041722.step1.purchase.json, TD-TC-041722.step2.reversal.json<br>TC-041723 → TD-TC-041723.step1.purchase.json, TD-TC-041723.step2.timeout-reversal.json<br>TC-041724 → TD-TC-041724.step1.purchase.json, TD-TC-041724.step2.timeout-reversal.json, TD-TC-041724.step3.timeout-reversal.json<br>TC-041726 → TD-TC-041726.step1.purchase.json, TD-TC-041726.step2.timeout-reversal.json<br>TC-041727 → TD-TC-041727.step1.purchase.json, TD-TC-041727.step2.timeout-reversal.json<br>TC-041728 → TD-TC-041728.step1.purchase.json, TD-TC-041728.step2.timeout-reversal.json, TD-TC-041728.step3.timeout-reversal.json, TD-TC-041728.step4.timeout-reversal.json<br>TC-041729 → TD-TC-041729.step1.purchase.json, TD-TC-041729.step2.reversal.json, TD-TC-041729.step3.totals.json<br>TC-041741 → TD-TC-041741.json<br>TC-041761 → TD-TC-041761.step1.purchase.json, TD-TC-041761.step2.reversal.json<br>TC-041762 → TD-TC-041762.step1.purchase.json, TD-TC-041762.step2.timeout-reversal.json<br>TC-041763 → TD-TC-041763.step1.purchase.json, TD-TC-041763.step2.timeout-reversal.json, TD-TC-041763.step3.timeout-reversal.json<br>TC-041765 → TD-TC-041765.step1.purchase.json, TD-TC-041765.step2.timeout-reversal.json<br>TC-041766 → TD-TC-041766.step1.purchase.json, TD-TC-041766.step2.timeout-reversal.json<br>TC-041767 → TD-TC-041767.step1.purchase.json, TD-TC-041767.step2.timeout-reversal.json, TD-TC-041767.step3.timeout-reversal.json, TD-TC-041767.step4.timeout-reversal.json<br>TC-041768 → TD-TC-041768.step1.purchase.json, TD-TC-041768.step2.reversal.json, TD-TC-041768.step3.totals.json<br>TC-041794 → TD-TC-041794.step1.purchase.json, TD-TC-041794.step2.reversal.json<br>TC-041795 → TD-TC-041795.step1.purchase.json, TD-TC-041795.step2.timeout-reversal.json<br>TC-041796 → TD-TC-041796.step1.purchase.json, TD-TC-041796.step2.timeout-reversal.json, TD-TC-041796.step3.timeout-reversal.json<br>TC-041798 → TD-TC-041798.step1.purchase.json, TD-TC-041798.step2.timeout-reversal.json<br>TC-041799 → TD-TC-041799.step1.purchase.json, TD-TC-041799.step2.timeout-reversal.json<br>TC-041800 → TD-TC-041800.step1.purchase.json, TD-TC-041800.step2.timeout-reversal.json, TD-TC-041800.step3.timeout-reversal.json, TD-TC-041800.step4.timeout-reversal.json<br>TC-041801 → TD-TC-041801.step1.purchase.json, TD-TC-041801.step2.reversal.json, TD-TC-041801.step3.totals.json<br>TC-041827 → TD-TC-041827.step1.purchase.json, TD-TC-041827.step2.reversal.json<br>TC-041828 → TD-TC-041828.step1.purchase.json, TD-TC-041828.step2.timeout-reversal.json<br>TC-041829 → TD-TC-041829.step1.purchase.json, TD-TC-041829.step2.timeout-reversal.json, TD-TC-041829.step3.timeout-reversal.json<br>TC-041831 → TD-TC-041831.step1.purchase.json, TD-TC-041831.step2.timeout-reversal.json<br>TC-041832 → TD-TC-041832.step1.purchase.json, TD-TC-041832.step2.timeout-reversal.json<br>TC-041833 → TD-TC-041833.step1.purchase.json, TD-TC-041833.step2.timeout-reversal.json, TD-TC-041833.step3.timeout-reversal.json, TD-TC-041833.step4.timeout-reversal.json<br>TC-041834 → TD-TC-041834.step1.purchase.json, TD-TC-041834.step2.reversal.json, TD-TC-041834.step3.totals.json<br>TC-041859 → TD-TC-041859.step1.purchase.json, TD-TC-041859.step2.reversal.json<br>TC-041860 → TD-TC-041860.step1.purchase.json, TD-TC-041860.step2.timeout-reversal.json<br>TC-041861 → TD-TC-041861.step1.purchase.json, TD-TC-041861.step2.timeout-reversal.json, TD-TC-041861.step3.timeout-reversal.json<br>TC-041863 → TD-TC-041863.step1.purchase.json, TD-TC-041863.step2.timeout-reversal.json<br>TC-041864 → TD-TC-041864.step1.purchase.json, TD-TC-041864.step2.timeout-reversal.json<br>TC-041865 → TD-TC-041865.step1.purchase.json, TD-TC-041865.step2.timeout-reversal.json, TD-TC-041865.step3.timeout-reversal.json, TD-TC-041865.step4.timeout-reversal.json<br>TC-041866 → TD-TC-041866.step1.purchase.json, TD-TC-041866.step2.reversal.json, TD-TC-041866.step3.totals.json<br>TC-041893 → TD-TC-041893.step1.purchase.json, TD-TC-041893.step2.reversal.json<br>TC-041894 → TD-TC-041894.step1.purchase.json, TD-TC-041894.step2.timeout-reversal.json<br>TC-041895 → TD-TC-041895.step1.purchase.json, TD-TC-041895.step2.timeout-reversal.json, TD-TC-041895.step3.timeout-reversal.json<br>TC-041897 → TD-TC-041897.step1.purchase.json, TD-TC-041897.step2.timeout-reversal.json<br>TC-041898 → TD-TC-041898.step1.purchase.json, TD-TC-041898.step2.timeout-reversal.json<br>TC-041899 → TD-TC-041899.step1.purchase.json, TD-TC-041899.step2.timeout-reversal.json, TD-TC-041899.step3.timeout-reversal.json, TD-TC-041899.step4.timeout-reversal.json<br>TC-041900 → TD-TC-041900.step1.purchase.json, TD-TC-041900.step2.reversal.json, TD-TC-041900.step3.totals.json<br>TC-041907 → TD-TC-041907.json<br>TC-041908 → TD-TC-041908.step1.return.json, TD-TC-041908.step2.void-return.json<br>TC-041909 → TD-TC-041909.step1.return.json, TD-TC-041909.step2.void-return.json<br>TC-041910 → TD-TC-041910.step1.return.json, TD-TC-041910.step2.void-return.json<br>TC-041911 → TD-TC-041911.step1.return.json, TD-TC-041911.step2.void-return.json, TD-TC-041911.step3.void-return.json<br>TC-041912 → TD-TC-041912.step1.return.json, TD-TC-041912.step2.void-return.json, TD-TC-041912.step3.totals.json<br>TC-041913 → TD-TC-041913.step1.return.json, TD-TC-041913.step2.totals.json<br>TC-041914 → TD-TC-041914.json<br>TC-041916 → TD-TC-041916.json<br>TC-041917 → TD-TC-041917.step1.return.json, TD-TC-041917.step2.void-return.json<br>TC-041918 → TD-TC-041918.step1.return.json, TD-TC-041918.step2.void-return.json<br>TC-041919 → TD-TC-041919.step1.return.json, TD-TC-041919.step2.void-return.json<br>TC-041920 → TD-TC-041920.step1.return.json, TD-TC-041920.step2.void-return.json, TD-TC-041920.step3.void-return.json<br>TC-041921 → TD-TC-041921.step1.return.json, TD-TC-041921.step2.void-return.json, TD-TC-041921.step3.totals.json<br>TC-041922 → TD-TC-041922.step1.return.json, TD-TC-041922.step2.totals.json<br>TC-041923 → TD-TC-041923.json<br>TC-041925 → TD-TC-041925.step1.return.json, TD-TC-041925.step2.void-return.json<br>TC-041926 → TD-TC-041926.json<br>TC-041927 → TD-TC-041927.step1.return.json, TD-TC-041927.step2.void-return.json<br>TC-041928 → TD-TC-041928.step1.return.json, TD-TC-041928.step2.void-return.json<br>TC-041929 → TD-TC-041929.step1.return.json, TD-TC-041929.step2.void-return.json<br>TC-041930 → TD-TC-041930.step1.return.json, TD-TC-041930.step2.void-return.json, TD-TC-041930.step3.void-return.json<br>TC-041931 → TD-TC-041931.step1.return.json, TD-TC-041931.step2.void-return.json, TD-TC-041931.step3.totals.json<br>TC-041932 → TD-TC-041932.step1.return.json, TD-TC-041932.step2.totals.json<br>TC-041934 → TD-TC-041934.json<br>TC-041935 → TD-TC-041935.step1.return.json, TD-TC-041935.step2.void-return.json<br>TC-041936 → TD-TC-041936.step1.return.json, TD-TC-041936.step2.void-return.json<br>TC-041937 → TD-TC-041937.step1.return.json, TD-TC-041937.step2.void-return.json<br>TC-041938 → TD-TC-041938.step1.return.json, TD-TC-041938.step2.void-return.json, TD-TC-041938.step3.void-return.json<br>TC-041939 → TD-TC-041939.step1.return.json, TD-TC-041939.step2.void-return.json, TD-TC-041939.step3.totals.json<br>TC-041940 → TD-TC-041940.step1.return.json, TD-TC-041940.step2.totals.json<br>TC-041942 → TD-TC-041942.json<br>TC-041943 → TD-TC-041943.step1.return.json, TD-TC-041943.step2.void-return.json<br>TC-041944 → TD-TC-041944.step1.return.json, TD-TC-041944.step2.void-return.json<br>TC-041945 → TD-TC-041945.step1.return.json, TD-TC-041945.step2.void-return.json<br>TC-041946 → TD-TC-041946.step1.return.json, TD-TC-041946.step2.void-return.json, TD-TC-041946.step3.void-return.json<br>TC-041947 → TD-TC-041947.step1.return.json, TD-TC-041947.step2.void-return.json, TD-TC-041947.step3.totals.json<br>TC-041948 → TD-TC-041948.step1.return.json, TD-TC-041948.step2.totals.json<br>TC-041950 → TD-TC-041950.json<br>TC-041951 → TD-TC-041951.step1.return.json, TD-TC-041951.step2.void-return.json<br>TC-041952 → TD-TC-041952.step1.return.json, TD-TC-041952.step2.void-return.json<br>TC-041953 → TD-TC-041953.step1.return.json, TD-TC-041953.step2.void-return.json<br>TC-041954 → TD-TC-041954.step1.return.json, TD-TC-041954.step2.void-return.json, TD-TC-041954.step3.void-return.json<br>TC-041955 → TD-TC-041955.step1.return.json, TD-TC-041955.step2.void-return.json, TD-TC-041955.step3.totals.json<br>TC-041956 → TD-TC-041956.step1.return.json, TD-TC-041956.step2.totals.json<br>TC-041958 → TD-TC-041958.json<br>TC-041959 → TD-TC-041959.step1.return.json, TD-TC-041959.step2.void-return.json<br>TC-041960 → TD-TC-041960.step1.return.json, TD-TC-041960.step2.void-return.json<br>TC-041961 → TD-TC-041961.step1.return.json, TD-TC-041961.step2.void-return.json<br>TC-041962 → TD-TC-041962.step1.return.json, TD-TC-041962.step2.void-return.json, TD-TC-041962.step3.void-return.json<br>TC-041963 → TD-TC-041963.step1.return.json, TD-TC-041963.step2.void-return.json, TD-TC-041963.step3.totals.json<br>TC-041964 → TD-TC-041964.step1.return.json, TD-TC-041964.step2.totals.json<br>TC-041966 → TD-TC-041966.json<br>TC-041967 → TD-TC-041967.step1.return.json, TD-TC-041967.step2.void-return.json<br>TC-041968 → TD-TC-041968.step1.return.json, TD-TC-041968.step2.void-return.json<br>TC-041969 → TD-TC-041969.step1.return.json, TD-TC-041969.step2.void-return.json<br>TC-041970 → TD-TC-041970.step1.return.json, TD-TC-041970.step2.void-return.json, TD-TC-041970.step3.void-return.json<br>TC-041971 → TD-TC-041971.step1.return.json, TD-TC-041971.step2.void-return.json, TD-TC-041971.step3.totals.json<br>TC-041972 → TD-TC-041972.step1.return.json, TD-TC-041972.step2.totals.json<br>TC-041974 → TD-TC-041974.json<br>TC-041975 → TD-TC-041975.step1.balance-inquiry.json, TD-TC-041975.step2.totals.json<br>TC-041976 → TD-TC-041976.json<br>TC-041978 → TD-TC-041978.json<br>TC-041979 → TD-TC-041979.step1.balance-inquiry.json, TD-TC-041979.step2.totals.json<br>TC-041980 → TD-TC-041980.json<br>TC-041982 → TD-TC-041982.json<br>TC-041983 → TD-TC-041983.step1.balance-inquiry.json, TD-TC-041983.step2.totals.json<br>TC-041985 → TD-TC-041985.json<br>TC-041986 → TD-TC-041986.step1.balance-inquiry.json, TD-TC-041986.step2.totals.json<br>TC-041988 → TD-TC-041988.json<br>TC-041989 → TD-TC-041989.step1.balance-inquiry.json, TD-TC-041989.step2.totals.json<br>TC-041991 → TD-TC-041991.json<br>TC-041992 → TD-TC-041992.step1.balance-inquiry.json, TD-TC-041992.step2.totals.json<br>TC-041994 → TD-TC-041994.json<br>TC-041995 → TD-TC-041995.step1.balance-inquiry.json, TD-TC-041995.step2.totals.json<br>TC-041997 → TD-TC-041997.json<br>TC-041998 → TD-TC-041998.step1.balance-inquiry.json, TD-TC-041998.step2.totals.json<br>TC-042008 → TD-TC-042008.step1.purchase.json, TD-TC-042008.step2.reversal.json, TD-TC-042008.step3.reversal.json<br>TC-042011 → TD-TC-042011.step1.purchase.json, TD-TC-042011.step2.reversal.json, TD-TC-042011.step3.reversal.json<br>TC-042014 → TD-TC-042014.step1.purchase.json, TD-TC-042014.step2.reversal.json, TD-TC-042014.step3.reversal.json<br>TC-042016 → TD-TC-042016.step1.purchase.json, TD-TC-042016.step2.reversal.json, TD-TC-042016.step3.reversal.json<br>TC-042018 → TD-TC-042018.step1.purchase.json, TD-TC-042018.step2.reversal.json, TD-TC-042018.step3.reversal.json<br>TC-042020 → TD-TC-042020.step1.purchase.json, TD-TC-042020.step2.reversal.json, TD-TC-042020.step3.reversal.json<br>TC-042022 → TD-TC-042022.step1.purchase.json, TD-TC-042022.step2.reversal.json, TD-TC-042022.step3.reversal.json<br>TC-042023 → TD-TC-042023.json<br>TC-042024 → TD-TC-042024.json<br>TC-042025 → TD-TC-042025.json<br>TC-042026 → TD-TC-042026.json<br>TC-042027 → TD-TC-042027.json<br>TC-042028 → TD-TC-042028.json<br>TC-042029 → TD-TC-042029.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-041740.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041649** (BR73_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-041649.step1.purchase.json`, `TD-TC-041649.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041649.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569430589226183`**<br>• **Card Discretionary Block Data** = **`29032016290550526110`**<br>• **Encrypted PIN Block Data** = **`6062228EEC668A47419D4F89BD4594081333`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416491`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041649.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5569430589226183`**<br>• **Card Discretionary Block Data** = **`2903`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416491`**<br>• **Approval Number** = **`0942TV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-041630 → TD-TC-041630.json<br>TC-041636 → TD-TC-041636.json<br>TC-041637 → TD-TC-041637.json<br>TC-041645 → TD-TC-041645.json<br>TC-041667 → TD-TC-041667.json<br>TC-041673 → TD-TC-041673.json<br>TC-041674 → TD-TC-041674.json<br>TC-041682 → TD-TC-041682.json<br>TC-041703 → TD-TC-041703.json<br>TC-041710 → TD-TC-041710.json<br>TC-041718 → TD-TC-041718.json<br>TC-041742 → TD-TC-041742.json<br>TC-041749 → TD-TC-041749.json<br>TC-041757 → TD-TC-041757.json<br>TC-041775 → TD-TC-041775.json<br>TC-041782 → TD-TC-041782.json<br>TC-041790 → TD-TC-041790.json<br>TC-041808 → TD-TC-041808.json<br>TC-041815 → TD-TC-041815.json<br>TC-041823 → TD-TC-041823.json<br>TC-041841 → TD-TC-041841.json<br>TC-041848 → TD-TC-041848.json<br>TC-041856 → TD-TC-041856.json<br>TC-041874 → TD-TC-041874.json<br>TC-041881 → TD-TC-041881.json<br>TC-041889 → TD-TC-041889.json<br>TC-042037 → TD-TC-042037.json<br>TC-042039 → TD-TC-042039.json<br>TC-042040 → TD-TC-042040.json<br>TC-042041 → TD-TC-042041.json<br>TC-042042 → TD-TC-042042.json<br>TC-042043 → TD-TC-042043.json<br>TC-042046 → TD-TC-042046.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041630** (BR73_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-041630.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568390713625166`**<br>• **Card Discretionary Block Data** = **`29082010511506858910`**<br>• **Encrypted PIN Block Data** = **`D97325BF922DBB05CD3BFF85F8304F2ECDC0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416301`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042048 → TD-TC-042048.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042048** (BR73_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-042048.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532715656870861`**<br>• **Card Discretionary Block Data** = **`31122013241828014310`**<br>• **Encrypted PIN Block Data** = **`2C7E3ADB156BC1C1EE63C2468902A82BA6BF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 034 (I-049/18).**<br><br>Worklist main A7 (30-11): opened TD-TC-041841/041843/041844.json; the rule is about data returned in the response, which a request cannot certify.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3<br><br>**Recorded review:** `6a0e7a1b`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 034 (I-049/18)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-041841/041843/041844.json; the rule is about data returned in the response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 038 (I-049/22).**<br><br>Worklist main A8 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `40a06043`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 038 (I-049/22)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 039 (I-049/26).**<br><br>Worklist main A9 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 039 returned only when request had I-049/26<br><br>**Recorded review:** `8bb1baab`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 039 (I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 044 (I-049/25).**<br><br>Worklist main A10 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `81a8899d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 044 (I-049/25)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 045 (I-049/27).**<br><br>Worklist main A11 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `a9cdf33f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 045 (I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 046 (I-049/28).**<br><br>Worklist main A12 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `603691b5`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 046 (I-049/28)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 047 (I-049/30).**<br><br>Worklist main A13 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 047 returned only for Visa with I-049/30<br><br>**Recorded review:** `8a53dd0e`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 047 (I-049/30)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/30; card not Visa` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-041841/041843/041844.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-041912`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): opened TD-TC-041912 steps 1-3 and sidecar; CODE-RULE-052 gives the Merchandise Return effect but states no effect for a Void of a Merchandise Return (Transaction Type U), and the sidecar notes no stated bucket effect, so the expected totals need BUYPASS confirmation.<br><br>**Action:** validator: leave out the EF bucket (net zero) and send Grand Total 00000000<br><br>**Recorded review:** `f8f79718`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041912** (BR73_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-041912.step1.return.json`, `TD-TC-041912.step2.void-return.json`, `TD-TC-041912.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → EF bucket / Grand Total`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-041912 steps 1-3 and sidecar; CODE-RULE-052 gives the Merchandise Return effect but states no effect for a Void of a Merchandise Return (Transaction Type U), and the sidecar notes no stated bucket effect, so the expected totals need BUYPASS confirmation. ⚠️<br><br>**Step 4: Action.** validator: leave out the EF bucket (net zero) and send Grand Total 00000000

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-041739`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-041739 and its TD; the premise rests on Mail/Phone Reversal being absent from the EBT supported list (quoted in TC-041740 open items, p.114) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME.<br><br>**Action:** a negative premise ATL105 states<br><br>**Recorded review:** `e99a02e9`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041739** (BR73_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Southern Alliance of States EBT card (transaction not supported) → declined<br>**File:** `TD-TC-041739.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a Southern Alliance of States EBT card expected declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-041739 and its TD; the premise rests on Mail/Phone Reversal being absent from the EBT supported list (quoted in TC-041740 open items, p.114) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** a negative premise ATL105 states

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-041740`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-041740 (Cancellation, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `cea2f2b2`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041740** (BR73_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-041740.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-041740 (Cancellation, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-041841`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-041841.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point.<br><br>**Action:** expiry format for stored credentials to confirm<br><br>**Recorded review:** `33e95f19`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041841** (BR73_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041841.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0528 with T005 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-041841.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-041913`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-041913 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm.<br><br>**Action:** representation of a negative net after a Merchandise Return<br><br>**Recorded review:** `3494fd6b`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041913** (BR73_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-041913.step1.return.json`, `TD-TC-041913.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 totals`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-041913 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** representation of a negative net after a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-041644 → TD-TC-041644.step1.purchase.json, TD-TC-041644.step2.timeout-reversal.json<br>TC-041679 → TD-TC-041679.step1.purchase.json, TD-TC-041679.step2.reversal.json<br>TC-041681 → TD-TC-041681.step1.purchase.json, TD-TC-041681.step2.timeout-reversal.json<br>TC-041715 → TD-TC-041715.step1.purchase.json, TD-TC-041715.step2.reversal.json<br>TC-041717 → TD-TC-041717.step1.purchase.json, TD-TC-041717.step2.timeout-reversal.json<br>TC-041754 → TD-TC-041754.step1.purchase.json, TD-TC-041754.step2.reversal.json<br>TC-041756 → TD-TC-041756.step1.purchase.json, TD-TC-041756.step2.timeout-reversal.json<br>TC-041787 → TD-TC-041787.step1.purchase.json, TD-TC-041787.step2.reversal.json<br>TC-041789 → TD-TC-041789.step1.purchase.json, TD-TC-041789.step2.timeout-reversal.json<br>TC-041820 → TD-TC-041820.step1.purchase.json, TD-TC-041820.step2.reversal.json<br>TC-041822 → TD-TC-041822.step1.purchase.json, TD-TC-041822.step2.timeout-reversal.json<br>TC-041853 → TD-TC-041853.step1.purchase.json, TD-TC-041853.step2.reversal.json<br>TC-041855 → TD-TC-041855.step1.purchase.json, TD-TC-041855.step2.timeout-reversal.json<br>TC-041886 → TD-TC-041886.step1.purchase.json, TD-TC-041886.step2.reversal.json<br>TC-041888 → TD-TC-041888.step1.purchase.json, TD-TC-041888.step2.timeout-reversal.json<br>TC-041909 → TD-TC-041909.step1.return.json, TD-TC-041909.step2.void-return.json<br>TC-041918 → TD-TC-041918.step1.return.json, TD-TC-041918.step2.void-return.json<br>TC-041928 → TD-TC-041928.step1.return.json, TD-TC-041928.step2.void-return.json<br>TC-041936 → TD-TC-041936.step1.return.json, TD-TC-041936.step2.void-return.json<br>TC-041944 → TD-TC-041944.step1.return.json, TD-TC-041944.step2.void-return.json<br>TC-041952 → TD-TC-041952.step1.return.json, TD-TC-041952.step2.void-return.json<br>TC-041960 → TD-TC-041960.step1.return.json, TD-TC-041960.step2.void-return.json<br>TC-041968 → TD-TC-041968.step1.return.json, TD-TC-041968.step2.void-return.json<br>TC-042040 → TD-TC-042040.json<br>TC-042047 → TD-TC-042047.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041644** (BR73_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041644.step1.purchase.json`, `TD-TC-041644.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041644.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-041641`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-041641 step1/step2; Appendix E (code E-2b) lists 073 as EBT food stamps, the right card type for this Southern Alliance of States EBT BR, so the Prompt Code is not a second break - the validator assumed a credit card.<br><br>**Conclusion:** Card Type 073 is a valid EBT card type; validator expected 020 (Credit)<br><br>**Recorded review:** `58d9ec79`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041641** (BR73_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041641.step1.purchase.json`, `TD-TC-041641.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073 (Card Type 073 = EBT food stamps)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-041641 step1/step2; Appendix E (code E-2b) lists 073 as EBT food stamps, the right card type for this Southern Alliance of States EBT BR, so the Prompt Code is not a second break - the validator assumed a credit card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 is a valid EBT card type; validator expected 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-041629`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-041629.json; Appendix E (code E-2b) lists 073 as EBT food stamps, which fits a Southern Alliance of States EBT purchase, so the finding (built on a credit card assumption) is a false positive.<br><br>**Conclusion:** Card Type 073 is valid for this EBT BR; validator expected 020 (Credit)<br><br>**Recorded review:** `fc1e78b4`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041629** (BR73_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041629.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073 = EBT food stamps)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-041629.json; Appendix E (code E-2b) lists 073 as EBT food stamps, which fits a Southern Alliance of States EBT purchase, so the finding (built on a credit card assumption) is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 is valid for this EBT BR; validator expected 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-041642`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-041642 step1/step2; the different Terminal Identifier is the deliberate negative value and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br><br>**Conclusion:** a different terminal for the negative test<br><br>**Recorded review:** `093685d8`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/southern_alliance_of_states_ebt/Southern_Alliance_of_States_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041642** (BR73_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041642.step1.purchase.json`, `TD-TC-041642.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-041642 step1/step2; the different Terminal Identifier is the deliberate negative value and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a different terminal for the negative test

</td>
</tr>
</tbody>
</table>
