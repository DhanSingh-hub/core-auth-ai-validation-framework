# Run Set 30-11-2026: Defect Sheet (EDS EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/eds_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/eds_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-41db3fdd12`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `eds_ebt:main:20261130-222233-a16b30` (status `finalized`)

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

**Main:** [EDS_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md>) · easy-read: [EDS_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md>)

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

13-24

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

25-28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-24

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

25-28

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

Generated from the finalized batch(es) `eds_ebt@20261130-222233-a16b30`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-047183 → TD-TC-047183.step1.purchase.json, TD-TC-047183.step2.reversal.json<br>TC-047184 → TD-TC-047184.step1.purchase.json, TD-TC-047184.step2.reversal.json<br>TC-047185 → TD-TC-047185.step1.purchase.json, TD-TC-047185.step2.timeout-reversal.json<br>TC-047186 → TD-TC-047186.step1.purchase.json, TD-TC-047186.step2.timeout-reversal.json<br>TC-047191 → TD-TC-047191.step1.purchase.json, TD-TC-047191.step2.reversal.json<br>TC-047192 → TD-TC-047192.step1.purchase.json, TD-TC-047192.step2.timeout-reversal.json<br>TC-047193 → TD-TC-047193.step1.purchase.json, TD-TC-047193.step2.timeout-reversal.json, TD-TC-047193.step3.timeout-reversal.json<br>TC-047194 → TD-TC-047194.step1.purchase.json, TD-TC-047194.step2.timeout-reversal.json<br>TC-047195 → TD-TC-047195.step1.purchase.json, TD-TC-047195.step2.timeout-reversal.json<br>TC-047196 → TD-TC-047196.step1.purchase.json, TD-TC-047196.step2.timeout-reversal.json<br>TC-047197 → TD-TC-047197.step1.purchase.json, TD-TC-047197.step2.timeout-reversal.json, TD-TC-047197.step3.timeout-reversal.json, TD-TC-047197.step4.timeout-reversal.json<br>TC-047198 → TD-TC-047198.step1.purchase.json, TD-TC-047198.step2.reversal.json, TD-TC-047198.step3.totals.json<br>TC-047216 → TD-TC-047216.step1.purchase.json, TD-TC-047216.step2.reversal.json<br>TC-047217 → TD-TC-047217.step1.purchase.json, TD-TC-047217.step2.reversal.json<br>TC-047218 → TD-TC-047218.step1.purchase.json, TD-TC-047218.step2.timeout-reversal.json<br>TC-047219 → TD-TC-047219.step1.purchase.json, TD-TC-047219.step2.timeout-reversal.json<br>TC-047224 → TD-TC-047224.step1.purchase.json, TD-TC-047224.step2.reversal.json<br>TC-047225 → TD-TC-047225.step1.purchase.json, TD-TC-047225.step2.timeout-reversal.json<br>TC-047226 → TD-TC-047226.step1.purchase.json, TD-TC-047226.step2.timeout-reversal.json, TD-TC-047226.step3.timeout-reversal.json<br>TC-047227 → TD-TC-047227.step1.purchase.json, TD-TC-047227.step2.timeout-reversal.json<br>TC-047228 → TD-TC-047228.step1.purchase.json, TD-TC-047228.step2.timeout-reversal.json<br>TC-047229 → TD-TC-047229.step1.purchase.json, TD-TC-047229.step2.timeout-reversal.json<br>TC-047230 → TD-TC-047230.step1.purchase.json, TD-TC-047230.step2.timeout-reversal.json, TD-TC-047230.step3.timeout-reversal.json, TD-TC-047230.step4.timeout-reversal.json<br>TC-047231 → TD-TC-047231.step1.purchase.json, TD-TC-047231.step2.reversal.json, TD-TC-047231.step3.totals.json<br>TC-047249 → TD-TC-047249.step1.purchase.json, TD-TC-047249.step2.reversal.json<br>TC-047250 → TD-TC-047250.step1.purchase.json, TD-TC-047250.step2.reversal.json<br>TC-047251 → TD-TC-047251.step1.purchase.json, TD-TC-047251.step2.timeout-reversal.json<br>TC-047252 → TD-TC-047252.step1.purchase.json, TD-TC-047252.step2.timeout-reversal.json<br>TC-047256 → TD-TC-047256.step1.purchase.json, TD-TC-047256.step2.reversal.json<br>TC-047257 → TD-TC-047257.step1.purchase.json, TD-TC-047257.step2.timeout-reversal.json<br>TC-047258 → TD-TC-047258.step1.purchase.json, TD-TC-047258.step2.timeout-reversal.json, TD-TC-047258.step3.timeout-reversal.json<br>TC-047259 → TD-TC-047259.step1.purchase.json, TD-TC-047259.step2.timeout-reversal.json<br>TC-047260 → TD-TC-047260.step1.purchase.json, TD-TC-047260.step2.timeout-reversal.json<br>TC-047261 → TD-TC-047261.step1.purchase.json, TD-TC-047261.step2.timeout-reversal.json<br>TC-047262 → TD-TC-047262.step1.purchase.json, TD-TC-047262.step2.timeout-reversal.json, TD-TC-047262.step3.timeout-reversal.json, TD-TC-047262.step4.timeout-reversal.json<br>TC-047263 → TD-TC-047263.step1.purchase.json, TD-TC-047263.step2.reversal.json, TD-TC-047263.step3.totals.json<br>TC-047340 → TD-TC-047340.step1.return.json, TD-TC-047340.step2.void-return.json<br>TC-047341 → TD-TC-047341.step1.return.json, TD-TC-047341.step2.void-return.json<br>TC-047342 → TD-TC-047342.step1.return.json, TD-TC-047342.step2.void-return.json<br>TC-047343 → TD-TC-047343.step1.return.json, TD-TC-047343.step2.void-return.json, TD-TC-047343.step3.void-return.json<br>TC-047344 → TD-TC-047344.step1.return.json, TD-TC-047344.step2.void-return.json, TD-TC-047344.step3.totals.json<br>TC-047348 → TD-TC-047348.step1.return.json, TD-TC-047348.step2.void-return.json<br>TC-047349 → TD-TC-047349.step1.return.json, TD-TC-047349.step2.void-return.json<br>TC-047350 → TD-TC-047350.step1.return.json, TD-TC-047350.step2.void-return.json<br>TC-047351 → TD-TC-047351.step1.return.json, TD-TC-047351.step2.void-return.json, TD-TC-047351.step3.void-return.json<br>TC-047352 → TD-TC-047352.step1.return.json, TD-TC-047352.step2.void-return.json, TD-TC-047352.step3.totals.json<br>TC-047356 → TD-TC-047356.step1.return.json, TD-TC-047356.step2.void-return.json<br>TC-047357 → TD-TC-047357.step1.return.json, TD-TC-047357.step2.void-return.json<br>TC-047358 → TD-TC-047358.step1.return.json, TD-TC-047358.step2.void-return.json<br>TC-047359 → TD-TC-047359.step1.return.json, TD-TC-047359.step2.void-return.json, TD-TC-047359.step3.void-return.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047415 → TD-TC-047415.step1.purchase.json, TD-TC-047415.step2.reversal.json, TD-TC-047415.step3.reversal.json<br>TC-047417 → TD-TC-047417.step1.purchase.json, TD-TC-047417.step2.reversal.json, TD-TC-047417.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-047183.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0530' (May 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3005'; the file repeats '0530', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3005 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047183** (BR86_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047183.step1.purchase.json`, `TD-TC-047183.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047183.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565592881858353`**<br>• **Card Discretionary Block Data** = **`0530`**<br>• **Encrypted PIN Block Data** = **`AFEE2D97BBC25C8E9590D2F288ABEEC1EFF3`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`471831`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-047183.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565592881858353`**<br>• **Card Discretionary Block Data** = **`0530`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LWFYAD`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-047183.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0530' (May 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3005'; the file repeats '0530', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0530` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3005` - the expiry as YYMM (the original's MMYY `0530` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3005 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-047183.step2.reversal.json line 15](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047183.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-047039 → TD-TC-047039.step1.purchase.json, TD-TC-047039.step2.reversal.json<br>TC-047040 → TD-TC-047040.step1.purchase.json, TD-TC-047040.step2.timeout-reversal.json<br>TC-047041 → TD-TC-047041.step1.purchase.json, TD-TC-047041.step2.timeout-reversal.json<br>TC-047048 → TD-TC-047048.step1.purchase.json, TD-TC-047048.step2.timeout-reversal.json, TD-TC-047048.step3.timeout-reversal.json<br>TC-047049 → TD-TC-047049.step1.purchase.json, TD-TC-047049.step2.timeout-reversal.json<br>TC-047075 → TD-TC-047075.step1.purchase.json, TD-TC-047075.step2.reversal.json<br>TC-047076 → TD-TC-047076.step1.purchase.json, TD-TC-047076.step2.reversal.json<br>TC-047077 → TD-TC-047077.step1.purchase.json, TD-TC-047077.step2.timeout-reversal.json<br>TC-047078 → TD-TC-047078.step1.purchase.json, TD-TC-047078.step2.timeout-reversal.json<br>TC-047086 → TD-TC-047086.step1.purchase.json, TD-TC-047086.step2.timeout-reversal.json, TD-TC-047086.step3.timeout-reversal.json<br>TC-047087 → TD-TC-047087.step1.purchase.json, TD-TC-047087.step2.timeout-reversal.json<br>TC-047111 → TD-TC-047111.step1.purchase.json, TD-TC-047111.step2.reversal.json<br>TC-047112 → TD-TC-047112.step1.purchase.json, TD-TC-047112.step2.reversal.json<br>TC-047113 → TD-TC-047113.step1.purchase.json, TD-TC-047113.step2.timeout-reversal.json<br>TC-047114 → TD-TC-047114.step1.purchase.json, TD-TC-047114.step2.timeout-reversal.json<br>TC-047121 → TD-TC-047121.step1.purchase.json, TD-TC-047121.step2.timeout-reversal.json, TD-TC-047121.step3.timeout-reversal.json<br>TC-047122 → TD-TC-047122.step1.purchase.json, TD-TC-047122.step2.timeout-reversal.json<br>TC-047136 → TD-TC-047136.json<br>TC-047150 → TD-TC-047150.step1.purchase.json, TD-TC-047150.step2.reversal.json<br>TC-047151 → TD-TC-047151.step1.purchase.json, TD-TC-047151.step2.reversal.json<br>TC-047152 → TD-TC-047152.step1.purchase.json, TD-TC-047152.step2.timeout-reversal.json<br>TC-047153 → TD-TC-047153.step1.purchase.json, TD-TC-047153.step2.timeout-reversal.json<br>TC-047160 → TD-TC-047160.step1.purchase.json, TD-TC-047160.step2.timeout-reversal.json, TD-TC-047160.step3.timeout-reversal.json<br>TC-047161 → TD-TC-047161.step1.purchase.json, TD-TC-047161.step2.timeout-reversal.json<br>TC-047183 → TD-TC-047183.step1.purchase.json, TD-TC-047183.step2.reversal.json<br>TC-047184 → TD-TC-047184.step1.purchase.json, TD-TC-047184.step2.reversal.json<br>TC-047185 → TD-TC-047185.step1.purchase.json, TD-TC-047185.step2.timeout-reversal.json<br>TC-047186 → TD-TC-047186.step1.purchase.json, TD-TC-047186.step2.timeout-reversal.json<br>TC-047193 → TD-TC-047193.step1.purchase.json, TD-TC-047193.step2.timeout-reversal.json, TD-TC-047193.step3.timeout-reversal.json<br>TC-047194 → TD-TC-047194.step1.purchase.json, TD-TC-047194.step2.timeout-reversal.json<br>TC-047216 → TD-TC-047216.step1.purchase.json, TD-TC-047216.step2.reversal.json<br>TC-047217 → TD-TC-047217.step1.purchase.json, TD-TC-047217.step2.reversal.json<br>TC-047218 → TD-TC-047218.step1.purchase.json, TD-TC-047218.step2.timeout-reversal.json<br>TC-047219 → TD-TC-047219.step1.purchase.json, TD-TC-047219.step2.timeout-reversal.json<br>TC-047226 → TD-TC-047226.step1.purchase.json, TD-TC-047226.step2.timeout-reversal.json, TD-TC-047226.step3.timeout-reversal.json<br>TC-047227 → TD-TC-047227.step1.purchase.json, TD-TC-047227.step2.timeout-reversal.json<br>TC-047249 → TD-TC-047249.step1.purchase.json, TD-TC-047249.step2.reversal.json<br>TC-047250 → TD-TC-047250.step1.purchase.json, TD-TC-047250.step2.reversal.json<br>TC-047251 → TD-TC-047251.step1.purchase.json, TD-TC-047251.step2.timeout-reversal.json<br>TC-047252 → TD-TC-047252.step1.purchase.json, TD-TC-047252.step2.timeout-reversal.json<br>TC-047258 → TD-TC-047258.step1.purchase.json, TD-TC-047258.step2.timeout-reversal.json, TD-TC-047258.step3.timeout-reversal.json<br>TC-047259 → TD-TC-047259.step1.purchase.json, TD-TC-047259.step2.timeout-reversal.json<br>TC-047282 → TD-TC-047282.step1.purchase.json, TD-TC-047282.step2.reversal.json<br>TC-047283 → TD-TC-047283.step1.purchase.json, TD-TC-047283.step2.reversal.json<br>TC-047284 → TD-TC-047284.step1.purchase.json, TD-TC-047284.step2.timeout-reversal.json<br>TC-047285 → TD-TC-047285.step1.purchase.json, TD-TC-047285.step2.timeout-reversal.json<br>TC-047292 → TD-TC-047292.step1.purchase.json, TD-TC-047292.step2.timeout-reversal.json, TD-TC-047292.step3.timeout-reversal.json<br>TC-047293 → TD-TC-047293.step1.purchase.json, TD-TC-047293.step2.timeout-reversal.json<br>TC-047305 → TD-TC-047305.step1.return.json, TD-TC-047305.step2.void-return.json<br>TC-047306 → TD-TC-047306.step1.return.json, TD-TC-047306.step2.void-return.json<br>TC-047308 → TD-TC-047308.step1.return.json, TD-TC-047308.step2.void-return.json, TD-TC-047308.step3.void-return.json<br>TC-047314 → TD-TC-047314.step1.return.json, TD-TC-047314.step2.void-return.json<br>TC-047315 → TD-TC-047315.step1.return.json, TD-TC-047315.step2.void-return.json<br>TC-047317 → TD-TC-047317.step1.return.json, TD-TC-047317.step2.void-return.json, TD-TC-047317.step3.void-return.json<br>TC-047324 → TD-TC-047324.step1.return.json, TD-TC-047324.step2.void-return.json<br>TC-047325 → TD-TC-047325.step1.return.json, TD-TC-047325.step2.void-return.json<br>TC-047327 → TD-TC-047327.step1.return.json, TD-TC-047327.step2.void-return.json, TD-TC-047327.step3.void-return.json<br>TC-047332 → TD-TC-047332.step1.return.json, TD-TC-047332.step2.void-return.json<br>TC-047333 → TD-TC-047333.step1.return.json, TD-TC-047333.step2.void-return.json<br>TC-047335 → TD-TC-047335.step1.return.json, TD-TC-047335.step2.void-return.json, TD-TC-047335.step3.void-return.json<br>TC-047340 → TD-TC-047340.step1.return.json, TD-TC-047340.step2.void-return.json<br>TC-047341 → TD-TC-047341.step1.return.json, TD-TC-047341.step2.void-return.json<br>TC-047343 → TD-TC-047343.step1.return.json, TD-TC-047343.step2.void-return.json, TD-TC-047343.step3.void-return.json<br>TC-047348 → TD-TC-047348.step1.return.json, TD-TC-047348.step2.void-return.json<br>TC-047349 → TD-TC-047349.step1.return.json, TD-TC-047349.step2.void-return.json<br>TC-047351 → TD-TC-047351.step1.return.json, TD-TC-047351.step2.void-return.json, TD-TC-047351.step3.void-return.json<br>TC-047356 → TD-TC-047356.step1.return.json, TD-TC-047356.step2.void-return.json<br>TC-047357 → TD-TC-047357.step1.return.json, TD-TC-047357.step2.void-return.json<br>TC-047359 → TD-TC-047359.step1.return.json, TD-TC-047359.step2.void-return.json, TD-TC-047359.step3.void-return.json<br>TC-047364 → TD-TC-047364.step1.return.json, TD-TC-047364.step2.void-return.json<br>TC-047365 → TD-TC-047365.step1.return.json, TD-TC-047365.step2.void-return.json<br>TC-047367 → TD-TC-047367.step1.return.json, TD-TC-047367.step2.void-return.json, TD-TC-047367.step3.void-return.json<br>TC-047405 → TD-TC-047405.step1.purchase.json, TD-TC-047405.step2.reversal.json, TD-TC-047405.step3.reversal.json<br>TC-047408 → TD-TC-047408.step1.purchase.json, TD-TC-047408.step2.reversal.json, TD-TC-047408.step3.reversal.json<br>TC-047411 → TD-TC-047411.step1.purchase.json, TD-TC-047411.step2.reversal.json, TD-TC-047411.step3.reversal.json<br>TC-047413 → TD-TC-047413.step1.purchase.json, TD-TC-047413.step2.reversal.json, TD-TC-047413.step3.reversal.json<br>TC-047415 → TD-TC-047415.step1.purchase.json, TD-TC-047415.step2.reversal.json, TD-TC-047415.step3.reversal.json<br>TC-047417 → TD-TC-047417.step1.purchase.json, TD-TC-047417.step2.reversal.json, TD-TC-047417.step3.reversal.json<br>TC-047419 → TD-TC-047419.step1.purchase.json, TD-TC-047419.step2.reversal.json, TD-TC-047419.step3.reversal.json<br>TC-047434 → TD-TC-047434.json<br>TC-047435 → TD-TC-047435.json<br>TC-047436 → TD-TC-047436.json<br>TC-047437 → TD-TC-047437.json<br>TC-047438 → TD-TC-047438.json<br>TC-047439 → TD-TC-047439.json<br>TC-047440 → TD-TC-047440.json<br>TC-047445 → TD-TC-047445.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-047038.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047039** (BR86_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047039.step1.purchase.json`, `TD-TC-047039.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047039.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5567385854322574`**<br>• **Card Discretionary Block Data** = **`31072013678496107110`**<br>• **Encrypted PIN Block Data** = **`9E2BA0E65702B62B5EDF2CB36AA11EB633C2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470391`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047039.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5567385854322574`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470391`**<br>• **Approval Number** = **`X2L4SK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-047039.step1.purchase.json line 10](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047039.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-047249 → TD-TC-047249.step1.purchase.json, TD-TC-047249.step2.reversal.json<br>TC-047250 → TD-TC-047250.step1.purchase.json, TD-TC-047250.step2.reversal.json<br>TC-047251 → TD-TC-047251.step1.purchase.json, TD-TC-047251.step2.timeout-reversal.json<br>TC-047252 → TD-TC-047252.step1.purchase.json, TD-TC-047252.step2.timeout-reversal.json<br>TC-047258 → TD-TC-047258.step1.purchase.json, TD-TC-047258.step2.timeout-reversal.json, TD-TC-047258.step3.timeout-reversal.json<br>TC-047259 → TD-TC-047259.step1.purchase.json, TD-TC-047259.step2.timeout-reversal.json<br>TC-047356 → TD-TC-047356.step1.return.json, TD-TC-047356.step2.void-return.json<br>TC-047357 → TD-TC-047357.step1.return.json, TD-TC-047357.step2.void-return.json<br>TC-047359 → TD-TC-047359.step1.return.json, TD-TC-047359.step2.void-return.json, TD-TC-047359.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047249** (BR86_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047249.step1.purchase.json`, `TD-TC-047249.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047249.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560944287839641`**<br>• **Card Discretionary Block Data** = **`0128`**<br>• **Encrypted PIN Block Data** = **`C1434DA1D8937D1B8EDC49C443A8B1F996E8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`472491`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-047249.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560944287839641`**<br>• **Card Discretionary Block Data** = **`0128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`V6CNE2`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-047249.step1.purchase.json line 27](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047249.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-047318 → TD-TC-047318.step1.return.json, TD-TC-047318.step2.void-return.json, TD-TC-047318.step3.totals.json<br>TC-047328 → TD-TC-047328.step1.return.json, TD-TC-047328.step2.void-return.json, TD-TC-047328.step3.totals.json<br>TC-047336 → TD-TC-047336.step1.return.json, TD-TC-047336.step2.void-return.json, TD-TC-047336.step3.totals.json<br>TC-047344 → TD-TC-047344.step1.return.json, TD-TC-047344.step2.void-return.json, TD-TC-047344.step3.totals.json<br>TC-047352 → TD-TC-047352.step1.return.json, TD-TC-047352.step2.void-return.json, TD-TC-047352.step3.totals.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047368 → TD-TC-047368.step1.return.json, TD-TC-047368.step2.void-return.json, TD-TC-047368.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047309.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047318** (BR86_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-047318.step1.return.json`, `TD-TC-047318.step2.void-return.json`, `TD-TC-047318.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047318.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5569720710327060`**<br>• **Card Discretionary Block Data** = **`32012018174748767610`**<br>• **Encrypted PIN Block Data** = **`21364630BBCDED2A37D383C98BF987DF3D1C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`473181`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047318.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5569720710327060`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`473181`**<br>• **Approval Number** = **`WVOMY1`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-047318.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`1719U4B3`**<br>• **Software Version** = **`99X9GZKP`**<br>• **Firmware Version** = **`JT3B13P8`**<br>• **Sequence Number** = **`473182`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-047318.step3.totals.json line 5](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047318.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-047027 → TD-TC-047027.json<br>TC-047028 → TD-TC-047028.json<br>TC-047029 → TD-TC-047029.json<br>TC-047030 → TD-TC-047030.json<br>TC-047031 → TD-TC-047031.json<br>TC-047032 → TD-TC-047032.json<br>TC-047033 → TD-TC-047033.json<br>TC-047034 → TD-TC-047034.json<br>TC-047035 → TD-TC-047035.json<br>TC-047036 → TD-TC-047036.json<br>TC-047037 → TD-TC-047037.json<br>TC-047042 → TD-TC-047042.json<br>TC-047043 → TD-TC-047043.json<br>TC-047044 → TD-TC-047044.json<br>TC-047045 → TD-TC-047045.json<br>TC-047046 → TD-TC-047046.step1.purchase.json, TD-TC-047046.step2.reversal.json<br>TC-047047 → TD-TC-047047.step1.purchase.json, TD-TC-047047.step2.timeout-reversal.json<br>TC-047050 → TD-TC-047050.step1.purchase.json, TD-TC-047050.step2.timeout-reversal.json<br>TC-047051 → TD-TC-047051.step1.purchase.json, TD-TC-047051.step2.timeout-reversal.json<br>TC-047052 → TD-TC-047052.step1.purchase.json, TD-TC-047052.step2.timeout-reversal.json, TD-TC-047052.step3.timeout-reversal.json, TD-TC-047052.step4.timeout-reversal.json<br>TC-047053 → TD-TC-047053.step1.purchase.json, TD-TC-047053.step2.reversal.json, TD-TC-047053.step3.totals.json<br>TC-047054 → TD-TC-047054.step1.purchase.json, TD-TC-047054.step2.totals.json<br>TC-047055 → TD-TC-047055.json<br>TC-047056 → TD-TC-047056.json<br>TC-047057 → TD-TC-047057.json<br>TC-047058 → TD-TC-047058.json<br>TC-047059 → TD-TC-047059.json<br>TC-047060 → TD-TC-047060.json<br>TC-047062 → TD-TC-047062.json<br>TC-047063 → TD-TC-047063.json<br>TC-047064 → TD-TC-047064.json<br>TC-047065 → TD-TC-047065.json<br>TC-047066 → TD-TC-047066.json<br>TC-047067 → TD-TC-047067.json<br>TC-047068 → TD-TC-047068.json<br>TC-047069 → TD-TC-047069.json<br>TC-047070 → TD-TC-047070.json<br>TC-047071 → TD-TC-047071.json<br>TC-047072 → TD-TC-047072.json<br>TC-047073 → TD-TC-047073.json<br>TC-047074 → TD-TC-047074.json<br>TC-047079 → TD-TC-047079.json<br>TC-047080 → TD-TC-047080.json<br>TC-047081 → TD-TC-047081.json<br>TC-047082 → TD-TC-047082.json<br>TC-047083 → TD-TC-047083.json<br>TC-047084 → TD-TC-047084.step1.purchase.json, TD-TC-047084.step2.reversal.json<br>TC-047085 → TD-TC-047085.step1.purchase.json, TD-TC-047085.step2.timeout-reversal.json<br>TC-047088 → TD-TC-047088.step1.purchase.json, TD-TC-047088.step2.timeout-reversal.json<br>TC-047089 → TD-TC-047089.step1.purchase.json, TD-TC-047089.step2.timeout-reversal.json<br>TC-047090 → TD-TC-047090.step1.purchase.json, TD-TC-047090.step2.timeout-reversal.json, TD-TC-047090.step3.timeout-reversal.json, TD-TC-047090.step4.timeout-reversal.json<br>TC-047091 → TD-TC-047091.step1.purchase.json, TD-TC-047091.step2.reversal.json, TD-TC-047091.step3.totals.json<br>TC-047092 → TD-TC-047092.step1.purchase.json, TD-TC-047092.step2.totals.json<br>TC-047093 → TD-TC-047093.json<br>TC-047094 → TD-TC-047094.json<br>TC-047095 → TD-TC-047095.json<br>TC-047096 → TD-TC-047096.json<br>TC-047098 → TD-TC-047098.json<br>TC-047099 → TD-TC-047099.step1.purchase.json, TD-TC-047099.step2.reversal.json<br>TC-047100 → TD-TC-047100.json<br>TC-047102 → TD-TC-047102.json<br>TC-047103 → TD-TC-047103.json<br>TC-047104 → TD-TC-047104.json<br>TC-047105 → TD-TC-047105.json<br>TC-047107 → TD-TC-047107.json<br>TC-047108 → TD-TC-047108.json<br>TC-047109 → TD-TC-047109.json<br>TC-047110 → TD-TC-047110.json<br>TC-047115 → TD-TC-047115.json<br>TC-047117 → TD-TC-047117.json<br>TC-047118 → TD-TC-047118.json<br>TC-047119 → TD-TC-047119.step1.purchase.json, TD-TC-047119.step2.reversal.json<br>TC-047120 → TD-TC-047120.step1.purchase.json, TD-TC-047120.step2.timeout-reversal.json<br>TC-047123 → TD-TC-047123.step1.purchase.json, TD-TC-047123.step2.timeout-reversal.json<br>TC-047124 → TD-TC-047124.step1.purchase.json, TD-TC-047124.step2.timeout-reversal.json<br>TC-047125 → TD-TC-047125.step1.purchase.json, TD-TC-047125.step2.timeout-reversal.json, TD-TC-047125.step3.timeout-reversal.json, TD-TC-047125.step4.timeout-reversal.json<br>TC-047126 → TD-TC-047126.step1.purchase.json, TD-TC-047126.step2.reversal.json, TD-TC-047126.step3.totals.json<br>TC-047127 → TD-TC-047127.step1.purchase.json, TD-TC-047127.step2.totals.json<br>TC-047129 → TD-TC-047129.json<br>TC-047130 → TD-TC-047130.json<br>TC-047133 → TD-TC-047133.json<br>TC-047134 → TD-TC-047134.json<br>TC-047135 → TD-TC-047135.json<br>TC-047137 → TD-TC-047137.json<br>TC-047138 → TD-TC-047138.json<br>TC-047139 → TD-TC-047139.json<br>TC-047141 → TD-TC-047141.json<br>TC-047142 → TD-TC-047142.json<br>TC-047143 → TD-TC-047143.json<br>TC-047144 → TD-TC-047144.json<br>TC-047146 → TD-TC-047146.json<br>TC-047147 → TD-TC-047147.json<br>TC-047148 → TD-TC-047148.json<br>TC-047149 → TD-TC-047149.json<br>TC-047154 → TD-TC-047154.json<br>TC-047156 → TD-TC-047156.json<br>TC-047157 → TD-TC-047157.json<br>TC-047158 → TD-TC-047158.step1.purchase.json, TD-TC-047158.step2.reversal.json<br>TC-047159 → TD-TC-047159.step1.purchase.json, TD-TC-047159.step2.timeout-reversal.json<br>TC-047162 → TD-TC-047162.step1.purchase.json, TD-TC-047162.step2.timeout-reversal.json<br>TC-047163 → TD-TC-047163.step1.purchase.json, TD-TC-047163.step2.timeout-reversal.json<br>TC-047164 → TD-TC-047164.step1.purchase.json, TD-TC-047164.step2.timeout-reversal.json, TD-TC-047164.step3.timeout-reversal.json, TD-TC-047164.step4.timeout-reversal.json<br>TC-047165 → TD-TC-047165.step1.purchase.json, TD-TC-047165.step2.reversal.json, TD-TC-047165.step3.totals.json<br>TC-047166 → TD-TC-047166.step1.purchase.json, TD-TC-047166.step2.totals.json<br>TC-047168 → TD-TC-047168.json<br>TC-047169 → TD-TC-047169.json<br>TC-047172 → TD-TC-047172.json<br>TC-047174 → TD-TC-047174.json<br>TC-047175 → TD-TC-047175.json<br>TC-047176 → TD-TC-047176.json<br>TC-047177 → TD-TC-047177.json<br>TC-047179 → TD-TC-047179.json<br>TC-047180 → TD-TC-047180.json<br>TC-047181 → TD-TC-047181.json<br>TC-047182 → TD-TC-047182.json<br>TC-047187 → TD-TC-047187.json<br>TC-047189 → TD-TC-047189.json<br>TC-047190 → TD-TC-047190.json<br>TC-047191 → TD-TC-047191.step1.purchase.json, TD-TC-047191.step2.reversal.json<br>TC-047192 → TD-TC-047192.step1.purchase.json, TD-TC-047192.step2.timeout-reversal.json<br>TC-047195 → TD-TC-047195.step1.purchase.json, TD-TC-047195.step2.timeout-reversal.json<br>TC-047196 → TD-TC-047196.step1.purchase.json, TD-TC-047196.step2.timeout-reversal.json<br>TC-047197 → TD-TC-047197.step1.purchase.json, TD-TC-047197.step2.timeout-reversal.json, TD-TC-047197.step3.timeout-reversal.json, TD-TC-047197.step4.timeout-reversal.json<br>TC-047198 → TD-TC-047198.step1.purchase.json, TD-TC-047198.step2.reversal.json, TD-TC-047198.step3.totals.json<br>TC-047199 → TD-TC-047199.step1.purchase.json, TD-TC-047199.step2.totals.json<br>TC-047201 → TD-TC-047201.json<br>TC-047202 → TD-TC-047202.json<br>TC-047205 → TD-TC-047205.json<br>TC-047207 → TD-TC-047207.json<br>TC-047208 → TD-TC-047208.json<br>TC-047209 → TD-TC-047209.json<br>TC-047210 → TD-TC-047210.json<br>TC-047212 → TD-TC-047212.json<br>TC-047213 → TD-TC-047213.json<br>TC-047214 → TD-TC-047214.json<br>TC-047215 → TD-TC-047215.json<br>TC-047220 → TD-TC-047220.json<br>TC-047222 → TD-TC-047222.json<br>TC-047223 → TD-TC-047223.json<br>TC-047224 → TD-TC-047224.step1.purchase.json, TD-TC-047224.step2.reversal.json<br>TC-047225 → TD-TC-047225.step1.purchase.json, TD-TC-047225.step2.timeout-reversal.json<br>TC-047228 → TD-TC-047228.step1.purchase.json, TD-TC-047228.step2.timeout-reversal.json<br>TC-047229 → TD-TC-047229.step1.purchase.json, TD-TC-047229.step2.timeout-reversal.json<br>TC-047230 → TD-TC-047230.step1.purchase.json, TD-TC-047230.step2.timeout-reversal.json, TD-TC-047230.step3.timeout-reversal.json, TD-TC-047230.step4.timeout-reversal.json<br>TC-047231 → TD-TC-047231.step1.purchase.json, TD-TC-047231.step2.reversal.json, TD-TC-047231.step3.totals.json<br>TC-047232 → TD-TC-047232.step1.purchase.json, TD-TC-047232.step2.totals.json<br>TC-047234 → TD-TC-047234.json<br>TC-047235 → TD-TC-047235.json<br>TC-047238 → TD-TC-047238.json<br>TC-047240 → TD-TC-047240.json<br>TC-047241 → TD-TC-047241.json<br>TC-047242 → TD-TC-047242.json<br>TC-047243 → TD-TC-047243.json<br>TC-047245 → TD-TC-047245.json<br>TC-047246 → TD-TC-047246.json<br>TC-047247 → TD-TC-047247.json<br>TC-047248 → TD-TC-047248.json<br>TC-047253 → TD-TC-047253.json<br>TC-047254 → TD-TC-047254.json<br>TC-047255 → TD-TC-047255.json<br>TC-047256 → TD-TC-047256.step1.purchase.json, TD-TC-047256.step2.reversal.json<br>TC-047257 → TD-TC-047257.step1.purchase.json, TD-TC-047257.step2.timeout-reversal.json<br>TC-047260 → TD-TC-047260.step1.purchase.json, TD-TC-047260.step2.timeout-reversal.json<br>TC-047261 → TD-TC-047261.step1.purchase.json, TD-TC-047261.step2.timeout-reversal.json<br>TC-047262 → TD-TC-047262.step1.purchase.json, TD-TC-047262.step2.timeout-reversal.json, TD-TC-047262.step3.timeout-reversal.json, TD-TC-047262.step4.timeout-reversal.json<br>TC-047263 → TD-TC-047263.step1.purchase.json, TD-TC-047263.step2.reversal.json, TD-TC-047263.step3.totals.json<br>TC-047264 → TD-TC-047264.step1.purchase.json, TD-TC-047264.step2.totals.json<br>TC-047265 → TD-TC-047265.json<br>TC-047266 → TD-TC-047266.json<br>TC-047270 → TD-TC-047270.json<br>TC-047271 → TD-TC-047271.json<br>TC-047273 → TD-TC-047273.json<br>TC-047274 → TD-TC-047274.json<br>TC-047275 → TD-TC-047275.json<br>TC-047276 → TD-TC-047276.json<br>TC-047278 → TD-TC-047278.json<br>TC-047279 → TD-TC-047279.json<br>TC-047280 → TD-TC-047280.json<br>TC-047281 → TD-TC-047281.json<br>TC-047286 → TD-TC-047286.json<br>TC-047288 → TD-TC-047288.json<br>TC-047289 → TD-TC-047289.json<br>TC-047290 → TD-TC-047290.step1.purchase.json, TD-TC-047290.step2.reversal.json<br>TC-047291 → TD-TC-047291.step1.purchase.json, TD-TC-047291.step2.timeout-reversal.json<br>TC-047294 → TD-TC-047294.step1.purchase.json, TD-TC-047294.step2.timeout-reversal.json<br>TC-047295 → TD-TC-047295.step1.purchase.json, TD-TC-047295.step2.timeout-reversal.json<br>TC-047296 → TD-TC-047296.step1.purchase.json, TD-TC-047296.step2.timeout-reversal.json, TD-TC-047296.step3.timeout-reversal.json, TD-TC-047296.step4.timeout-reversal.json<br>TC-047297 → TD-TC-047297.step1.purchase.json, TD-TC-047297.step2.reversal.json, TD-TC-047297.step3.totals.json<br>TC-047298 → TD-TC-047298.step1.purchase.json, TD-TC-047298.step2.totals.json<br>TC-047300 → TD-TC-047300.json<br>TC-047301 → TD-TC-047301.json<br>TC-047304 → TD-TC-047304.json<br>TC-047307 → TD-TC-047307.step1.return.json, TD-TC-047307.step2.void-return.json<br>TC-047309 → TD-TC-047309.step1.return.json, TD-TC-047309.step2.void-return.json, TD-TC-047309.step3.totals.json<br>TC-047310 → TD-TC-047310.step1.return.json, TD-TC-047310.step2.totals.json<br>TC-047311 → TD-TC-047311.json<br>TC-047313 → TD-TC-047313.json<br>TC-047316 → TD-TC-047316.step1.return.json, TD-TC-047316.step2.void-return.json<br>TC-047318 → TD-TC-047318.step1.return.json, TD-TC-047318.step2.void-return.json, TD-TC-047318.step3.totals.json<br>TC-047319 → TD-TC-047319.step1.return.json, TD-TC-047319.step2.totals.json<br>TC-047320 → TD-TC-047320.json<br>TC-047322 → TD-TC-047322.step1.return.json, TD-TC-047322.step2.void-return.json<br>TC-047323 → TD-TC-047323.json<br>TC-047326 → TD-TC-047326.step1.return.json, TD-TC-047326.step2.void-return.json<br>TC-047328 → TD-TC-047328.step1.return.json, TD-TC-047328.step2.void-return.json, TD-TC-047328.step3.totals.json<br>TC-047329 → TD-TC-047329.step1.return.json, TD-TC-047329.step2.totals.json<br>TC-047331 → TD-TC-047331.json<br>TC-047334 → TD-TC-047334.step1.return.json, TD-TC-047334.step2.void-return.json<br>TC-047336 → TD-TC-047336.step1.return.json, TD-TC-047336.step2.void-return.json, TD-TC-047336.step3.totals.json<br>TC-047337 → TD-TC-047337.step1.return.json, TD-TC-047337.step2.totals.json<br>TC-047339 → TD-TC-047339.json<br>TC-047342 → TD-TC-047342.step1.return.json, TD-TC-047342.step2.void-return.json<br>TC-047344 → TD-TC-047344.step1.return.json, TD-TC-047344.step2.void-return.json, TD-TC-047344.step3.totals.json<br>TC-047345 → TD-TC-047345.step1.return.json, TD-TC-047345.step2.totals.json<br>TC-047347 → TD-TC-047347.json<br>TC-047350 → TD-TC-047350.step1.return.json, TD-TC-047350.step2.void-return.json<br>TC-047352 → TD-TC-047352.step1.return.json, TD-TC-047352.step2.void-return.json, TD-TC-047352.step3.totals.json<br>TC-047353 → TD-TC-047353.step1.return.json, TD-TC-047353.step2.totals.json<br>TC-047355 → TD-TC-047355.json<br>TC-047358 → TD-TC-047358.step1.return.json, TD-TC-047358.step2.void-return.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047361 → TD-TC-047361.step1.return.json, TD-TC-047361.step2.totals.json<br>TC-047363 → TD-TC-047363.json<br>TC-047366 → TD-TC-047366.step1.return.json, TD-TC-047366.step2.void-return.json<br>TC-047368 → TD-TC-047368.step1.return.json, TD-TC-047368.step2.void-return.json, TD-TC-047368.step3.totals.json<br>TC-047369 → TD-TC-047369.step1.return.json, TD-TC-047369.step2.totals.json<br>TC-047371 → TD-TC-047371.json<br>TC-047372 → TD-TC-047372.step1.balance-inquiry.json, TD-TC-047372.step2.totals.json<br>TC-047373 → TD-TC-047373.json<br>TC-047375 → TD-TC-047375.json<br>TC-047376 → TD-TC-047376.step1.balance-inquiry.json, TD-TC-047376.step2.totals.json<br>TC-047377 → TD-TC-047377.json<br>TC-047379 → TD-TC-047379.json<br>TC-047380 → TD-TC-047380.step1.balance-inquiry.json, TD-TC-047380.step2.totals.json<br>TC-047382 → TD-TC-047382.json<br>TC-047383 → TD-TC-047383.step1.balance-inquiry.json, TD-TC-047383.step2.totals.json<br>TC-047385 → TD-TC-047385.json<br>TC-047386 → TD-TC-047386.step1.balance-inquiry.json, TD-TC-047386.step2.totals.json<br>TC-047388 → TD-TC-047388.json<br>TC-047389 → TD-TC-047389.step1.balance-inquiry.json, TD-TC-047389.step2.totals.json<br>TC-047391 → TD-TC-047391.json<br>TC-047392 → TD-TC-047392.step1.balance-inquiry.json, TD-TC-047392.step2.totals.json<br>TC-047394 → TD-TC-047394.json<br>TC-047395 → TD-TC-047395.step1.balance-inquiry.json, TD-TC-047395.step2.totals.json<br>TC-047397 → TD-TC-047397.json<br>TC-047398 → TD-TC-047398.json<br>TC-047399 → TD-TC-047399.json<br>TC-047400 → TD-TC-047400.json<br>TC-047401 → TD-TC-047401.json<br>TC-047402 → TD-TC-047402.json<br>TC-047403 → TD-TC-047403.json<br>TC-047404 → TD-TC-047404.json<br>TC-047406 → TD-TC-047406.json<br>TC-047407 → TD-TC-047407.json<br>TC-047409 → TD-TC-047409.json<br>TC-047410 → TD-TC-047410.json<br>TC-047412 → TD-TC-047412.json<br>TC-047414 → TD-TC-047414.json<br>TC-047416 → TD-TC-047416.json<br>TC-047418 → TD-TC-047418.json<br>TC-047420 → TD-TC-047420.json<br>TC-047421 → TD-TC-047421.json<br>TC-047422 → TD-TC-047422.json<br>TC-047423 → TD-TC-047423.json<br>TC-047424 → TD-TC-047424.json<br>TC-047425 → TD-TC-047425.json<br>TC-047426 → TD-TC-047426.json<br>TC-047427 → TD-TC-047427.json<br>TC-047428 → TD-TC-047428.json<br>TC-047429 → TD-TC-047429.json<br>TC-047430 → TD-TC-047430.json<br>TC-047431 → TD-TC-047431.json<br>TC-047432 → TD-TC-047432.json<br>TC-047433 → TD-TC-047433.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-047026.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047027** (BR86_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-047027.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5532564781143772`**<br>• **Card Discretionary Block Data** = **`27032016820952294410`**<br>• **Encrypted PIN Block Data** = **`AC95584AB0D3A6B62F2214F0B0C86099816A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-047027.json line 10](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047027.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-047054 → TD-TC-047054.step1.purchase.json, TD-TC-047054.step2.totals.json<br>TC-047092 → TD-TC-047092.step1.purchase.json, TD-TC-047092.step2.totals.json<br>TC-047127 → TD-TC-047127.step1.purchase.json, TD-TC-047127.step2.totals.json<br>TC-047166 → TD-TC-047166.step1.purchase.json, TD-TC-047166.step2.totals.json<br>TC-047199 → TD-TC-047199.step1.purchase.json, TD-TC-047199.step2.totals.json<br>TC-047232 → TD-TC-047232.step1.purchase.json, TD-TC-047232.step2.totals.json<br>TC-047264 → TD-TC-047264.step1.purchase.json, TD-TC-047264.step2.totals.json<br>TC-047298 → TD-TC-047298.step1.purchase.json, TD-TC-047298.step2.totals.json<br>TC-047309 → TD-TC-047309.step1.return.json, TD-TC-047309.step2.void-return.json, TD-TC-047309.step3.totals.json<br>TC-047310 → TD-TC-047310.step1.return.json, TD-TC-047310.step2.totals.json<br>TC-047318 → TD-TC-047318.step1.return.json, TD-TC-047318.step2.void-return.json, TD-TC-047318.step3.totals.json<br>TC-047319 → TD-TC-047319.step1.return.json, TD-TC-047319.step2.totals.json<br>TC-047328 → TD-TC-047328.step1.return.json, TD-TC-047328.step2.void-return.json, TD-TC-047328.step3.totals.json<br>TC-047329 → TD-TC-047329.step1.return.json, TD-TC-047329.step2.totals.json<br>TC-047336 → TD-TC-047336.step1.return.json, TD-TC-047336.step2.void-return.json, TD-TC-047336.step3.totals.json<br>TC-047337 → TD-TC-047337.step1.return.json, TD-TC-047337.step2.totals.json<br>TC-047344 → TD-TC-047344.step1.return.json, TD-TC-047344.step2.void-return.json, TD-TC-047344.step3.totals.json<br>TC-047345 → TD-TC-047345.step1.return.json, TD-TC-047345.step2.totals.json<br>TC-047352 → TD-TC-047352.step1.return.json, TD-TC-047352.step2.void-return.json, TD-TC-047352.step3.totals.json<br>TC-047353 → TD-TC-047353.step1.return.json, TD-TC-047353.step2.totals.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047361 → TD-TC-047361.step1.return.json, TD-TC-047361.step2.totals.json<br>TC-047368 → TD-TC-047368.step1.return.json, TD-TC-047368.step2.void-return.json, TD-TC-047368.step3.totals.json<br>TC-047369 → TD-TC-047369.step1.return.json, TD-TC-047369.step2.totals.json<br>TC-047372 → TD-TC-047372.step1.balance-inquiry.json, TD-TC-047372.step2.totals.json<br>TC-047376 → TD-TC-047376.step1.balance-inquiry.json, TD-TC-047376.step2.totals.json<br>TC-047380 → TD-TC-047380.step1.balance-inquiry.json, TD-TC-047380.step2.totals.json<br>TC-047383 → TD-TC-047383.step1.balance-inquiry.json, TD-TC-047383.step2.totals.json<br>TC-047386 → TD-TC-047386.step1.balance-inquiry.json, TD-TC-047386.step2.totals.json<br>TC-047389 → TD-TC-047389.step1.balance-inquiry.json, TD-TC-047389.step2.totals.json<br>TC-047392 → TD-TC-047392.step1.balance-inquiry.json, TD-TC-047392.step2.totals.json<br>TC-047395 → TD-TC-047395.step1.balance-inquiry.json, TD-TC-047395.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047054** (BR86_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-047054.step1.purchase.json`, `TD-TC-047054.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047054.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560935043628377`**<br>• **Card Discretionary Block Data** = **`30042018001624853610`**<br>• **Encrypted PIN Block Data** = **`8703E64E412DD1269374DC536D439BACEBEE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470541`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047054.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`LOKI1JEQ`**<br>• **Software Version** = **`3USZUGHM`**<br>• **Firmware Version** = **`P1LSMGPL`**<br>• **Sequence Number** = **`470542`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-047054.step2.totals.json line 20](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047054.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-047238 → TD-TC-047238.json<br>TC-047240 → TD-TC-047240.json<br>TC-047241 → TD-TC-047241.json<br>TC-047242 → TD-TC-047242.json<br>TC-047243 → TD-TC-047243.json<br>TC-047245 → TD-TC-047245.json<br>TC-047246 → TD-TC-047246.json<br>TC-047247 → TD-TC-047247.json<br>TC-047248 → TD-TC-047248.json<br>TC-047253 → TD-TC-047253.json<br>TC-047254 → TD-TC-047254.json<br>TC-047255 → TD-TC-047255.json<br>TC-047256 → TD-TC-047256.step1.purchase.json, TD-TC-047256.step2.reversal.json<br>TC-047257 → TD-TC-047257.step1.purchase.json, TD-TC-047257.step2.timeout-reversal.json<br>TC-047260 → TD-TC-047260.step1.purchase.json, TD-TC-047260.step2.timeout-reversal.json<br>TC-047261 → TD-TC-047261.step1.purchase.json, TD-TC-047261.step2.timeout-reversal.json<br>TC-047262 → TD-TC-047262.step1.purchase.json, TD-TC-047262.step2.timeout-reversal.json, TD-TC-047262.step3.timeout-reversal.json, TD-TC-047262.step4.timeout-reversal.json<br>TC-047263 → TD-TC-047263.step1.purchase.json, TD-TC-047263.step2.reversal.json, TD-TC-047263.step3.totals.json<br>TC-047264 → TD-TC-047264.step1.purchase.json, TD-TC-047264.step2.totals.json<br>TC-047265 → TD-TC-047265.json<br>TC-047266 → TD-TC-047266.json<br>TC-047270 → TD-TC-047270.json<br>TC-047355 → TD-TC-047355.json<br>TC-047358 → TD-TC-047358.step1.return.json, TD-TC-047358.step2.void-return.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047361 → TD-TC-047361.step1.return.json, TD-TC-047361.step2.totals.json<br>TC-047391 → TD-TC-047391.json<br>TC-047392 → TD-TC-047392.step1.balance-inquiry.json, TD-TC-047392.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5563197396935282`**<br>• **Card Discretionary Block Data** = **`0831`**<br>• **Encrypted PIN Block Data** = **`EFD3DC9FEF77415000C0AD9E6F0B46AF2BEB`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`472381`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-047238.json line 27](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047238.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047137 → TD-TC-047137.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047137** (BR86_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-047137.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5533747049942841`**<br>• **Card Discretionary Block Data** = **`2708`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`471371`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-047137.json line 23](<../../../../30_11_11_full_run/eds_ebt/test_data/TD-TC-047137.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047435 → TD-TC-047435.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-047136.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047435** (BR86_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-047435.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560867002963026`**<br>• **Card Discretionary Block Data** = **`28072019842280809110`**<br>• **Encrypted PIN Block Data** = **`38155ACDB7D206E8CAF2954B229B8D29D8F7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474351`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/eds_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-047046 → TD-TC-047046.step1.purchase.json, TD-TC-047046.step2.reversal.json<br>TC-047047 → TD-TC-047047.step1.purchase.json, TD-TC-047047.step2.timeout-reversal.json<br>TC-047048 → TD-TC-047048.step1.purchase.json, TD-TC-047048.step2.timeout-reversal.json, TD-TC-047048.step3.timeout-reversal.json<br>TC-047050 → TD-TC-047050.step1.purchase.json, TD-TC-047050.step2.timeout-reversal.json<br>TC-047051 → TD-TC-047051.step1.purchase.json, TD-TC-047051.step2.timeout-reversal.json<br>TC-047052 → TD-TC-047052.step1.purchase.json, TD-TC-047052.step2.timeout-reversal.json, TD-TC-047052.step3.timeout-reversal.json, TD-TC-047052.step4.timeout-reversal.json<br>TC-047053 → TD-TC-047053.step1.purchase.json, TD-TC-047053.step2.reversal.json, TD-TC-047053.step3.totals.json<br>TC-047084 → TD-TC-047084.step1.purchase.json, TD-TC-047084.step2.reversal.json<br>TC-047085 → TD-TC-047085.step1.purchase.json, TD-TC-047085.step2.timeout-reversal.json<br>TC-047086 → TD-TC-047086.step1.purchase.json, TD-TC-047086.step2.timeout-reversal.json, TD-TC-047086.step3.timeout-reversal.json<br>TC-047088 → TD-TC-047088.step1.purchase.json, TD-TC-047088.step2.timeout-reversal.json<br>TC-047089 → TD-TC-047089.step1.purchase.json, TD-TC-047089.step2.timeout-reversal.json<br>TC-047090 → TD-TC-047090.step1.purchase.json, TD-TC-047090.step2.timeout-reversal.json, TD-TC-047090.step3.timeout-reversal.json, TD-TC-047090.step4.timeout-reversal.json<br>TC-047091 → TD-TC-047091.step1.purchase.json, TD-TC-047091.step2.reversal.json, TD-TC-047091.step3.totals.json<br>TC-047099 → TD-TC-047099.step1.purchase.json, TD-TC-047099.step2.reversal.json<br>TC-047119 → TD-TC-047119.step1.purchase.json, TD-TC-047119.step2.reversal.json<br>TC-047120 → TD-TC-047120.step1.purchase.json, TD-TC-047120.step2.timeout-reversal.json<br>TC-047121 → TD-TC-047121.step1.purchase.json, TD-TC-047121.step2.timeout-reversal.json, TD-TC-047121.step3.timeout-reversal.json<br>TC-047123 → TD-TC-047123.step1.purchase.json, TD-TC-047123.step2.timeout-reversal.json<br>TC-047124 → TD-TC-047124.step1.purchase.json, TD-TC-047124.step2.timeout-reversal.json<br>TC-047125 → TD-TC-047125.step1.purchase.json, TD-TC-047125.step2.timeout-reversal.json, TD-TC-047125.step3.timeout-reversal.json, TD-TC-047125.step4.timeout-reversal.json<br>TC-047126 → TD-TC-047126.step1.purchase.json, TD-TC-047126.step2.reversal.json, TD-TC-047126.step3.totals.json<br>TC-047138 → TD-TC-047138.json<br>TC-047158 → TD-TC-047158.step1.purchase.json, TD-TC-047158.step2.reversal.json<br>TC-047159 → TD-TC-047159.step1.purchase.json, TD-TC-047159.step2.timeout-reversal.json<br>TC-047160 → TD-TC-047160.step1.purchase.json, TD-TC-047160.step2.timeout-reversal.json, TD-TC-047160.step3.timeout-reversal.json<br>TC-047162 → TD-TC-047162.step1.purchase.json, TD-TC-047162.step2.timeout-reversal.json<br>TC-047163 → TD-TC-047163.step1.purchase.json, TD-TC-047163.step2.timeout-reversal.json<br>TC-047164 → TD-TC-047164.step1.purchase.json, TD-TC-047164.step2.timeout-reversal.json, TD-TC-047164.step3.timeout-reversal.json, TD-TC-047164.step4.timeout-reversal.json<br>TC-047165 → TD-TC-047165.step1.purchase.json, TD-TC-047165.step2.reversal.json, TD-TC-047165.step3.totals.json<br>TC-047191 → TD-TC-047191.step1.purchase.json, TD-TC-047191.step2.reversal.json<br>TC-047192 → TD-TC-047192.step1.purchase.json, TD-TC-047192.step2.timeout-reversal.json<br>TC-047193 → TD-TC-047193.step1.purchase.json, TD-TC-047193.step2.timeout-reversal.json, TD-TC-047193.step3.timeout-reversal.json<br>TC-047195 → TD-TC-047195.step1.purchase.json, TD-TC-047195.step2.timeout-reversal.json<br>TC-047196 → TD-TC-047196.step1.purchase.json, TD-TC-047196.step2.timeout-reversal.json<br>TC-047197 → TD-TC-047197.step1.purchase.json, TD-TC-047197.step2.timeout-reversal.json, TD-TC-047197.step3.timeout-reversal.json, TD-TC-047197.step4.timeout-reversal.json<br>TC-047198 → TD-TC-047198.step1.purchase.json, TD-TC-047198.step2.reversal.json, TD-TC-047198.step3.totals.json<br>TC-047224 → TD-TC-047224.step1.purchase.json, TD-TC-047224.step2.reversal.json<br>TC-047225 → TD-TC-047225.step1.purchase.json, TD-TC-047225.step2.timeout-reversal.json<br>TC-047226 → TD-TC-047226.step1.purchase.json, TD-TC-047226.step2.timeout-reversal.json, TD-TC-047226.step3.timeout-reversal.json<br>TC-047228 → TD-TC-047228.step1.purchase.json, TD-TC-047228.step2.timeout-reversal.json<br>TC-047229 → TD-TC-047229.step1.purchase.json, TD-TC-047229.step2.timeout-reversal.json<br>TC-047230 → TD-TC-047230.step1.purchase.json, TD-TC-047230.step2.timeout-reversal.json, TD-TC-047230.step3.timeout-reversal.json, TD-TC-047230.step4.timeout-reversal.json<br>TC-047231 → TD-TC-047231.step1.purchase.json, TD-TC-047231.step2.reversal.json, TD-TC-047231.step3.totals.json<br>TC-047256 → TD-TC-047256.step1.purchase.json, TD-TC-047256.step2.reversal.json<br>TC-047257 → TD-TC-047257.step1.purchase.json, TD-TC-047257.step2.timeout-reversal.json<br>TC-047258 → TD-TC-047258.step1.purchase.json, TD-TC-047258.step2.timeout-reversal.json, TD-TC-047258.step3.timeout-reversal.json<br>TC-047260 → TD-TC-047260.step1.purchase.json, TD-TC-047260.step2.timeout-reversal.json<br>TC-047261 → TD-TC-047261.step1.purchase.json, TD-TC-047261.step2.timeout-reversal.json<br>TC-047262 → TD-TC-047262.step1.purchase.json, TD-TC-047262.step2.timeout-reversal.json, TD-TC-047262.step3.timeout-reversal.json, TD-TC-047262.step4.timeout-reversal.json<br>TC-047263 → TD-TC-047263.step1.purchase.json, TD-TC-047263.step2.reversal.json, TD-TC-047263.step3.totals.json<br>TC-047290 → TD-TC-047290.step1.purchase.json, TD-TC-047290.step2.reversal.json<br>TC-047291 → TD-TC-047291.step1.purchase.json, TD-TC-047291.step2.timeout-reversal.json<br>TC-047292 → TD-TC-047292.step1.purchase.json, TD-TC-047292.step2.timeout-reversal.json, TD-TC-047292.step3.timeout-reversal.json<br>TC-047294 → TD-TC-047294.step1.purchase.json, TD-TC-047294.step2.timeout-reversal.json<br>TC-047295 → TD-TC-047295.step1.purchase.json, TD-TC-047295.step2.timeout-reversal.json<br>TC-047296 → TD-TC-047296.step1.purchase.json, TD-TC-047296.step2.timeout-reversal.json, TD-TC-047296.step3.timeout-reversal.json, TD-TC-047296.step4.timeout-reversal.json<br>TC-047297 → TD-TC-047297.step1.purchase.json, TD-TC-047297.step2.reversal.json, TD-TC-047297.step3.totals.json<br>TC-047304 → TD-TC-047304.json<br>TC-047305 → TD-TC-047305.step1.return.json, TD-TC-047305.step2.void-return.json<br>TC-047306 → TD-TC-047306.step1.return.json, TD-TC-047306.step2.void-return.json<br>TC-047307 → TD-TC-047307.step1.return.json, TD-TC-047307.step2.void-return.json<br>TC-047308 → TD-TC-047308.step1.return.json, TD-TC-047308.step2.void-return.json, TD-TC-047308.step3.void-return.json<br>TC-047309 → TD-TC-047309.step1.return.json, TD-TC-047309.step2.void-return.json, TD-TC-047309.step3.totals.json<br>TC-047310 → TD-TC-047310.step1.return.json, TD-TC-047310.step2.totals.json<br>TC-047311 → TD-TC-047311.json<br>TC-047313 → TD-TC-047313.json<br>TC-047314 → TD-TC-047314.step1.return.json, TD-TC-047314.step2.void-return.json<br>TC-047315 → TD-TC-047315.step1.return.json, TD-TC-047315.step2.void-return.json<br>TC-047316 → TD-TC-047316.step1.return.json, TD-TC-047316.step2.void-return.json<br>TC-047317 → TD-TC-047317.step1.return.json, TD-TC-047317.step2.void-return.json, TD-TC-047317.step3.void-return.json<br>TC-047318 → TD-TC-047318.step1.return.json, TD-TC-047318.step2.void-return.json, TD-TC-047318.step3.totals.json<br>TC-047319 → TD-TC-047319.step1.return.json, TD-TC-047319.step2.totals.json<br>TC-047320 → TD-TC-047320.json<br>TC-047322 → TD-TC-047322.step1.return.json, TD-TC-047322.step2.void-return.json<br>TC-047323 → TD-TC-047323.json<br>TC-047324 → TD-TC-047324.step1.return.json, TD-TC-047324.step2.void-return.json<br>TC-047325 → TD-TC-047325.step1.return.json, TD-TC-047325.step2.void-return.json<br>TC-047326 → TD-TC-047326.step1.return.json, TD-TC-047326.step2.void-return.json<br>TC-047327 → TD-TC-047327.step1.return.json, TD-TC-047327.step2.void-return.json, TD-TC-047327.step3.void-return.json<br>TC-047328 → TD-TC-047328.step1.return.json, TD-TC-047328.step2.void-return.json, TD-TC-047328.step3.totals.json<br>TC-047329 → TD-TC-047329.step1.return.json, TD-TC-047329.step2.totals.json<br>TC-047331 → TD-TC-047331.json<br>TC-047332 → TD-TC-047332.step1.return.json, TD-TC-047332.step2.void-return.json<br>TC-047333 → TD-TC-047333.step1.return.json, TD-TC-047333.step2.void-return.json<br>TC-047334 → TD-TC-047334.step1.return.json, TD-TC-047334.step2.void-return.json<br>TC-047335 → TD-TC-047335.step1.return.json, TD-TC-047335.step2.void-return.json, TD-TC-047335.step3.void-return.json<br>TC-047336 → TD-TC-047336.step1.return.json, TD-TC-047336.step2.void-return.json, TD-TC-047336.step3.totals.json<br>TC-047337 → TD-TC-047337.step1.return.json, TD-TC-047337.step2.totals.json<br>TC-047339 → TD-TC-047339.json<br>TC-047340 → TD-TC-047340.step1.return.json, TD-TC-047340.step2.void-return.json<br>TC-047341 → TD-TC-047341.step1.return.json, TD-TC-047341.step2.void-return.json<br>TC-047342 → TD-TC-047342.step1.return.json, TD-TC-047342.step2.void-return.json<br>TC-047343 → TD-TC-047343.step1.return.json, TD-TC-047343.step2.void-return.json, TD-TC-047343.step3.void-return.json<br>TC-047344 → TD-TC-047344.step1.return.json, TD-TC-047344.step2.void-return.json, TD-TC-047344.step3.totals.json<br>TC-047345 → TD-TC-047345.step1.return.json, TD-TC-047345.step2.totals.json<br>TC-047347 → TD-TC-047347.json<br>TC-047348 → TD-TC-047348.step1.return.json, TD-TC-047348.step2.void-return.json<br>TC-047349 → TD-TC-047349.step1.return.json, TD-TC-047349.step2.void-return.json<br>TC-047350 → TD-TC-047350.step1.return.json, TD-TC-047350.step2.void-return.json<br>TC-047351 → TD-TC-047351.step1.return.json, TD-TC-047351.step2.void-return.json, TD-TC-047351.step3.void-return.json<br>TC-047352 → TD-TC-047352.step1.return.json, TD-TC-047352.step2.void-return.json, TD-TC-047352.step3.totals.json<br>TC-047353 → TD-TC-047353.step1.return.json, TD-TC-047353.step2.totals.json<br>TC-047355 → TD-TC-047355.json<br>TC-047356 → TD-TC-047356.step1.return.json, TD-TC-047356.step2.void-return.json<br>TC-047357 → TD-TC-047357.step1.return.json, TD-TC-047357.step2.void-return.json<br>TC-047358 → TD-TC-047358.step1.return.json, TD-TC-047358.step2.void-return.json<br>TC-047359 → TD-TC-047359.step1.return.json, TD-TC-047359.step2.void-return.json, TD-TC-047359.step3.void-return.json<br>TC-047360 → TD-TC-047360.step1.return.json, TD-TC-047360.step2.void-return.json, TD-TC-047360.step3.totals.json<br>TC-047361 → TD-TC-047361.step1.return.json, TD-TC-047361.step2.totals.json<br>TC-047363 → TD-TC-047363.json<br>TC-047364 → TD-TC-047364.step1.return.json, TD-TC-047364.step2.void-return.json<br>TC-047365 → TD-TC-047365.step1.return.json, TD-TC-047365.step2.void-return.json<br>TC-047366 → TD-TC-047366.step1.return.json, TD-TC-047366.step2.void-return.json<br>TC-047367 → TD-TC-047367.step1.return.json, TD-TC-047367.step2.void-return.json, TD-TC-047367.step3.void-return.json<br>TC-047368 → TD-TC-047368.step1.return.json, TD-TC-047368.step2.void-return.json, TD-TC-047368.step3.totals.json<br>TC-047369 → TD-TC-047369.step1.return.json, TD-TC-047369.step2.totals.json<br>TC-047371 → TD-TC-047371.json<br>TC-047372 → TD-TC-047372.step1.balance-inquiry.json, TD-TC-047372.step2.totals.json<br>TC-047373 → TD-TC-047373.json<br>TC-047375 → TD-TC-047375.json<br>TC-047376 → TD-TC-047376.step1.balance-inquiry.json, TD-TC-047376.step2.totals.json<br>TC-047377 → TD-TC-047377.json<br>TC-047379 → TD-TC-047379.json<br>TC-047380 → TD-TC-047380.step1.balance-inquiry.json, TD-TC-047380.step2.totals.json<br>TC-047382 → TD-TC-047382.json<br>TC-047383 → TD-TC-047383.step1.balance-inquiry.json, TD-TC-047383.step2.totals.json<br>TC-047385 → TD-TC-047385.json<br>TC-047386 → TD-TC-047386.step1.balance-inquiry.json, TD-TC-047386.step2.totals.json<br>TC-047388 → TD-TC-047388.json<br>TC-047389 → TD-TC-047389.step1.balance-inquiry.json, TD-TC-047389.step2.totals.json<br>TC-047391 → TD-TC-047391.json<br>TC-047392 → TD-TC-047392.step1.balance-inquiry.json, TD-TC-047392.step2.totals.json<br>TC-047394 → TD-TC-047394.json<br>TC-047395 → TD-TC-047395.step1.balance-inquiry.json, TD-TC-047395.step2.totals.json<br>TC-047405 → TD-TC-047405.step1.purchase.json, TD-TC-047405.step2.reversal.json, TD-TC-047405.step3.reversal.json<br>TC-047408 → TD-TC-047408.step1.purchase.json, TD-TC-047408.step2.reversal.json, TD-TC-047408.step3.reversal.json<br>TC-047411 → TD-TC-047411.step1.purchase.json, TD-TC-047411.step2.reversal.json, TD-TC-047411.step3.reversal.json<br>TC-047413 → TD-TC-047413.step1.purchase.json, TD-TC-047413.step2.reversal.json, TD-TC-047413.step3.reversal.json<br>TC-047415 → TD-TC-047415.step1.purchase.json, TD-TC-047415.step2.reversal.json, TD-TC-047415.step3.reversal.json<br>TC-047417 → TD-TC-047417.step1.purchase.json, TD-TC-047417.step2.reversal.json, TD-TC-047417.step3.reversal.json<br>TC-047419 → TD-TC-047419.step1.purchase.json, TD-TC-047419.step2.reversal.json, TD-TC-047419.step3.reversal.json<br>TC-047420 → TD-TC-047420.json<br>TC-047421 → TD-TC-047421.json<br>TC-047422 → TD-TC-047422.json<br>TC-047423 → TD-TC-047423.json<br>TC-047424 → TD-TC-047424.json<br>TC-047425 → TD-TC-047425.json<br>TC-047426 → TD-TC-047426.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047137.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047046** (BR86_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-047046.step1.purchase.json`, `TD-TC-047046.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047046.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533798028720914`**<br>• **Card Discretionary Block Data** = **`29042014836398010610`**<br>• **Encrypted PIN Block Data** = **`7BCA0BBB942C5CE99E0AC9B963C7419324A2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470461`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047046.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533798028720914`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470461`**<br>• **Approval Number** = **`NALBSI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/eds_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-047027 → TD-TC-047027.json<br>TC-047033 → TD-TC-047033.json<br>TC-047034 → TD-TC-047034.json<br>TC-047042 → TD-TC-047042.json<br>TC-047064 → TD-TC-047064.json<br>TC-047070 → TD-TC-047070.json<br>TC-047071 → TD-TC-047071.json<br>TC-047079 → TD-TC-047079.json<br>TC-047100 → TD-TC-047100.json<br>TC-047107 → TD-TC-047107.json<br>TC-047115 → TD-TC-047115.json<br>TC-047139 → TD-TC-047139.json<br>TC-047146 → TD-TC-047146.json<br>TC-047154 → TD-TC-047154.json<br>TC-047172 → TD-TC-047172.json<br>TC-047179 → TD-TC-047179.json<br>TC-047187 → TD-TC-047187.json<br>TC-047205 → TD-TC-047205.json<br>TC-047212 → TD-TC-047212.json<br>TC-047220 → TD-TC-047220.json<br>TC-047238 → TD-TC-047238.json<br>TC-047245 → TD-TC-047245.json<br>TC-047253 → TD-TC-047253.json<br>TC-047271 → TD-TC-047271.json<br>TC-047278 → TD-TC-047278.json<br>TC-047286 → TD-TC-047286.json<br>TC-047434 → TD-TC-047434.json<br>TC-047436 → TD-TC-047436.json<br>TC-047437 → TD-TC-047437.json<br>TC-047438 → TD-TC-047438.json<br>TC-047439 → TD-TC-047439.json<br>TC-047440 → TD-TC-047440.json<br>TC-047443 → TD-TC-047443.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047027** (BR86_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-047027.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532564781143772`**<br>• **Card Discretionary Block Data** = **`27032016820952294410`**<br>• **Encrypted PIN Block Data** = **`AC95584AB0D3A6B62F2214F0B0C86099816A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/eds_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047445 → TD-TC-047445.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047445** (BR86_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-047445.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560964632369771`**<br>• **Card Discretionary Block Data** = **`28032011114643183910`**<br>• **Encrypted PIN Block Data** = **`002B9844E175803977D743E7D1267CC4BCBD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/eds_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 034.**<br><br>Worklist main A7 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `1f4ae1fb`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/18)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 038.**<br><br>Worklist main A8 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `01d253ba`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/22)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 039.**<br><br>Worklist main A9 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `ab5366a2`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/26)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 044.**<br><br>Worklist main A10 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `036b0eca`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/25)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 045.**<br><br>Worklist main A11 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `102d6ee6`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/27)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 046.**<br><br>Worklist main A12 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `3db62c5f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/28)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 047.**<br><br>Worklist main A13 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `e5b24b00`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/30); EBT card` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-047238/047240/047241.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-047309`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): opened all three TD files and the totals sidecar of TC-047309 - CODE-RULE-052 gives no bucket effect for a Void of a Merchandise Return, so the expected totals after return + void are not decided by the rule.<br><br>**Action:** validator: leave out the EF bucket, grand total 00000000<br><br>**Recorded review:** `9dd67db6`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047309** (BR86_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-047309.step1.return.json`, `TD-TC-047309.step2.void-return.json`, `TD-TC-047309.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 after Return 1500 + Void of Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened all three TD files and the totals sidecar of TC-047309 - CODE-RULE-052 gives no bucket effect for a Void of a Merchandise Return, so the expected totals after return + void are not decided by the rule. ⚠️<br><br>**Step 4: Action.** validator: leave out the EF bucket, grand total 00000000

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-047137`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-047137 and its TD - several acceptable codes without a stated host setup (and an open SME question on EBT cancellation); per precedent NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `988574e8`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047137** (BR86_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-047137.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 1)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2; Cancellation on EBT flagged 'support to confirm'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-047137 and its TD - several acceptable codes without a stated host setup (and an open SME question on EBT cancellation); per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-047238`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-047238.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `f8745311`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047238** (BR86_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047238.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0831 with Table 005 entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-047238.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-047310`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened both TD files of TC-047310 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `75a6b0af`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047310** (BR86_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-047310.step1.return.json`, `TD-TC-047310.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened both TD files of TC-047310 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-047041 → TD-TC-047041.step1.purchase.json, TD-TC-047041.step2.timeout-reversal.json<br>TC-047076 → TD-TC-047076.step1.purchase.json, TD-TC-047076.step2.reversal.json<br>TC-047078 → TD-TC-047078.step1.purchase.json, TD-TC-047078.step2.timeout-reversal.json<br>TC-047112 → TD-TC-047112.step1.purchase.json, TD-TC-047112.step2.reversal.json<br>TC-047114 → TD-TC-047114.step1.purchase.json, TD-TC-047114.step2.timeout-reversal.json<br>TC-047151 → TD-TC-047151.step1.purchase.json, TD-TC-047151.step2.reversal.json<br>TC-047153 → TD-TC-047153.step1.purchase.json, TD-TC-047153.step2.timeout-reversal.json<br>TC-047184 → TD-TC-047184.step1.purchase.json, TD-TC-047184.step2.reversal.json<br>TC-047186 → TD-TC-047186.step1.purchase.json, TD-TC-047186.step2.timeout-reversal.json<br>TC-047217 → TD-TC-047217.step1.purchase.json, TD-TC-047217.step2.reversal.json<br>TC-047219 → TD-TC-047219.step1.purchase.json, TD-TC-047219.step2.timeout-reversal.json<br>TC-047250 → TD-TC-047250.step1.purchase.json, TD-TC-047250.step2.reversal.json<br>TC-047252 → TD-TC-047252.step1.purchase.json, TD-TC-047252.step2.timeout-reversal.json<br>TC-047283 → TD-TC-047283.step1.purchase.json, TD-TC-047283.step2.reversal.json<br>TC-047285 → TD-TC-047285.step1.purchase.json, TD-TC-047285.step2.timeout-reversal.json<br>TC-047306 → TD-TC-047306.step1.return.json, TD-TC-047306.step2.void-return.json<br>TC-047315 → TD-TC-047315.step1.return.json, TD-TC-047315.step2.void-return.json<br>TC-047325 → TD-TC-047325.step1.return.json, TD-TC-047325.step2.void-return.json<br>TC-047333 → TD-TC-047333.step1.return.json, TD-TC-047333.step2.void-return.json<br>TC-047341 → TD-TC-047341.step1.return.json, TD-TC-047341.step2.void-return.json<br>TC-047349 → TD-TC-047349.step1.return.json, TD-TC-047349.step2.void-return.json<br>TC-047357 → TD-TC-047357.step1.return.json, TD-TC-047357.step2.void-return.json<br>TC-047365 → TD-TC-047365.step1.return.json, TD-TC-047365.step2.void-return.json<br>TC-047437 → TD-TC-047437.json<br>TC-047444 → TD-TC-047444.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047041** (BR86_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047041.step1.purchase.json`, `TD-TC-047041.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-047041.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-047038`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both TD files of TC-047038 - an EDS EBT test sends Card Type 073, which Appendix E lists as EBT food stamps; the validator's demand for Credit 020 does not fit this card.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `bbb7bcb7`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047038** (BR86_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047038.step1.purchase.json`, `TD-TC-047038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073 (Card Type 073)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both TD files of TC-047038 - an EDS EBT test sends Card Type 073, which Appendix E lists as EBT food stamps; the validator's demand for Credit 020 does not fit this card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-047136`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-047136.json - ATL105 10.5.3 lists the supported EBT transaction types and Mail/Phone Reversal is not among them, so the 'not supported' premise is stated in ATL105.<br><br>**Conclusion:** -<br><br>**Recorded review:** `4a94d3d1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047136** (BR86_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 EDS EBT card (transaction not supported) → declined<br>**File:** `TD-TC-047136.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on EBT Card Type 073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-047136.json - ATL105 10.5.3 lists the supported EBT transaction types and Mail/Phone Reversal is not among them, so the 'not supported' premise is stated in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-047026`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-047026.json - Card Type 073 is the Appendix E code for EBT food stamps, correct for an EDS EBT purchase; the Credit 020 expectation is wrong.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `180d0cc3`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047026** (BR86_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047026.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-047026.json - Card Type 073 is the Appendix E code for EBT food stamps, correct for an EDS EBT purchase; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-047039`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both TD files of TC-047039 - the reversal deliberately uses another Terminal Identifier (the rule under test); the generated terminal is an environment value per the BA/dev decision on C-07, not a test data defect.<br><br>**Conclusion:** -<br><br>**Recorded review:** `38c54049`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eds_ebt/EDS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047039** (BR86_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047039.step1.purchase.json`, `TD-TC-047039.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-047039.step2.reversal.json → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both TD files of TC-047039 - the reversal deliberately uses another Terminal Identifier (the rule under test); the generated terminal is an environment value per the BA/dev decision on C-07, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
</tbody>
</table>
