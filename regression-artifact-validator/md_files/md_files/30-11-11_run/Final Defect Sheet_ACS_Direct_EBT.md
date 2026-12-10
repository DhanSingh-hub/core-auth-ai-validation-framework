# Run Set 30-11-2026: Defect Sheet (ACS Direct EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/acs_direct_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/acs_direct_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-0e3e864040`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `acs_direct_ebt:main:20261130-221723-caa3fe` (status `finalized`)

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

**Main:** [ACS_Direct_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md>) · easy-read: [ACS_Direct_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md>)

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

13-38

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

39-42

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (25 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-38

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

39-42

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `acs_direct_ebt@20261130-221723-caa3fe`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-046158 → TD-TC-046158.step1.purchase.json, TD-TC-046158.step2.reversal.json<br>TC-046159 → TD-TC-046159.step1.purchase.json, TD-TC-046159.step2.reversal.json<br>TC-046160 → TD-TC-046160.step1.purchase.json, TD-TC-046160.step2.timeout-reversal.json<br>TC-046161 → TD-TC-046161.step1.purchase.json, TD-TC-046161.step2.timeout-reversal.json<br>TC-046166 → TD-TC-046166.step1.purchase.json, TD-TC-046166.step2.reversal.json<br>TC-046167 → TD-TC-046167.step1.purchase.json, TD-TC-046167.step2.timeout-reversal.json<br>TC-046168 → TD-TC-046168.step1.purchase.json, TD-TC-046168.step2.timeout-reversal.json, TD-TC-046168.step3.timeout-reversal.json<br>TC-046169 → TD-TC-046169.step1.purchase.json, TD-TC-046169.step2.timeout-reversal.json<br>TC-046170 → TD-TC-046170.step1.purchase.json, TD-TC-046170.step2.timeout-reversal.json<br>TC-046171 → TD-TC-046171.step1.purchase.json, TD-TC-046171.step2.timeout-reversal.json<br>TC-046172 → TD-TC-046172.step1.purchase.json, TD-TC-046172.step2.timeout-reversal.json, TD-TC-046172.step3.timeout-reversal.json, TD-TC-046172.step4.timeout-reversal.json<br>TC-046173 → TD-TC-046173.step1.purchase.json, TD-TC-046173.step2.reversal.json, TD-TC-046173.step3.totals.json<br>TC-046191 → TD-TC-046191.step1.purchase.json, TD-TC-046191.step2.reversal.json<br>TC-046192 → TD-TC-046192.step1.purchase.json, TD-TC-046192.step2.reversal.json<br>TC-046193 → TD-TC-046193.step1.purchase.json, TD-TC-046193.step2.timeout-reversal.json<br>TC-046194 → TD-TC-046194.step1.purchase.json, TD-TC-046194.step2.timeout-reversal.json<br>TC-046199 → TD-TC-046199.step1.purchase.json, TD-TC-046199.step2.reversal.json<br>TC-046200 → TD-TC-046200.step1.purchase.json, TD-TC-046200.step2.timeout-reversal.json<br>TC-046201 → TD-TC-046201.step1.purchase.json, TD-TC-046201.step2.timeout-reversal.json, TD-TC-046201.step3.timeout-reversal.json<br>TC-046202 → TD-TC-046202.step1.purchase.json, TD-TC-046202.step2.timeout-reversal.json<br>TC-046203 → TD-TC-046203.step1.purchase.json, TD-TC-046203.step2.timeout-reversal.json<br>TC-046204 → TD-TC-046204.step1.purchase.json, TD-TC-046204.step2.timeout-reversal.json<br>TC-046205 → TD-TC-046205.step1.purchase.json, TD-TC-046205.step2.timeout-reversal.json, TD-TC-046205.step3.timeout-reversal.json, TD-TC-046205.step4.timeout-reversal.json<br>TC-046206 → TD-TC-046206.step1.purchase.json, TD-TC-046206.step2.reversal.json, TD-TC-046206.step3.totals.json<br>TC-046224 → TD-TC-046224.step1.purchase.json, TD-TC-046224.step2.reversal.json<br>TC-046225 → TD-TC-046225.step1.purchase.json, TD-TC-046225.step2.reversal.json<br>TC-046226 → TD-TC-046226.step1.purchase.json, TD-TC-046226.step2.timeout-reversal.json<br>TC-046227 → TD-TC-046227.step1.purchase.json, TD-TC-046227.step2.timeout-reversal.json<br>TC-046231 → TD-TC-046231.step1.purchase.json, TD-TC-046231.step2.reversal.json<br>TC-046232 → TD-TC-046232.step1.purchase.json, TD-TC-046232.step2.timeout-reversal.json<br>TC-046233 → TD-TC-046233.step1.purchase.json, TD-TC-046233.step2.timeout-reversal.json, TD-TC-046233.step3.timeout-reversal.json<br>TC-046234 → TD-TC-046234.step1.purchase.json, TD-TC-046234.step2.timeout-reversal.json<br>TC-046235 → TD-TC-046235.step1.purchase.json, TD-TC-046235.step2.timeout-reversal.json<br>TC-046236 → TD-TC-046236.step1.purchase.json, TD-TC-046236.step2.timeout-reversal.json<br>TC-046237 → TD-TC-046237.step1.purchase.json, TD-TC-046237.step2.timeout-reversal.json, TD-TC-046237.step3.timeout-reversal.json, TD-TC-046237.step4.timeout-reversal.json<br>TC-046238 → TD-TC-046238.step1.purchase.json, TD-TC-046238.step2.reversal.json, TD-TC-046238.step3.totals.json<br>TC-046315 → TD-TC-046315.step1.return.json, TD-TC-046315.step2.void-return.json<br>TC-046316 → TD-TC-046316.step1.return.json, TD-TC-046316.step2.void-return.json<br>TC-046317 → TD-TC-046317.step1.return.json, TD-TC-046317.step2.void-return.json<br>TC-046318 → TD-TC-046318.step1.return.json, TD-TC-046318.step2.void-return.json, TD-TC-046318.step3.void-return.json<br>TC-046319 → TD-TC-046319.step1.return.json, TD-TC-046319.step2.void-return.json, TD-TC-046319.step3.totals.json<br>TC-046323 → TD-TC-046323.step1.return.json, TD-TC-046323.step2.void-return.json<br>TC-046324 → TD-TC-046324.step1.return.json, TD-TC-046324.step2.void-return.json<br>TC-046325 → TD-TC-046325.step1.return.json, TD-TC-046325.step2.void-return.json<br>TC-046326 → TD-TC-046326.step1.return.json, TD-TC-046326.step2.void-return.json, TD-TC-046326.step3.void-return.json<br>TC-046327 → TD-TC-046327.step1.return.json, TD-TC-046327.step2.void-return.json, TD-TC-046327.step3.totals.json<br>TC-046331 → TD-TC-046331.step1.return.json, TD-TC-046331.step2.void-return.json<br>TC-046332 → TD-TC-046332.step1.return.json, TD-TC-046332.step2.void-return.json<br>TC-046333 → TD-TC-046333.step1.return.json, TD-TC-046333.step2.void-return.json<br>TC-046334 → TD-TC-046334.step1.return.json, TD-TC-046334.step2.void-return.json, TD-TC-046334.step3.void-return.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046390 → TD-TC-046390.step1.purchase.json, TD-TC-046390.step2.reversal.json, TD-TC-046390.step3.reversal.json<br>TC-046392 → TD-TC-046392.step1.purchase.json, TD-TC-046392.step2.reversal.json, TD-TC-046392.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-046158.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1232' (December 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3212'; the file repeats '1232', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a format-valid YYMM expiry (3212)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046158** (BR83_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046158.step1.purchase.json`, `TD-TC-046158.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046158.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560891103419779`**<br>• **Card Discretionary Block Data** = **`1232`**<br>• **Encrypted PIN Block Data** = **`D99C19FBFB2CA6BAE86053CABA665982A948`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`461581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046158.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560891103419779`**<br>• **Card Discretionary Block Data** = **`1232`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ZIQOA8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-046158.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1232' (December 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3212'; the file repeats '1232', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `1232` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3212` - the expiry as YYMM (the original's MMYY `1232` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** a format-valid YYMM expiry (3212)<br><br>**Check by hand:** step 2, [TD-TC-046158.step2.reversal.json line 15](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046158.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-046014 → TD-TC-046014.step1.purchase.json, TD-TC-046014.step2.reversal.json<br>TC-046015 → TD-TC-046015.step1.purchase.json, TD-TC-046015.step2.timeout-reversal.json<br>TC-046016 → TD-TC-046016.step1.purchase.json, TD-TC-046016.step2.timeout-reversal.json<br>TC-046023 → TD-TC-046023.step1.purchase.json, TD-TC-046023.step2.timeout-reversal.json, TD-TC-046023.step3.timeout-reversal.json<br>TC-046024 → TD-TC-046024.step1.purchase.json, TD-TC-046024.step2.timeout-reversal.json<br>TC-046050 → TD-TC-046050.step1.purchase.json, TD-TC-046050.step2.reversal.json<br>TC-046051 → TD-TC-046051.step1.purchase.json, TD-TC-046051.step2.reversal.json<br>TC-046052 → TD-TC-046052.step1.purchase.json, TD-TC-046052.step2.timeout-reversal.json<br>TC-046053 → TD-TC-046053.step1.purchase.json, TD-TC-046053.step2.timeout-reversal.json<br>TC-046061 → TD-TC-046061.step1.purchase.json, TD-TC-046061.step2.timeout-reversal.json, TD-TC-046061.step3.timeout-reversal.json<br>TC-046062 → TD-TC-046062.step1.purchase.json, TD-TC-046062.step2.timeout-reversal.json<br>TC-046086 → TD-TC-046086.step1.purchase.json, TD-TC-046086.step2.reversal.json<br>TC-046087 → TD-TC-046087.step1.purchase.json, TD-TC-046087.step2.reversal.json<br>TC-046088 → TD-TC-046088.step1.purchase.json, TD-TC-046088.step2.timeout-reversal.json<br>TC-046089 → TD-TC-046089.step1.purchase.json, TD-TC-046089.step2.timeout-reversal.json<br>TC-046096 → TD-TC-046096.step1.purchase.json, TD-TC-046096.step2.timeout-reversal.json, TD-TC-046096.step3.timeout-reversal.json<br>TC-046097 → TD-TC-046097.step1.purchase.json, TD-TC-046097.step2.timeout-reversal.json<br>TC-046111 → TD-TC-046111.json<br>TC-046125 → TD-TC-046125.step1.purchase.json, TD-TC-046125.step2.reversal.json<br>TC-046126 → TD-TC-046126.step1.purchase.json, TD-TC-046126.step2.reversal.json<br>TC-046127 → TD-TC-046127.step1.purchase.json, TD-TC-046127.step2.timeout-reversal.json<br>TC-046128 → TD-TC-046128.step1.purchase.json, TD-TC-046128.step2.timeout-reversal.json<br>TC-046135 → TD-TC-046135.step1.purchase.json, TD-TC-046135.step2.timeout-reversal.json, TD-TC-046135.step3.timeout-reversal.json<br>TC-046136 → TD-TC-046136.step1.purchase.json, TD-TC-046136.step2.timeout-reversal.json<br>TC-046158 → TD-TC-046158.step1.purchase.json, TD-TC-046158.step2.reversal.json<br>TC-046159 → TD-TC-046159.step1.purchase.json, TD-TC-046159.step2.reversal.json<br>TC-046160 → TD-TC-046160.step1.purchase.json, TD-TC-046160.step2.timeout-reversal.json<br>TC-046161 → TD-TC-046161.step1.purchase.json, TD-TC-046161.step2.timeout-reversal.json<br>TC-046168 → TD-TC-046168.step1.purchase.json, TD-TC-046168.step2.timeout-reversal.json, TD-TC-046168.step3.timeout-reversal.json<br>TC-046169 → TD-TC-046169.step1.purchase.json, TD-TC-046169.step2.timeout-reversal.json<br>TC-046191 → TD-TC-046191.step1.purchase.json, TD-TC-046191.step2.reversal.json<br>TC-046192 → TD-TC-046192.step1.purchase.json, TD-TC-046192.step2.reversal.json<br>TC-046193 → TD-TC-046193.step1.purchase.json, TD-TC-046193.step2.timeout-reversal.json<br>TC-046194 → TD-TC-046194.step1.purchase.json, TD-TC-046194.step2.timeout-reversal.json<br>TC-046201 → TD-TC-046201.step1.purchase.json, TD-TC-046201.step2.timeout-reversal.json, TD-TC-046201.step3.timeout-reversal.json<br>TC-046202 → TD-TC-046202.step1.purchase.json, TD-TC-046202.step2.timeout-reversal.json<br>TC-046224 → TD-TC-046224.step1.purchase.json, TD-TC-046224.step2.reversal.json<br>TC-046225 → TD-TC-046225.step1.purchase.json, TD-TC-046225.step2.reversal.json<br>TC-046226 → TD-TC-046226.step1.purchase.json, TD-TC-046226.step2.timeout-reversal.json<br>TC-046227 → TD-TC-046227.step1.purchase.json, TD-TC-046227.step2.timeout-reversal.json<br>TC-046233 → TD-TC-046233.step1.purchase.json, TD-TC-046233.step2.timeout-reversal.json, TD-TC-046233.step3.timeout-reversal.json<br>TC-046234 → TD-TC-046234.step1.purchase.json, TD-TC-046234.step2.timeout-reversal.json<br>TC-046257 → TD-TC-046257.step1.purchase.json, TD-TC-046257.step2.reversal.json<br>TC-046258 → TD-TC-046258.step1.purchase.json, TD-TC-046258.step2.reversal.json<br>TC-046259 → TD-TC-046259.step1.purchase.json, TD-TC-046259.step2.timeout-reversal.json<br>TC-046260 → TD-TC-046260.step1.purchase.json, TD-TC-046260.step2.timeout-reversal.json<br>TC-046267 → TD-TC-046267.step1.purchase.json, TD-TC-046267.step2.timeout-reversal.json, TD-TC-046267.step3.timeout-reversal.json<br>TC-046268 → TD-TC-046268.step1.purchase.json, TD-TC-046268.step2.timeout-reversal.json<br>TC-046280 → TD-TC-046280.step1.return.json, TD-TC-046280.step2.void-return.json<br>TC-046281 → TD-TC-046281.step1.return.json, TD-TC-046281.step2.void-return.json<br>TC-046283 → TD-TC-046283.step1.return.json, TD-TC-046283.step2.void-return.json, TD-TC-046283.step3.void-return.json<br>TC-046289 → TD-TC-046289.step1.return.json, TD-TC-046289.step2.void-return.json<br>TC-046290 → TD-TC-046290.step1.return.json, TD-TC-046290.step2.void-return.json<br>TC-046292 → TD-TC-046292.step1.return.json, TD-TC-046292.step2.void-return.json, TD-TC-046292.step3.void-return.json<br>TC-046299 → TD-TC-046299.step1.return.json, TD-TC-046299.step2.void-return.json<br>TC-046300 → TD-TC-046300.step1.return.json, TD-TC-046300.step2.void-return.json<br>TC-046302 → TD-TC-046302.step1.return.json, TD-TC-046302.step2.void-return.json, TD-TC-046302.step3.void-return.json<br>TC-046307 → TD-TC-046307.step1.return.json, TD-TC-046307.step2.void-return.json<br>TC-046308 → TD-TC-046308.step1.return.json, TD-TC-046308.step2.void-return.json<br>TC-046310 → TD-TC-046310.step1.return.json, TD-TC-046310.step2.void-return.json, TD-TC-046310.step3.void-return.json<br>TC-046315 → TD-TC-046315.step1.return.json, TD-TC-046315.step2.void-return.json<br>TC-046316 → TD-TC-046316.step1.return.json, TD-TC-046316.step2.void-return.json<br>TC-046318 → TD-TC-046318.step1.return.json, TD-TC-046318.step2.void-return.json, TD-TC-046318.step3.void-return.json<br>TC-046323 → TD-TC-046323.step1.return.json, TD-TC-046323.step2.void-return.json<br>TC-046324 → TD-TC-046324.step1.return.json, TD-TC-046324.step2.void-return.json<br>TC-046326 → TD-TC-046326.step1.return.json, TD-TC-046326.step2.void-return.json, TD-TC-046326.step3.void-return.json<br>TC-046331 → TD-TC-046331.step1.return.json, TD-TC-046331.step2.void-return.json<br>TC-046332 → TD-TC-046332.step1.return.json, TD-TC-046332.step2.void-return.json<br>TC-046334 → TD-TC-046334.step1.return.json, TD-TC-046334.step2.void-return.json, TD-TC-046334.step3.void-return.json<br>TC-046339 → TD-TC-046339.step1.return.json, TD-TC-046339.step2.void-return.json<br>TC-046340 → TD-TC-046340.step1.return.json, TD-TC-046340.step2.void-return.json<br>TC-046342 → TD-TC-046342.step1.return.json, TD-TC-046342.step2.void-return.json, TD-TC-046342.step3.void-return.json<br>TC-046380 → TD-TC-046380.step1.purchase.json, TD-TC-046380.step2.reversal.json, TD-TC-046380.step3.reversal.json<br>TC-046383 → TD-TC-046383.step1.purchase.json, TD-TC-046383.step2.reversal.json, TD-TC-046383.step3.reversal.json<br>TC-046386 → TD-TC-046386.step1.purchase.json, TD-TC-046386.step2.reversal.json, TD-TC-046386.step3.reversal.json<br>TC-046388 → TD-TC-046388.step1.purchase.json, TD-TC-046388.step2.reversal.json, TD-TC-046388.step3.reversal.json<br>TC-046390 → TD-TC-046390.step1.purchase.json, TD-TC-046390.step2.reversal.json, TD-TC-046390.step3.reversal.json<br>TC-046392 → TD-TC-046392.step1.purchase.json, TD-TC-046392.step2.reversal.json, TD-TC-046392.step3.reversal.json<br>TC-046394 → TD-TC-046394.step1.purchase.json, TD-TC-046394.step2.reversal.json, TD-TC-046394.step3.reversal.json<br>TC-046409 → TD-TC-046409.json<br>TC-046410 → TD-TC-046410.json<br>TC-046411 → TD-TC-046411.json<br>TC-046412 → TD-TC-046412.json<br>TC-046413 → TD-TC-046413.json<br>TC-046414 → TD-TC-046414.json<br>TC-046415 → TD-TC-046415.json<br>TC-046420 → TD-TC-046420.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046013.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046014** (BR83_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046014.step1.purchase.json`, `TD-TC-046014.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046014.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5565659762253994`**<br>• **Card Discretionary Block Data** = **`27122012767856567410`**<br>• **Encrypted PIN Block Data** = **`C9741D46757E9F66B572F8B25461E4564575`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-046014.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565659762253994`**<br>• **Card Discretionary Block Data** = **`2712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460141`**<br>• **Approval Number** = **`KVY3RY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046014.step1.purchase.json line 10](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046014.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-046224 → TD-TC-046224.step1.purchase.json, TD-TC-046224.step2.reversal.json<br>TC-046225 → TD-TC-046225.step1.purchase.json, TD-TC-046225.step2.reversal.json<br>TC-046226 → TD-TC-046226.step1.purchase.json, TD-TC-046226.step2.timeout-reversal.json<br>TC-046227 → TD-TC-046227.step1.purchase.json, TD-TC-046227.step2.timeout-reversal.json<br>TC-046233 → TD-TC-046233.step1.purchase.json, TD-TC-046233.step2.timeout-reversal.json, TD-TC-046233.step3.timeout-reversal.json<br>TC-046234 → TD-TC-046234.step1.purchase.json, TD-TC-046234.step2.timeout-reversal.json<br>TC-046331 → TD-TC-046331.step1.return.json, TD-TC-046331.step2.void-return.json<br>TC-046332 → TD-TC-046332.step1.return.json, TD-TC-046332.step2.void-return.json<br>TC-046334 → TD-TC-046334.step1.return.json, TD-TC-046334.step2.void-return.json, TD-TC-046334.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046224** (BR83_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046224.step1.purchase.json`, `TD-TC-046224.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046224.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533024884343604`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Encrypted PIN Block Data** = **`EF4ABF420E38560B6EF5F0FC50CDAB5292F0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`462241`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-046224.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533024884343604`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`4V1F7A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-046224.step1.purchase.json line 27](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046224.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-046293 → TD-TC-046293.step1.return.json, TD-TC-046293.step2.void-return.json, TD-TC-046293.step3.totals.json<br>TC-046303 → TD-TC-046303.step1.return.json, TD-TC-046303.step2.void-return.json, TD-TC-046303.step3.totals.json<br>TC-046311 → TD-TC-046311.step1.return.json, TD-TC-046311.step2.void-return.json, TD-TC-046311.step3.totals.json<br>TC-046319 → TD-TC-046319.step1.return.json, TD-TC-046319.step2.void-return.json, TD-TC-046319.step3.totals.json<br>TC-046327 → TD-TC-046327.step1.return.json, TD-TC-046327.step2.void-return.json, TD-TC-046327.step3.totals.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046343 → TD-TC-046343.step1.return.json, TD-TC-046343.step2.void-return.json, TD-TC-046343.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046284.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046293** (BR83_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-046293.step1.return.json`, `TD-TC-046293.step2.void-return.json`, `TD-TC-046293.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046293.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5533555409286661`**<br>• **Card Discretionary Block Data** = **`27092015083099052210`**<br>• **Encrypted PIN Block Data** = **`F5F9825AB89CE60B2D5A769F586AA05EA6BA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`462931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-046293.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5533555409286661`**<br>• **Card Discretionary Block Data** = **`2709`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`462931`**<br>• **Approval Number** = **`Q1UX8Y`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-046293.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ATBY15BK`**<br>• **Software Version** = **`K3KOZ429`**<br>• **Firmware Version** = **`ZQJX35PU`**<br>• **Sequence Number** = **`462932`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-046293.step3.totals.json line 5](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046293.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-046002 → TD-TC-046002.json<br>TC-046003 → TD-TC-046003.json<br>TC-046004 → TD-TC-046004.json<br>TC-046005 → TD-TC-046005.json<br>TC-046006 → TD-TC-046006.json<br>TC-046007 → TD-TC-046007.json<br>TC-046008 → TD-TC-046008.json<br>TC-046009 → TD-TC-046009.json<br>TC-046010 → TD-TC-046010.json<br>TC-046011 → TD-TC-046011.json<br>TC-046012 → TD-TC-046012.json<br>TC-046017 → TD-TC-046017.json<br>TC-046018 → TD-TC-046018.json<br>TC-046019 → TD-TC-046019.json<br>TC-046020 → TD-TC-046020.json<br>TC-046021 → TD-TC-046021.step1.purchase.json, TD-TC-046021.step2.reversal.json<br>TC-046022 → TD-TC-046022.step1.purchase.json, TD-TC-046022.step2.timeout-reversal.json<br>TC-046025 → TD-TC-046025.step1.purchase.json, TD-TC-046025.step2.timeout-reversal.json<br>TC-046026 → TD-TC-046026.step1.purchase.json, TD-TC-046026.step2.timeout-reversal.json<br>TC-046027 → TD-TC-046027.step1.purchase.json, TD-TC-046027.step2.timeout-reversal.json, TD-TC-046027.step3.timeout-reversal.json, TD-TC-046027.step4.timeout-reversal.json<br>TC-046028 → TD-TC-046028.step1.purchase.json, TD-TC-046028.step2.reversal.json, TD-TC-046028.step3.totals.json<br>TC-046029 → TD-TC-046029.step1.purchase.json, TD-TC-046029.step2.totals.json<br>TC-046030 → TD-TC-046030.json<br>TC-046031 → TD-TC-046031.json<br>TC-046032 → TD-TC-046032.json<br>TC-046033 → TD-TC-046033.json<br>TC-046034 → TD-TC-046034.json<br>TC-046035 → TD-TC-046035.json<br>TC-046037 → TD-TC-046037.json<br>TC-046038 → TD-TC-046038.json<br>TC-046039 → TD-TC-046039.json<br>TC-046040 → TD-TC-046040.json<br>TC-046041 → TD-TC-046041.json<br>TC-046042 → TD-TC-046042.json<br>TC-046043 → TD-TC-046043.json<br>TC-046044 → TD-TC-046044.json<br>TC-046045 → TD-TC-046045.json<br>TC-046046 → TD-TC-046046.json<br>TC-046047 → TD-TC-046047.json<br>TC-046048 → TD-TC-046048.json<br>TC-046049 → TD-TC-046049.json<br>TC-046054 → TD-TC-046054.json<br>TC-046055 → TD-TC-046055.json<br>TC-046056 → TD-TC-046056.json<br>TC-046057 → TD-TC-046057.json<br>TC-046058 → TD-TC-046058.json<br>TC-046059 → TD-TC-046059.step1.purchase.json, TD-TC-046059.step2.reversal.json<br>TC-046060 → TD-TC-046060.step1.purchase.json, TD-TC-046060.step2.timeout-reversal.json<br>TC-046063 → TD-TC-046063.step1.purchase.json, TD-TC-046063.step2.timeout-reversal.json<br>TC-046064 → TD-TC-046064.step1.purchase.json, TD-TC-046064.step2.timeout-reversal.json<br>TC-046065 → TD-TC-046065.step1.purchase.json, TD-TC-046065.step2.timeout-reversal.json, TD-TC-046065.step3.timeout-reversal.json, TD-TC-046065.step4.timeout-reversal.json<br>TC-046066 → TD-TC-046066.step1.purchase.json, TD-TC-046066.step2.reversal.json, TD-TC-046066.step3.totals.json<br>TC-046067 → TD-TC-046067.step1.purchase.json, TD-TC-046067.step2.totals.json<br>TC-046068 → TD-TC-046068.json<br>TC-046069 → TD-TC-046069.json<br>TC-046070 → TD-TC-046070.json<br>TC-046071 → TD-TC-046071.json<br>TC-046073 → TD-TC-046073.json<br>TC-046074 → TD-TC-046074.step1.purchase.json, TD-TC-046074.step2.reversal.json<br>TC-046075 → TD-TC-046075.json<br>TC-046077 → TD-TC-046077.json<br>TC-046078 → TD-TC-046078.json<br>TC-046079 → TD-TC-046079.json<br>TC-046080 → TD-TC-046080.json<br>TC-046082 → TD-TC-046082.json<br>TC-046083 → TD-TC-046083.json<br>TC-046084 → TD-TC-046084.json<br>TC-046085 → TD-TC-046085.json<br>TC-046090 → TD-TC-046090.json<br>TC-046092 → TD-TC-046092.json<br>TC-046093 → TD-TC-046093.json<br>TC-046094 → TD-TC-046094.step1.purchase.json, TD-TC-046094.step2.reversal.json<br>TC-046095 → TD-TC-046095.step1.purchase.json, TD-TC-046095.step2.timeout-reversal.json<br>TC-046098 → TD-TC-046098.step1.purchase.json, TD-TC-046098.step2.timeout-reversal.json<br>TC-046099 → TD-TC-046099.step1.purchase.json, TD-TC-046099.step2.timeout-reversal.json<br>TC-046100 → TD-TC-046100.step1.purchase.json, TD-TC-046100.step2.timeout-reversal.json, TD-TC-046100.step3.timeout-reversal.json, TD-TC-046100.step4.timeout-reversal.json<br>TC-046101 → TD-TC-046101.step1.purchase.json, TD-TC-046101.step2.reversal.json, TD-TC-046101.step3.totals.json<br>TC-046102 → TD-TC-046102.step1.purchase.json, TD-TC-046102.step2.totals.json<br>TC-046104 → TD-TC-046104.json<br>TC-046105 → TD-TC-046105.json<br>TC-046108 → TD-TC-046108.json<br>TC-046109 → TD-TC-046109.json<br>TC-046110 → TD-TC-046110.json<br>TC-046112 → TD-TC-046112.json<br>TC-046113 → TD-TC-046113.json<br>TC-046114 → TD-TC-046114.json<br>TC-046116 → TD-TC-046116.json<br>TC-046117 → TD-TC-046117.json<br>TC-046118 → TD-TC-046118.json<br>TC-046119 → TD-TC-046119.json<br>TC-046121 → TD-TC-046121.json<br>TC-046122 → TD-TC-046122.json<br>TC-046123 → TD-TC-046123.json<br>TC-046124 → TD-TC-046124.json<br>TC-046129 → TD-TC-046129.json<br>TC-046131 → TD-TC-046131.json<br>TC-046132 → TD-TC-046132.json<br>TC-046133 → TD-TC-046133.step1.purchase.json, TD-TC-046133.step2.reversal.json<br>TC-046134 → TD-TC-046134.step1.purchase.json, TD-TC-046134.step2.timeout-reversal.json<br>TC-046137 → TD-TC-046137.step1.purchase.json, TD-TC-046137.step2.timeout-reversal.json<br>TC-046138 → TD-TC-046138.step1.purchase.json, TD-TC-046138.step2.timeout-reversal.json<br>TC-046139 → TD-TC-046139.step1.purchase.json, TD-TC-046139.step2.timeout-reversal.json, TD-TC-046139.step3.timeout-reversal.json, TD-TC-046139.step4.timeout-reversal.json<br>TC-046140 → TD-TC-046140.step1.purchase.json, TD-TC-046140.step2.reversal.json, TD-TC-046140.step3.totals.json<br>TC-046141 → TD-TC-046141.step1.purchase.json, TD-TC-046141.step2.totals.json<br>TC-046143 → TD-TC-046143.json<br>TC-046144 → TD-TC-046144.json<br>TC-046147 → TD-TC-046147.json<br>TC-046149 → TD-TC-046149.json<br>TC-046150 → TD-TC-046150.json<br>TC-046151 → TD-TC-046151.json<br>TC-046152 → TD-TC-046152.json<br>TC-046154 → TD-TC-046154.json<br>TC-046155 → TD-TC-046155.json<br>TC-046156 → TD-TC-046156.json<br>TC-046157 → TD-TC-046157.json<br>TC-046162 → TD-TC-046162.json<br>TC-046164 → TD-TC-046164.json<br>TC-046165 → TD-TC-046165.json<br>TC-046166 → TD-TC-046166.step1.purchase.json, TD-TC-046166.step2.reversal.json<br>TC-046167 → TD-TC-046167.step1.purchase.json, TD-TC-046167.step2.timeout-reversal.json<br>TC-046170 → TD-TC-046170.step1.purchase.json, TD-TC-046170.step2.timeout-reversal.json<br>TC-046171 → TD-TC-046171.step1.purchase.json, TD-TC-046171.step2.timeout-reversal.json<br>TC-046172 → TD-TC-046172.step1.purchase.json, TD-TC-046172.step2.timeout-reversal.json, TD-TC-046172.step3.timeout-reversal.json, TD-TC-046172.step4.timeout-reversal.json<br>TC-046173 → TD-TC-046173.step1.purchase.json, TD-TC-046173.step2.reversal.json, TD-TC-046173.step3.totals.json<br>TC-046174 → TD-TC-046174.step1.purchase.json, TD-TC-046174.step2.totals.json<br>TC-046176 → TD-TC-046176.json<br>TC-046177 → TD-TC-046177.json<br>TC-046180 → TD-TC-046180.json<br>TC-046182 → TD-TC-046182.json<br>TC-046183 → TD-TC-046183.json<br>TC-046184 → TD-TC-046184.json<br>TC-046185 → TD-TC-046185.json<br>TC-046187 → TD-TC-046187.json<br>TC-046188 → TD-TC-046188.json<br>TC-046189 → TD-TC-046189.json<br>TC-046190 → TD-TC-046190.json<br>TC-046195 → TD-TC-046195.json<br>TC-046197 → TD-TC-046197.json<br>TC-046198 → TD-TC-046198.json<br>TC-046199 → TD-TC-046199.step1.purchase.json, TD-TC-046199.step2.reversal.json<br>TC-046200 → TD-TC-046200.step1.purchase.json, TD-TC-046200.step2.timeout-reversal.json<br>TC-046203 → TD-TC-046203.step1.purchase.json, TD-TC-046203.step2.timeout-reversal.json<br>TC-046204 → TD-TC-046204.step1.purchase.json, TD-TC-046204.step2.timeout-reversal.json<br>TC-046205 → TD-TC-046205.step1.purchase.json, TD-TC-046205.step2.timeout-reversal.json, TD-TC-046205.step3.timeout-reversal.json, TD-TC-046205.step4.timeout-reversal.json<br>TC-046206 → TD-TC-046206.step1.purchase.json, TD-TC-046206.step2.reversal.json, TD-TC-046206.step3.totals.json<br>TC-046207 → TD-TC-046207.step1.purchase.json, TD-TC-046207.step2.totals.json<br>TC-046209 → TD-TC-046209.json<br>TC-046210 → TD-TC-046210.json<br>TC-046213 → TD-TC-046213.json<br>TC-046215 → TD-TC-046215.json<br>TC-046216 → TD-TC-046216.json<br>TC-046217 → TD-TC-046217.json<br>TC-046218 → TD-TC-046218.json<br>TC-046220 → TD-TC-046220.json<br>TC-046221 → TD-TC-046221.json<br>TC-046222 → TD-TC-046222.json<br>TC-046223 → TD-TC-046223.json<br>TC-046228 → TD-TC-046228.json<br>TC-046229 → TD-TC-046229.json<br>TC-046230 → TD-TC-046230.json<br>TC-046231 → TD-TC-046231.step1.purchase.json, TD-TC-046231.step2.reversal.json<br>TC-046232 → TD-TC-046232.step1.purchase.json, TD-TC-046232.step2.timeout-reversal.json<br>TC-046235 → TD-TC-046235.step1.purchase.json, TD-TC-046235.step2.timeout-reversal.json<br>TC-046236 → TD-TC-046236.step1.purchase.json, TD-TC-046236.step2.timeout-reversal.json<br>TC-046237 → TD-TC-046237.step1.purchase.json, TD-TC-046237.step2.timeout-reversal.json, TD-TC-046237.step3.timeout-reversal.json, TD-TC-046237.step4.timeout-reversal.json<br>TC-046238 → TD-TC-046238.step1.purchase.json, TD-TC-046238.step2.reversal.json, TD-TC-046238.step3.totals.json<br>TC-046239 → TD-TC-046239.step1.purchase.json, TD-TC-046239.step2.totals.json<br>TC-046240 → TD-TC-046240.json<br>TC-046241 → TD-TC-046241.json<br>TC-046245 → TD-TC-046245.json<br>TC-046246 → TD-TC-046246.json<br>TC-046248 → TD-TC-046248.json<br>TC-046249 → TD-TC-046249.json<br>TC-046250 → TD-TC-046250.json<br>TC-046251 → TD-TC-046251.json<br>TC-046253 → TD-TC-046253.json<br>TC-046254 → TD-TC-046254.json<br>TC-046255 → TD-TC-046255.json<br>TC-046256 → TD-TC-046256.json<br>TC-046261 → TD-TC-046261.json<br>TC-046263 → TD-TC-046263.json<br>TC-046264 → TD-TC-046264.json<br>TC-046265 → TD-TC-046265.step1.purchase.json, TD-TC-046265.step2.reversal.json<br>TC-046266 → TD-TC-046266.step1.purchase.json, TD-TC-046266.step2.timeout-reversal.json<br>TC-046269 → TD-TC-046269.step1.purchase.json, TD-TC-046269.step2.timeout-reversal.json<br>TC-046270 → TD-TC-046270.step1.purchase.json, TD-TC-046270.step2.timeout-reversal.json<br>TC-046271 → TD-TC-046271.step1.purchase.json, TD-TC-046271.step2.timeout-reversal.json, TD-TC-046271.step3.timeout-reversal.json, TD-TC-046271.step4.timeout-reversal.json<br>TC-046272 → TD-TC-046272.step1.purchase.json, TD-TC-046272.step2.reversal.json, TD-TC-046272.step3.totals.json<br>TC-046273 → TD-TC-046273.step1.purchase.json, TD-TC-046273.step2.totals.json<br>TC-046275 → TD-TC-046275.json<br>TC-046276 → TD-TC-046276.json<br>TC-046279 → TD-TC-046279.json<br>TC-046282 → TD-TC-046282.step1.return.json, TD-TC-046282.step2.void-return.json<br>TC-046284 → TD-TC-046284.step1.return.json, TD-TC-046284.step2.void-return.json, TD-TC-046284.step3.totals.json<br>TC-046285 → TD-TC-046285.step1.return.json, TD-TC-046285.step2.totals.json<br>TC-046286 → TD-TC-046286.json<br>TC-046288 → TD-TC-046288.json<br>TC-046291 → TD-TC-046291.step1.return.json, TD-TC-046291.step2.void-return.json<br>TC-046293 → TD-TC-046293.step1.return.json, TD-TC-046293.step2.void-return.json, TD-TC-046293.step3.totals.json<br>TC-046294 → TD-TC-046294.step1.return.json, TD-TC-046294.step2.totals.json<br>TC-046295 → TD-TC-046295.json<br>TC-046297 → TD-TC-046297.step1.return.json, TD-TC-046297.step2.void-return.json<br>TC-046298 → TD-TC-046298.json<br>TC-046301 → TD-TC-046301.step1.return.json, TD-TC-046301.step2.void-return.json<br>TC-046303 → TD-TC-046303.step1.return.json, TD-TC-046303.step2.void-return.json, TD-TC-046303.step3.totals.json<br>TC-046304 → TD-TC-046304.step1.return.json, TD-TC-046304.step2.totals.json<br>TC-046306 → TD-TC-046306.json<br>TC-046309 → TD-TC-046309.step1.return.json, TD-TC-046309.step2.void-return.json<br>TC-046311 → TD-TC-046311.step1.return.json, TD-TC-046311.step2.void-return.json, TD-TC-046311.step3.totals.json<br>TC-046312 → TD-TC-046312.step1.return.json, TD-TC-046312.step2.totals.json<br>TC-046314 → TD-TC-046314.json<br>TC-046317 → TD-TC-046317.step1.return.json, TD-TC-046317.step2.void-return.json<br>TC-046319 → TD-TC-046319.step1.return.json, TD-TC-046319.step2.void-return.json, TD-TC-046319.step3.totals.json<br>TC-046320 → TD-TC-046320.step1.return.json, TD-TC-046320.step2.totals.json<br>TC-046322 → TD-TC-046322.json<br>TC-046325 → TD-TC-046325.step1.return.json, TD-TC-046325.step2.void-return.json<br>TC-046327 → TD-TC-046327.step1.return.json, TD-TC-046327.step2.void-return.json, TD-TC-046327.step3.totals.json<br>TC-046328 → TD-TC-046328.step1.return.json, TD-TC-046328.step2.totals.json<br>TC-046330 → TD-TC-046330.json<br>TC-046333 → TD-TC-046333.step1.return.json, TD-TC-046333.step2.void-return.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046336 → TD-TC-046336.step1.return.json, TD-TC-046336.step2.totals.json<br>TC-046338 → TD-TC-046338.json<br>TC-046341 → TD-TC-046341.step1.return.json, TD-TC-046341.step2.void-return.json<br>TC-046343 → TD-TC-046343.step1.return.json, TD-TC-046343.step2.void-return.json, TD-TC-046343.step3.totals.json<br>TC-046344 → TD-TC-046344.step1.return.json, TD-TC-046344.step2.totals.json<br>TC-046346 → TD-TC-046346.json<br>TC-046347 → TD-TC-046347.step1.balance-inquiry.json, TD-TC-046347.step2.totals.json<br>TC-046348 → TD-TC-046348.json<br>TC-046350 → TD-TC-046350.json<br>TC-046351 → TD-TC-046351.step1.balance-inquiry.json, TD-TC-046351.step2.totals.json<br>TC-046352 → TD-TC-046352.json<br>TC-046354 → TD-TC-046354.json<br>TC-046355 → TD-TC-046355.step1.balance-inquiry.json, TD-TC-046355.step2.totals.json<br>TC-046357 → TD-TC-046357.json<br>TC-046358 → TD-TC-046358.step1.balance-inquiry.json, TD-TC-046358.step2.totals.json<br>TC-046360 → TD-TC-046360.json<br>TC-046361 → TD-TC-046361.step1.balance-inquiry.json, TD-TC-046361.step2.totals.json<br>TC-046363 → TD-TC-046363.json<br>TC-046364 → TD-TC-046364.step1.balance-inquiry.json, TD-TC-046364.step2.totals.json<br>TC-046366 → TD-TC-046366.json<br>TC-046367 → TD-TC-046367.step1.balance-inquiry.json, TD-TC-046367.step2.totals.json<br>TC-046369 → TD-TC-046369.json<br>TC-046370 → TD-TC-046370.step1.balance-inquiry.json, TD-TC-046370.step2.totals.json<br>TC-046372 → TD-TC-046372.json<br>TC-046373 → TD-TC-046373.json<br>TC-046374 → TD-TC-046374.json<br>TC-046375 → TD-TC-046375.json<br>TC-046376 → TD-TC-046376.json<br>TC-046377 → TD-TC-046377.json<br>TC-046378 → TD-TC-046378.json<br>TC-046379 → TD-TC-046379.json<br>TC-046381 → TD-TC-046381.json<br>TC-046382 → TD-TC-046382.json<br>TC-046384 → TD-TC-046384.json<br>TC-046385 → TD-TC-046385.json<br>TC-046387 → TD-TC-046387.json<br>TC-046389 → TD-TC-046389.json<br>TC-046391 → TD-TC-046391.json<br>TC-046393 → TD-TC-046393.json<br>TC-046395 → TD-TC-046395.json<br>TC-046396 → TD-TC-046396.json<br>TC-046397 → TD-TC-046397.json<br>TC-046398 → TD-TC-046398.json<br>TC-046399 → TD-TC-046399.json<br>TC-046400 → TD-TC-046400.json<br>TC-046401 → TD-TC-046401.json<br>TC-046402 → TD-TC-046402.json<br>TC-046403 → TD-TC-046403.json<br>TC-046404 → TD-TC-046404.json<br>TC-046405 → TD-TC-046405.json<br>TC-046406 → TD-TC-046406.json<br>TC-046407 → TD-TC-046407.json<br>TC-046408 → TD-TC-046408.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046001.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046002** (BR83_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046002.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5567760741595949`**<br>• **Card Discretionary Block Data** = **`29102016084177902510`**<br>• **Encrypted PIN Block Data** = **`C95974233FB3AAD25CF38375EC7AE746068C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046002.json line 10](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046002.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-046029 → TD-TC-046029.step1.purchase.json, TD-TC-046029.step2.totals.json<br>TC-046067 → TD-TC-046067.step1.purchase.json, TD-TC-046067.step2.totals.json<br>TC-046102 → TD-TC-046102.step1.purchase.json, TD-TC-046102.step2.totals.json<br>TC-046141 → TD-TC-046141.step1.purchase.json, TD-TC-046141.step2.totals.json<br>TC-046174 → TD-TC-046174.step1.purchase.json, TD-TC-046174.step2.totals.json<br>TC-046207 → TD-TC-046207.step1.purchase.json, TD-TC-046207.step2.totals.json<br>TC-046239 → TD-TC-046239.step1.purchase.json, TD-TC-046239.step2.totals.json<br>TC-046273 → TD-TC-046273.step1.purchase.json, TD-TC-046273.step2.totals.json<br>TC-046284 → TD-TC-046284.step1.return.json, TD-TC-046284.step2.void-return.json, TD-TC-046284.step3.totals.json<br>TC-046285 → TD-TC-046285.step1.return.json, TD-TC-046285.step2.totals.json<br>TC-046293 → TD-TC-046293.step1.return.json, TD-TC-046293.step2.void-return.json, TD-TC-046293.step3.totals.json<br>TC-046294 → TD-TC-046294.step1.return.json, TD-TC-046294.step2.totals.json<br>TC-046303 → TD-TC-046303.step1.return.json, TD-TC-046303.step2.void-return.json, TD-TC-046303.step3.totals.json<br>TC-046304 → TD-TC-046304.step1.return.json, TD-TC-046304.step2.totals.json<br>TC-046311 → TD-TC-046311.step1.return.json, TD-TC-046311.step2.void-return.json, TD-TC-046311.step3.totals.json<br>TC-046312 → TD-TC-046312.step1.return.json, TD-TC-046312.step2.totals.json<br>TC-046319 → TD-TC-046319.step1.return.json, TD-TC-046319.step2.void-return.json, TD-TC-046319.step3.totals.json<br>TC-046320 → TD-TC-046320.step1.return.json, TD-TC-046320.step2.totals.json<br>TC-046327 → TD-TC-046327.step1.return.json, TD-TC-046327.step2.void-return.json, TD-TC-046327.step3.totals.json<br>TC-046328 → TD-TC-046328.step1.return.json, TD-TC-046328.step2.totals.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046336 → TD-TC-046336.step1.return.json, TD-TC-046336.step2.totals.json<br>TC-046343 → TD-TC-046343.step1.return.json, TD-TC-046343.step2.void-return.json, TD-TC-046343.step3.totals.json<br>TC-046344 → TD-TC-046344.step1.return.json, TD-TC-046344.step2.totals.json<br>TC-046347 → TD-TC-046347.step1.balance-inquiry.json, TD-TC-046347.step2.totals.json<br>TC-046351 → TD-TC-046351.step1.balance-inquiry.json, TD-TC-046351.step2.totals.json<br>TC-046355 → TD-TC-046355.step1.balance-inquiry.json, TD-TC-046355.step2.totals.json<br>TC-046358 → TD-TC-046358.step1.balance-inquiry.json, TD-TC-046358.step2.totals.json<br>TC-046361 → TD-TC-046361.step1.balance-inquiry.json, TD-TC-046361.step2.totals.json<br>TC-046364 → TD-TC-046364.step1.balance-inquiry.json, TD-TC-046364.step2.totals.json<br>TC-046367 → TD-TC-046367.step1.balance-inquiry.json, TD-TC-046367.step2.totals.json<br>TC-046370 → TD-TC-046370.step1.balance-inquiry.json, TD-TC-046370.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046029** (BR83_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-046029.step1.purchase.json`, `TD-TC-046029.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046029.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560847206932274`**<br>• **Card Discretionary Block Data** = **`32032012492991985810`**<br>• **Encrypted PIN Block Data** = **`9FBE392F04E1D61552D86D4DAE8EDD92056C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-046029.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`AAZLO1CE`**<br>• **Software Version** = **`G4B6HBDJ`**<br>• **Firmware Version** = **`NCBE4NRL`**<br>• **Sequence Number** = **`460292`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-046029.step2.totals.json line 20](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046029.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-046213 → TD-TC-046213.json<br>TC-046215 → TD-TC-046215.json<br>TC-046216 → TD-TC-046216.json<br>TC-046217 → TD-TC-046217.json<br>TC-046218 → TD-TC-046218.json<br>TC-046220 → TD-TC-046220.json<br>TC-046221 → TD-TC-046221.json<br>TC-046222 → TD-TC-046222.json<br>TC-046223 → TD-TC-046223.json<br>TC-046228 → TD-TC-046228.json<br>TC-046229 → TD-TC-046229.json<br>TC-046230 → TD-TC-046230.json<br>TC-046231 → TD-TC-046231.step1.purchase.json, TD-TC-046231.step2.reversal.json<br>TC-046232 → TD-TC-046232.step1.purchase.json, TD-TC-046232.step2.timeout-reversal.json<br>TC-046235 → TD-TC-046235.step1.purchase.json, TD-TC-046235.step2.timeout-reversal.json<br>TC-046236 → TD-TC-046236.step1.purchase.json, TD-TC-046236.step2.timeout-reversal.json<br>TC-046237 → TD-TC-046237.step1.purchase.json, TD-TC-046237.step2.timeout-reversal.json, TD-TC-046237.step3.timeout-reversal.json, TD-TC-046237.step4.timeout-reversal.json<br>TC-046238 → TD-TC-046238.step1.purchase.json, TD-TC-046238.step2.reversal.json, TD-TC-046238.step3.totals.json<br>TC-046239 → TD-TC-046239.step1.purchase.json, TD-TC-046239.step2.totals.json<br>TC-046240 → TD-TC-046240.json<br>TC-046241 → TD-TC-046241.json<br>TC-046245 → TD-TC-046245.json<br>TC-046330 → TD-TC-046330.json<br>TC-046333 → TD-TC-046333.step1.return.json, TD-TC-046333.step2.void-return.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046336 → TD-TC-046336.step1.return.json, TD-TC-046336.step2.totals.json<br>TC-046366 → TD-TC-046366.json<br>TC-046367 → TD-TC-046367.step1.balance-inquiry.json, TD-TC-046367.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532513987822010`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Encrypted PIN Block Data** = **`833343CEE5D647940E8F596DCE8C93A1EF52`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`462131`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-046213.json line 27](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046213.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-046112 → TD-TC-046112.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046112** (BR83_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-046112.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5560986391467272`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`461121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-046112.json line 23](<../../../../30_11_11_full_run/acs_direct_ebt/test_data/TD-TC-046112.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-046410 → TD-TC-046410.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046111.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046410** (BR83_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-046410.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568159325500830`**<br>• **Card Discretionary Block Data** = **`31072015947549762910`**<br>• **Encrypted PIN Block Data** = **`44494BFBCB20D92FE704DA386A8FA1A00349`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464101`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/acs_direct_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-046021 → TD-TC-046021.step1.purchase.json, TD-TC-046021.step2.reversal.json<br>TC-046022 → TD-TC-046022.step1.purchase.json, TD-TC-046022.step2.timeout-reversal.json<br>TC-046023 → TD-TC-046023.step1.purchase.json, TD-TC-046023.step2.timeout-reversal.json, TD-TC-046023.step3.timeout-reversal.json<br>TC-046025 → TD-TC-046025.step1.purchase.json, TD-TC-046025.step2.timeout-reversal.json<br>TC-046026 → TD-TC-046026.step1.purchase.json, TD-TC-046026.step2.timeout-reversal.json<br>TC-046027 → TD-TC-046027.step1.purchase.json, TD-TC-046027.step2.timeout-reversal.json, TD-TC-046027.step3.timeout-reversal.json, TD-TC-046027.step4.timeout-reversal.json<br>TC-046028 → TD-TC-046028.step1.purchase.json, TD-TC-046028.step2.reversal.json, TD-TC-046028.step3.totals.json<br>TC-046059 → TD-TC-046059.step1.purchase.json, TD-TC-046059.step2.reversal.json<br>TC-046060 → TD-TC-046060.step1.purchase.json, TD-TC-046060.step2.timeout-reversal.json<br>TC-046061 → TD-TC-046061.step1.purchase.json, TD-TC-046061.step2.timeout-reversal.json, TD-TC-046061.step3.timeout-reversal.json<br>TC-046063 → TD-TC-046063.step1.purchase.json, TD-TC-046063.step2.timeout-reversal.json<br>TC-046064 → TD-TC-046064.step1.purchase.json, TD-TC-046064.step2.timeout-reversal.json<br>TC-046065 → TD-TC-046065.step1.purchase.json, TD-TC-046065.step2.timeout-reversal.json, TD-TC-046065.step3.timeout-reversal.json, TD-TC-046065.step4.timeout-reversal.json<br>TC-046066 → TD-TC-046066.step1.purchase.json, TD-TC-046066.step2.reversal.json, TD-TC-046066.step3.totals.json<br>TC-046074 → TD-TC-046074.step1.purchase.json, TD-TC-046074.step2.reversal.json<br>TC-046094 → TD-TC-046094.step1.purchase.json, TD-TC-046094.step2.reversal.json<br>TC-046095 → TD-TC-046095.step1.purchase.json, TD-TC-046095.step2.timeout-reversal.json<br>TC-046096 → TD-TC-046096.step1.purchase.json, TD-TC-046096.step2.timeout-reversal.json, TD-TC-046096.step3.timeout-reversal.json<br>TC-046098 → TD-TC-046098.step1.purchase.json, TD-TC-046098.step2.timeout-reversal.json<br>TC-046099 → TD-TC-046099.step1.purchase.json, TD-TC-046099.step2.timeout-reversal.json<br>TC-046100 → TD-TC-046100.step1.purchase.json, TD-TC-046100.step2.timeout-reversal.json, TD-TC-046100.step3.timeout-reversal.json, TD-TC-046100.step4.timeout-reversal.json<br>TC-046101 → TD-TC-046101.step1.purchase.json, TD-TC-046101.step2.reversal.json, TD-TC-046101.step3.totals.json<br>TC-046113 → TD-TC-046113.json<br>TC-046133 → TD-TC-046133.step1.purchase.json, TD-TC-046133.step2.reversal.json<br>TC-046134 → TD-TC-046134.step1.purchase.json, TD-TC-046134.step2.timeout-reversal.json<br>TC-046135 → TD-TC-046135.step1.purchase.json, TD-TC-046135.step2.timeout-reversal.json, TD-TC-046135.step3.timeout-reversal.json<br>TC-046137 → TD-TC-046137.step1.purchase.json, TD-TC-046137.step2.timeout-reversal.json<br>TC-046138 → TD-TC-046138.step1.purchase.json, TD-TC-046138.step2.timeout-reversal.json<br>TC-046139 → TD-TC-046139.step1.purchase.json, TD-TC-046139.step2.timeout-reversal.json, TD-TC-046139.step3.timeout-reversal.json, TD-TC-046139.step4.timeout-reversal.json<br>TC-046140 → TD-TC-046140.step1.purchase.json, TD-TC-046140.step2.reversal.json, TD-TC-046140.step3.totals.json<br>TC-046166 → TD-TC-046166.step1.purchase.json, TD-TC-046166.step2.reversal.json<br>TC-046167 → TD-TC-046167.step1.purchase.json, TD-TC-046167.step2.timeout-reversal.json<br>TC-046168 → TD-TC-046168.step1.purchase.json, TD-TC-046168.step2.timeout-reversal.json, TD-TC-046168.step3.timeout-reversal.json<br>TC-046170 → TD-TC-046170.step1.purchase.json, TD-TC-046170.step2.timeout-reversal.json<br>TC-046171 → TD-TC-046171.step1.purchase.json, TD-TC-046171.step2.timeout-reversal.json<br>TC-046172 → TD-TC-046172.step1.purchase.json, TD-TC-046172.step2.timeout-reversal.json, TD-TC-046172.step3.timeout-reversal.json, TD-TC-046172.step4.timeout-reversal.json<br>TC-046173 → TD-TC-046173.step1.purchase.json, TD-TC-046173.step2.reversal.json, TD-TC-046173.step3.totals.json<br>TC-046199 → TD-TC-046199.step1.purchase.json, TD-TC-046199.step2.reversal.json<br>TC-046200 → TD-TC-046200.step1.purchase.json, TD-TC-046200.step2.timeout-reversal.json<br>TC-046201 → TD-TC-046201.step1.purchase.json, TD-TC-046201.step2.timeout-reversal.json, TD-TC-046201.step3.timeout-reversal.json<br>TC-046203 → TD-TC-046203.step1.purchase.json, TD-TC-046203.step2.timeout-reversal.json<br>TC-046204 → TD-TC-046204.step1.purchase.json, TD-TC-046204.step2.timeout-reversal.json<br>TC-046205 → TD-TC-046205.step1.purchase.json, TD-TC-046205.step2.timeout-reversal.json, TD-TC-046205.step3.timeout-reversal.json, TD-TC-046205.step4.timeout-reversal.json<br>TC-046206 → TD-TC-046206.step1.purchase.json, TD-TC-046206.step2.reversal.json, TD-TC-046206.step3.totals.json<br>TC-046231 → TD-TC-046231.step1.purchase.json, TD-TC-046231.step2.reversal.json<br>TC-046232 → TD-TC-046232.step1.purchase.json, TD-TC-046232.step2.timeout-reversal.json<br>TC-046233 → TD-TC-046233.step1.purchase.json, TD-TC-046233.step2.timeout-reversal.json, TD-TC-046233.step3.timeout-reversal.json<br>TC-046235 → TD-TC-046235.step1.purchase.json, TD-TC-046235.step2.timeout-reversal.json<br>TC-046236 → TD-TC-046236.step1.purchase.json, TD-TC-046236.step2.timeout-reversal.json<br>TC-046237 → TD-TC-046237.step1.purchase.json, TD-TC-046237.step2.timeout-reversal.json, TD-TC-046237.step3.timeout-reversal.json, TD-TC-046237.step4.timeout-reversal.json<br>TC-046238 → TD-TC-046238.step1.purchase.json, TD-TC-046238.step2.reversal.json, TD-TC-046238.step3.totals.json<br>TC-046265 → TD-TC-046265.step1.purchase.json, TD-TC-046265.step2.reversal.json<br>TC-046266 → TD-TC-046266.step1.purchase.json, TD-TC-046266.step2.timeout-reversal.json<br>TC-046267 → TD-TC-046267.step1.purchase.json, TD-TC-046267.step2.timeout-reversal.json, TD-TC-046267.step3.timeout-reversal.json<br>TC-046269 → TD-TC-046269.step1.purchase.json, TD-TC-046269.step2.timeout-reversal.json<br>TC-046270 → TD-TC-046270.step1.purchase.json, TD-TC-046270.step2.timeout-reversal.json<br>TC-046271 → TD-TC-046271.step1.purchase.json, TD-TC-046271.step2.timeout-reversal.json, TD-TC-046271.step3.timeout-reversal.json, TD-TC-046271.step4.timeout-reversal.json<br>TC-046272 → TD-TC-046272.step1.purchase.json, TD-TC-046272.step2.reversal.json, TD-TC-046272.step3.totals.json<br>TC-046279 → TD-TC-046279.json<br>TC-046280 → TD-TC-046280.step1.return.json, TD-TC-046280.step2.void-return.json<br>TC-046281 → TD-TC-046281.step1.return.json, TD-TC-046281.step2.void-return.json<br>TC-046282 → TD-TC-046282.step1.return.json, TD-TC-046282.step2.void-return.json<br>TC-046283 → TD-TC-046283.step1.return.json, TD-TC-046283.step2.void-return.json, TD-TC-046283.step3.void-return.json<br>TC-046284 → TD-TC-046284.step1.return.json, TD-TC-046284.step2.void-return.json, TD-TC-046284.step3.totals.json<br>TC-046285 → TD-TC-046285.step1.return.json, TD-TC-046285.step2.totals.json<br>TC-046286 → TD-TC-046286.json<br>TC-046288 → TD-TC-046288.json<br>TC-046289 → TD-TC-046289.step1.return.json, TD-TC-046289.step2.void-return.json<br>TC-046290 → TD-TC-046290.step1.return.json, TD-TC-046290.step2.void-return.json<br>TC-046291 → TD-TC-046291.step1.return.json, TD-TC-046291.step2.void-return.json<br>TC-046292 → TD-TC-046292.step1.return.json, TD-TC-046292.step2.void-return.json, TD-TC-046292.step3.void-return.json<br>TC-046293 → TD-TC-046293.step1.return.json, TD-TC-046293.step2.void-return.json, TD-TC-046293.step3.totals.json<br>TC-046294 → TD-TC-046294.step1.return.json, TD-TC-046294.step2.totals.json<br>TC-046295 → TD-TC-046295.json<br>TC-046297 → TD-TC-046297.step1.return.json, TD-TC-046297.step2.void-return.json<br>TC-046298 → TD-TC-046298.json<br>TC-046299 → TD-TC-046299.step1.return.json, TD-TC-046299.step2.void-return.json<br>TC-046300 → TD-TC-046300.step1.return.json, TD-TC-046300.step2.void-return.json<br>TC-046301 → TD-TC-046301.step1.return.json, TD-TC-046301.step2.void-return.json<br>TC-046302 → TD-TC-046302.step1.return.json, TD-TC-046302.step2.void-return.json, TD-TC-046302.step3.void-return.json<br>TC-046303 → TD-TC-046303.step1.return.json, TD-TC-046303.step2.void-return.json, TD-TC-046303.step3.totals.json<br>TC-046304 → TD-TC-046304.step1.return.json, TD-TC-046304.step2.totals.json<br>TC-046306 → TD-TC-046306.json<br>TC-046307 → TD-TC-046307.step1.return.json, TD-TC-046307.step2.void-return.json<br>TC-046308 → TD-TC-046308.step1.return.json, TD-TC-046308.step2.void-return.json<br>TC-046309 → TD-TC-046309.step1.return.json, TD-TC-046309.step2.void-return.json<br>TC-046310 → TD-TC-046310.step1.return.json, TD-TC-046310.step2.void-return.json, TD-TC-046310.step3.void-return.json<br>TC-046311 → TD-TC-046311.step1.return.json, TD-TC-046311.step2.void-return.json, TD-TC-046311.step3.totals.json<br>TC-046312 → TD-TC-046312.step1.return.json, TD-TC-046312.step2.totals.json<br>TC-046314 → TD-TC-046314.json<br>TC-046315 → TD-TC-046315.step1.return.json, TD-TC-046315.step2.void-return.json<br>TC-046316 → TD-TC-046316.step1.return.json, TD-TC-046316.step2.void-return.json<br>TC-046317 → TD-TC-046317.step1.return.json, TD-TC-046317.step2.void-return.json<br>TC-046318 → TD-TC-046318.step1.return.json, TD-TC-046318.step2.void-return.json, TD-TC-046318.step3.void-return.json<br>TC-046319 → TD-TC-046319.step1.return.json, TD-TC-046319.step2.void-return.json, TD-TC-046319.step3.totals.json<br>TC-046320 → TD-TC-046320.step1.return.json, TD-TC-046320.step2.totals.json<br>TC-046322 → TD-TC-046322.json<br>TC-046323 → TD-TC-046323.step1.return.json, TD-TC-046323.step2.void-return.json<br>TC-046324 → TD-TC-046324.step1.return.json, TD-TC-046324.step2.void-return.json<br>TC-046325 → TD-TC-046325.step1.return.json, TD-TC-046325.step2.void-return.json<br>TC-046326 → TD-TC-046326.step1.return.json, TD-TC-046326.step2.void-return.json, TD-TC-046326.step3.void-return.json<br>TC-046327 → TD-TC-046327.step1.return.json, TD-TC-046327.step2.void-return.json, TD-TC-046327.step3.totals.json<br>TC-046328 → TD-TC-046328.step1.return.json, TD-TC-046328.step2.totals.json<br>TC-046330 → TD-TC-046330.json<br>TC-046331 → TD-TC-046331.step1.return.json, TD-TC-046331.step2.void-return.json<br>TC-046332 → TD-TC-046332.step1.return.json, TD-TC-046332.step2.void-return.json<br>TC-046333 → TD-TC-046333.step1.return.json, TD-TC-046333.step2.void-return.json<br>TC-046334 → TD-TC-046334.step1.return.json, TD-TC-046334.step2.void-return.json, TD-TC-046334.step3.void-return.json<br>TC-046335 → TD-TC-046335.step1.return.json, TD-TC-046335.step2.void-return.json, TD-TC-046335.step3.totals.json<br>TC-046336 → TD-TC-046336.step1.return.json, TD-TC-046336.step2.totals.json<br>TC-046338 → TD-TC-046338.json<br>TC-046339 → TD-TC-046339.step1.return.json, TD-TC-046339.step2.void-return.json<br>TC-046340 → TD-TC-046340.step1.return.json, TD-TC-046340.step2.void-return.json<br>TC-046341 → TD-TC-046341.step1.return.json, TD-TC-046341.step2.void-return.json<br>TC-046342 → TD-TC-046342.step1.return.json, TD-TC-046342.step2.void-return.json, TD-TC-046342.step3.void-return.json<br>TC-046343 → TD-TC-046343.step1.return.json, TD-TC-046343.step2.void-return.json, TD-TC-046343.step3.totals.json<br>TC-046344 → TD-TC-046344.step1.return.json, TD-TC-046344.step2.totals.json<br>TC-046346 → TD-TC-046346.json<br>TC-046347 → TD-TC-046347.step1.balance-inquiry.json, TD-TC-046347.step2.totals.json<br>TC-046348 → TD-TC-046348.json<br>TC-046350 → TD-TC-046350.json<br>TC-046351 → TD-TC-046351.step1.balance-inquiry.json, TD-TC-046351.step2.totals.json<br>TC-046352 → TD-TC-046352.json<br>TC-046354 → TD-TC-046354.json<br>TC-046355 → TD-TC-046355.step1.balance-inquiry.json, TD-TC-046355.step2.totals.json<br>TC-046357 → TD-TC-046357.json<br>TC-046358 → TD-TC-046358.step1.balance-inquiry.json, TD-TC-046358.step2.totals.json<br>TC-046360 → TD-TC-046360.json<br>TC-046361 → TD-TC-046361.step1.balance-inquiry.json, TD-TC-046361.step2.totals.json<br>TC-046363 → TD-TC-046363.json<br>TC-046364 → TD-TC-046364.step1.balance-inquiry.json, TD-TC-046364.step2.totals.json<br>TC-046366 → TD-TC-046366.json<br>TC-046367 → TD-TC-046367.step1.balance-inquiry.json, TD-TC-046367.step2.totals.json<br>TC-046369 → TD-TC-046369.json<br>TC-046370 → TD-TC-046370.step1.balance-inquiry.json, TD-TC-046370.step2.totals.json<br>TC-046380 → TD-TC-046380.step1.purchase.json, TD-TC-046380.step2.reversal.json, TD-TC-046380.step3.reversal.json<br>TC-046383 → TD-TC-046383.step1.purchase.json, TD-TC-046383.step2.reversal.json, TD-TC-046383.step3.reversal.json<br>TC-046386 → TD-TC-046386.step1.purchase.json, TD-TC-046386.step2.reversal.json, TD-TC-046386.step3.reversal.json<br>TC-046388 → TD-TC-046388.step1.purchase.json, TD-TC-046388.step2.reversal.json, TD-TC-046388.step3.reversal.json<br>TC-046390 → TD-TC-046390.step1.purchase.json, TD-TC-046390.step2.reversal.json, TD-TC-046390.step3.reversal.json<br>TC-046392 → TD-TC-046392.step1.purchase.json, TD-TC-046392.step2.reversal.json, TD-TC-046392.step3.reversal.json<br>TC-046394 → TD-TC-046394.step1.purchase.json, TD-TC-046394.step2.reversal.json, TD-TC-046394.step3.reversal.json<br>TC-046395 → TD-TC-046395.json<br>TC-046396 → TD-TC-046396.json<br>TC-046397 → TD-TC-046397.json<br>TC-046398 → TD-TC-046398.json<br>TC-046399 → TD-TC-046399.json<br>TC-046400 → TD-TC-046400.json<br>TC-046401 → TD-TC-046401.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046112.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046021** (BR83_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-046021.step1.purchase.json`, `TD-TC-046021.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046021.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560958539003061`**<br>• **Card Discretionary Block Data** = **`29062018229608825310`**<br>• **Encrypted PIN Block Data** = **`8B5CDDC72B938213FF0202E7A122C376B62D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-046021.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560958539003061`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460211`**<br>• **Approval Number** = **`TVXT29`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/acs_direct_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-046002 → TD-TC-046002.json<br>TC-046008 → TD-TC-046008.json<br>TC-046009 → TD-TC-046009.json<br>TC-046017 → TD-TC-046017.json<br>TC-046039 → TD-TC-046039.json<br>TC-046045 → TD-TC-046045.json<br>TC-046046 → TD-TC-046046.json<br>TC-046054 → TD-TC-046054.json<br>TC-046075 → TD-TC-046075.json<br>TC-046082 → TD-TC-046082.json<br>TC-046090 → TD-TC-046090.json<br>TC-046114 → TD-TC-046114.json<br>TC-046121 → TD-TC-046121.json<br>TC-046129 → TD-TC-046129.json<br>TC-046147 → TD-TC-046147.json<br>TC-046154 → TD-TC-046154.json<br>TC-046162 → TD-TC-046162.json<br>TC-046180 → TD-TC-046180.json<br>TC-046187 → TD-TC-046187.json<br>TC-046195 → TD-TC-046195.json<br>TC-046213 → TD-TC-046213.json<br>TC-046220 → TD-TC-046220.json<br>TC-046228 → TD-TC-046228.json<br>TC-046246 → TD-TC-046246.json<br>TC-046253 → TD-TC-046253.json<br>TC-046261 → TD-TC-046261.json<br>TC-046409 → TD-TC-046409.json<br>TC-046411 → TD-TC-046411.json<br>TC-046412 → TD-TC-046412.json<br>TC-046413 → TD-TC-046413.json<br>TC-046414 → TD-TC-046414.json<br>TC-046415 → TD-TC-046415.json<br>TC-046418 → TD-TC-046418.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046002** (BR83_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046002.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567760741595949`**<br>• **Card Discretionary Block Data** = **`29102016084177902510`**<br>• **Encrypted PIN Block Data** = **`C95974233FB3AAD25CF38375EC7AE746068C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`460021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/acs_direct_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-046420 → TD-TC-046420.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046420** (BR83_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-046420.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560964473976908`**<br>• **Card Discretionary Block Data** = **`31072016430898575910`**<br>• **Encrypted PIN Block Data** = **`1D27AA904AFC222EF905CB8C5688FA4293AA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/acs_direct_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `0359538c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-046213: Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `4402bf86`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-046213: Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b282b791`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A7 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2dad75e0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-046213: Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `ff4477d3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-046213: Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `d3a23548`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A8 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `123569c7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-046213: Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `e766f3dd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-046213: Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `992f1ea7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A9 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `f8666d34`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-046213: Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `66c5c28a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-046213: Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `5d3a19ec`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A10 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `e0a891ba`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-046213: Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `0419a5e9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-046213: Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `ef1e8a9a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A11 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `7d0e979d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-046213: Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2e0e990d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-046213: Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2d77cde1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A12 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2ce13d0b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-046215`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-046213: Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `cc9493d6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046215** (BR83_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046215.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-046216`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-046213: Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `9cd68e0f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046216** (BR83_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046216.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046213: Worklist main A13 (30-11): Opened TD-TC-046213/046215/046216.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-046284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): Opened the three steps: CODE-RULE-052 gives the Merchandise Return effect but no rule states the totals effect of a Void of a Merchandise Return (sidecar: 'no stated bucket effect'), so whether the EF bucket nets to zero and is left out cannot be decided from the compendium.<br><br>**Action:** validator: leave out the EF bucket, grand total 00000000<br><br>**Recorded review:** `6170b10d`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046284** (BR83_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-046284.step1.return.json`, `TD-TC-046284.step2.void-return.json`, `TD-TC-046284.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046284.step3.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500 + Void of the Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the three steps: CODE-RULE-052 gives the Merchandise Return effect but no rule states the totals effect of a Void of a Merchandise Return (sidecar: 'no stated bucket effect'), so whether the EF bucket nets to zero and is left out cannot be decided from the compendium. ⚠️<br><br>**Step 4: Action.** validator: leave out the EF bucket, grand total 00000000

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-046112`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened TC-046112: several Response Codes accepted with no stated host setup and an open SME question on EBT Cancellation support (precedent C-04 → NEEDS_SME).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `816dc03c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046112** (BR83_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-046112.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 1)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (no host setup stated; open SME question on Cancellation support for EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TC-046112: several Response Codes accepted with no stated host setup and an open SME question on EBT Cancellation support (precedent C-04 → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-046213`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-046213.json: COF entry mode 10 with expiry 1231; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME).<br><br>**Action:** expiry format for entry mode 10<br><br>**Recorded review:** `fedc94ac`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046213** (BR83_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046213.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1231 (Table 005 = 101, COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-046213.json: COF entry mode 10 with expiry 1231; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-046285`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation.<br><br>**Action:** net -1500 for the EF bucket, sign not defined<br><br>**Recorded review:** `18de1673`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046285** (BR83_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-046285.step1.return.json`, `TD-TC-046285.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046285.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 after an approved 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation. ⚠️<br><br>**Step 4: Action.** net -1500 for the EF bucket, sign not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-046016 → TD-TC-046016.step1.purchase.json, TD-TC-046016.step2.timeout-reversal.json<br>TC-046051 → TD-TC-046051.step1.purchase.json, TD-TC-046051.step2.reversal.json<br>TC-046053 → TD-TC-046053.step1.purchase.json, TD-TC-046053.step2.timeout-reversal.json<br>TC-046087 → TD-TC-046087.step1.purchase.json, TD-TC-046087.step2.reversal.json<br>TC-046089 → TD-TC-046089.step1.purchase.json, TD-TC-046089.step2.timeout-reversal.json<br>TC-046126 → TD-TC-046126.step1.purchase.json, TD-TC-046126.step2.reversal.json<br>TC-046128 → TD-TC-046128.step1.purchase.json, TD-TC-046128.step2.timeout-reversal.json<br>TC-046159 → TD-TC-046159.step1.purchase.json, TD-TC-046159.step2.reversal.json<br>TC-046161 → TD-TC-046161.step1.purchase.json, TD-TC-046161.step2.timeout-reversal.json<br>TC-046192 → TD-TC-046192.step1.purchase.json, TD-TC-046192.step2.reversal.json<br>TC-046194 → TD-TC-046194.step1.purchase.json, TD-TC-046194.step2.timeout-reversal.json<br>TC-046225 → TD-TC-046225.step1.purchase.json, TD-TC-046225.step2.reversal.json<br>TC-046227 → TD-TC-046227.step1.purchase.json, TD-TC-046227.step2.timeout-reversal.json<br>TC-046258 → TD-TC-046258.step1.purchase.json, TD-TC-046258.step2.reversal.json<br>TC-046260 → TD-TC-046260.step1.purchase.json, TD-TC-046260.step2.timeout-reversal.json<br>TC-046281 → TD-TC-046281.step1.return.json, TD-TC-046281.step2.void-return.json<br>TC-046290 → TD-TC-046290.step1.return.json, TD-TC-046290.step2.void-return.json<br>TC-046300 → TD-TC-046300.step1.return.json, TD-TC-046300.step2.void-return.json<br>TC-046308 → TD-TC-046308.step1.return.json, TD-TC-046308.step2.void-return.json<br>TC-046316 → TD-TC-046316.step1.return.json, TD-TC-046316.step2.void-return.json<br>TC-046324 → TD-TC-046324.step1.return.json, TD-TC-046324.step2.void-return.json<br>TC-046332 → TD-TC-046332.step1.return.json, TD-TC-046332.step2.void-return.json<br>TC-046340 → TD-TC-046340.step1.return.json, TD-TC-046340.step2.void-return.json<br>TC-046412 → TD-TC-046412.json<br>TC-046419 → TD-TC-046419.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046016** (BR83_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046016.step1.purchase.json`, `TD-TC-046016.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046016.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-046013`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps and Appendix E (code E-2b 073 = EBT food stamps, EBT): an EBT PIN purchase uses the EBT Card Type; no rule requires 020 Credit, so this is not a second broken rule.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `46b32108`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046013** (BR83_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046013.step1.purchase.json`, `TD-TC-046013.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046013.step1.purchase.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073 = EBT food stamps, PIN block sent)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps and Appendix E (code E-2b 073 = EBT food stamps, EBT): an EBT PIN purchase uses the EBT Card Type; no rule requires 020 Credit, so this is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-046111`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TC-046111 and its TD; ATL105 2026-3 PDF p.112 (10-35) section 10.5.3 lists the transaction types supported for EBT processing and Mail/Phone Reversal is not among them, so the 'not supported' premise rests on ATL105 text.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `86234851`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046111** (BR83_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ACS Direct EBT card (transaction not supported) → declined<br>**File:** `TD-TC-046111.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on an ACS Direct EBT card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TC-046111 and its TD; ATL105 2026-3 PDF p.112 (10-35) section 10.5.3 lists the transaction types supported for EBT processing and Mail/Phone Reversal is not among them, so the 'not supported' premise rests on ATL105 text.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-046001`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened TD-TC-046001.json and Appendix E (code E-2b 073 = EBT food stamps, EBT): an EBT PIN purchase with the EBT Card Type is consistent with Appendix E; no rule found requiring 020 Credit.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `d033a238`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046001** (BR83_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046001.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046001.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073 = EBT food stamps)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-046001.json and Appendix E (code E-2b 073 = EBT food stamps, EBT): an EBT PIN purchase with the EBT Card Type is consistent with Appendix E; no rule found requiring 020 Credit.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Main**<br>`TC-046014`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br><br>**Conclusion:** a second real terminal of the merchant<br><br>**Recorded review:** `44113e0e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_direct_ebt/ACS_Direct_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046014** (BR83_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046014.step1.purchase.json`, `TD-TC-046014.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046014.step2.reversal.json → Seg 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second real terminal of the merchant

</td>
</tr>
</tbody>
</table>
