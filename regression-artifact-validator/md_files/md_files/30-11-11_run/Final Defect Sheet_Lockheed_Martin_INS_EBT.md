# Run Set 30-11-2026: Defect Sheet (Lockheed Martin INS EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-365caea7c4`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `lockheed_martin_ins_ebt:main:20261130-222416-be574c` (status `finalized`)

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

**Main:** [Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md>) · easy-read: [Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md>)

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

9-13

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

14-25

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-25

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

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `lockheed_martin_ins_ebt@20261130-222416-be574c`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-042206 → TD-TC-042206.step1.purchase.json, TD-TC-042206.step2.reversal.json<br>TC-042207 → TD-TC-042207.step1.purchase.json, TD-TC-042207.step2.reversal.json<br>TC-042208 → TD-TC-042208.step1.purchase.json, TD-TC-042208.step2.timeout-reversal.json<br>TC-042209 → TD-TC-042209.step1.purchase.json, TD-TC-042209.step2.timeout-reversal.json<br>TC-042214 → TD-TC-042214.step1.purchase.json, TD-TC-042214.step2.reversal.json<br>TC-042215 → TD-TC-042215.step1.purchase.json, TD-TC-042215.step2.timeout-reversal.json<br>TC-042216 → TD-TC-042216.step1.purchase.json, TD-TC-042216.step2.timeout-reversal.json, TD-TC-042216.step3.timeout-reversal.json<br>TC-042217 → TD-TC-042217.step1.purchase.json, TD-TC-042217.step2.timeout-reversal.json<br>TC-042218 → TD-TC-042218.step1.purchase.json, TD-TC-042218.step2.timeout-reversal.json<br>TC-042219 → TD-TC-042219.step1.purchase.json, TD-TC-042219.step2.timeout-reversal.json<br>TC-042220 → TD-TC-042220.step1.purchase.json, TD-TC-042220.step2.timeout-reversal.json, TD-TC-042220.step3.timeout-reversal.json, TD-TC-042220.step4.timeout-reversal.json<br>TC-042221 → TD-TC-042221.step1.purchase.json, TD-TC-042221.step2.reversal.json, TD-TC-042221.step3.totals.json<br>TC-042239 → TD-TC-042239.step1.purchase.json, TD-TC-042239.step2.reversal.json<br>TC-042240 → TD-TC-042240.step1.purchase.json, TD-TC-042240.step2.reversal.json<br>TC-042241 → TD-TC-042241.step1.purchase.json, TD-TC-042241.step2.timeout-reversal.json<br>TC-042242 → TD-TC-042242.step1.purchase.json, TD-TC-042242.step2.timeout-reversal.json<br>TC-042247 → TD-TC-042247.step1.purchase.json, TD-TC-042247.step2.reversal.json<br>TC-042248 → TD-TC-042248.step1.purchase.json, TD-TC-042248.step2.timeout-reversal.json<br>TC-042249 → TD-TC-042249.step1.purchase.json, TD-TC-042249.step2.timeout-reversal.json, TD-TC-042249.step3.timeout-reversal.json<br>TC-042250 → TD-TC-042250.step1.purchase.json, TD-TC-042250.step2.timeout-reversal.json<br>TC-042251 → TD-TC-042251.step1.purchase.json, TD-TC-042251.step2.timeout-reversal.json<br>TC-042252 → TD-TC-042252.step1.purchase.json, TD-TC-042252.step2.timeout-reversal.json<br>TC-042253 → TD-TC-042253.step1.purchase.json, TD-TC-042253.step2.timeout-reversal.json, TD-TC-042253.step3.timeout-reversal.json, TD-TC-042253.step4.timeout-reversal.json<br>TC-042254 → TD-TC-042254.step1.purchase.json, TD-TC-042254.step2.reversal.json, TD-TC-042254.step3.totals.json<br>TC-042272 → TD-TC-042272.step1.purchase.json, TD-TC-042272.step2.reversal.json<br>TC-042273 → TD-TC-042273.step1.purchase.json, TD-TC-042273.step2.reversal.json<br>TC-042274 → TD-TC-042274.step1.purchase.json, TD-TC-042274.step2.timeout-reversal.json<br>TC-042275 → TD-TC-042275.step1.purchase.json, TD-TC-042275.step2.timeout-reversal.json<br>TC-042279 → TD-TC-042279.step1.purchase.json, TD-TC-042279.step2.reversal.json<br>TC-042280 → TD-TC-042280.step1.purchase.json, TD-TC-042280.step2.timeout-reversal.json<br>TC-042281 → TD-TC-042281.step1.purchase.json, TD-TC-042281.step2.timeout-reversal.json, TD-TC-042281.step3.timeout-reversal.json<br>TC-042282 → TD-TC-042282.step1.purchase.json, TD-TC-042282.step2.timeout-reversal.json<br>TC-042283 → TD-TC-042283.step1.purchase.json, TD-TC-042283.step2.timeout-reversal.json<br>TC-042284 → TD-TC-042284.step1.purchase.json, TD-TC-042284.step2.timeout-reversal.json<br>TC-042285 → TD-TC-042285.step1.purchase.json, TD-TC-042285.step2.timeout-reversal.json, TD-TC-042285.step3.timeout-reversal.json, TD-TC-042285.step4.timeout-reversal.json<br>TC-042286 → TD-TC-042286.step1.purchase.json, TD-TC-042286.step2.reversal.json, TD-TC-042286.step3.totals.json<br>TC-042363 → TD-TC-042363.step1.return.json, TD-TC-042363.step2.void-return.json<br>TC-042364 → TD-TC-042364.step1.return.json, TD-TC-042364.step2.void-return.json<br>TC-042365 → TD-TC-042365.step1.return.json, TD-TC-042365.step2.void-return.json<br>TC-042366 → TD-TC-042366.step1.return.json, TD-TC-042366.step2.void-return.json, TD-TC-042366.step3.void-return.json<br>TC-042367 → TD-TC-042367.step1.return.json, TD-TC-042367.step2.void-return.json, TD-TC-042367.step3.totals.json<br>TC-042371 → TD-TC-042371.step1.return.json, TD-TC-042371.step2.void-return.json<br>TC-042372 → TD-TC-042372.step1.return.json, TD-TC-042372.step2.void-return.json<br>TC-042373 → TD-TC-042373.step1.return.json, TD-TC-042373.step2.void-return.json<br>TC-042374 → TD-TC-042374.step1.return.json, TD-TC-042374.step2.void-return.json, TD-TC-042374.step3.void-return.json<br>TC-042375 → TD-TC-042375.step1.return.json, TD-TC-042375.step2.void-return.json, TD-TC-042375.step3.totals.json<br>TC-042379 → TD-TC-042379.step1.return.json, TD-TC-042379.step2.void-return.json<br>TC-042380 → TD-TC-042380.step1.return.json, TD-TC-042380.step2.void-return.json<br>TC-042381 → TD-TC-042381.step1.return.json, TD-TC-042381.step2.void-return.json<br>TC-042382 → TD-TC-042382.step1.return.json, TD-TC-042382.step2.void-return.json, TD-TC-042382.step3.void-return.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042438 → TD-TC-042438.step1.purchase.json, TD-TC-042438.step2.reversal.json, TD-TC-042438.step3.reversal.json<br>TC-042440 → TD-TC-042440.step1.purchase.json, TD-TC-042440.step2.reversal.json, TD-TC-042440.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-042206.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2809 (YYMM, as the sidecar's own replaceWith states)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042206** (BR74_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042206.step1.purchase.json`, `TD-TC-042206.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042206.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562406460469982`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Encrypted PIN Block Data** = **`98CA81BD98BFB3C74985F4B4BD06D4859372`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`422061`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042206.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562406460469982`**<br>• **Card Discretionary Block Data** = **`0928`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`SY412A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-042206.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0928` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2809 (YYMM, as the sidecar's own replaceWith states)<br><br>**Check by hand:** step 2, [TD-TC-042206.step2.reversal.json line 15](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042206.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-042062 → TD-TC-042062.step1.purchase.json, TD-TC-042062.step2.reversal.json<br>TC-042063 → TD-TC-042063.step1.purchase.json, TD-TC-042063.step2.timeout-reversal.json<br>TC-042064 → TD-TC-042064.step1.purchase.json, TD-TC-042064.step2.timeout-reversal.json<br>TC-042071 → TD-TC-042071.step1.purchase.json, TD-TC-042071.step2.timeout-reversal.json, TD-TC-042071.step3.timeout-reversal.json<br>TC-042072 → TD-TC-042072.step1.purchase.json, TD-TC-042072.step2.timeout-reversal.json<br>TC-042098 → TD-TC-042098.step1.purchase.json, TD-TC-042098.step2.reversal.json<br>TC-042099 → TD-TC-042099.step1.purchase.json, TD-TC-042099.step2.reversal.json<br>TC-042100 → TD-TC-042100.step1.purchase.json, TD-TC-042100.step2.timeout-reversal.json<br>TC-042101 → TD-TC-042101.step1.purchase.json, TD-TC-042101.step2.timeout-reversal.json<br>TC-042109 → TD-TC-042109.step1.purchase.json, TD-TC-042109.step2.timeout-reversal.json, TD-TC-042109.step3.timeout-reversal.json<br>TC-042110 → TD-TC-042110.step1.purchase.json, TD-TC-042110.step2.timeout-reversal.json<br>TC-042134 → TD-TC-042134.step1.purchase.json, TD-TC-042134.step2.reversal.json<br>TC-042135 → TD-TC-042135.step1.purchase.json, TD-TC-042135.step2.reversal.json<br>TC-042136 → TD-TC-042136.step1.purchase.json, TD-TC-042136.step2.timeout-reversal.json<br>TC-042137 → TD-TC-042137.step1.purchase.json, TD-TC-042137.step2.timeout-reversal.json<br>TC-042144 → TD-TC-042144.step1.purchase.json, TD-TC-042144.step2.timeout-reversal.json, TD-TC-042144.step3.timeout-reversal.json<br>TC-042145 → TD-TC-042145.step1.purchase.json, TD-TC-042145.step2.timeout-reversal.json<br>TC-042159 → TD-TC-042159.json<br>TC-042173 → TD-TC-042173.step1.purchase.json, TD-TC-042173.step2.reversal.json<br>TC-042174 → TD-TC-042174.step1.purchase.json, TD-TC-042174.step2.reversal.json<br>TC-042175 → TD-TC-042175.step1.purchase.json, TD-TC-042175.step2.timeout-reversal.json<br>TC-042176 → TD-TC-042176.step1.purchase.json, TD-TC-042176.step2.timeout-reversal.json<br>TC-042183 → TD-TC-042183.step1.purchase.json, TD-TC-042183.step2.timeout-reversal.json, TD-TC-042183.step3.timeout-reversal.json<br>TC-042184 → TD-TC-042184.step1.purchase.json, TD-TC-042184.step2.timeout-reversal.json<br>TC-042206 → TD-TC-042206.step1.purchase.json, TD-TC-042206.step2.reversal.json<br>TC-042207 → TD-TC-042207.step1.purchase.json, TD-TC-042207.step2.reversal.json<br>TC-042208 → TD-TC-042208.step1.purchase.json, TD-TC-042208.step2.timeout-reversal.json<br>TC-042209 → TD-TC-042209.step1.purchase.json, TD-TC-042209.step2.timeout-reversal.json<br>TC-042216 → TD-TC-042216.step1.purchase.json, TD-TC-042216.step2.timeout-reversal.json, TD-TC-042216.step3.timeout-reversal.json<br>TC-042217 → TD-TC-042217.step1.purchase.json, TD-TC-042217.step2.timeout-reversal.json<br>TC-042239 → TD-TC-042239.step1.purchase.json, TD-TC-042239.step2.reversal.json<br>TC-042240 → TD-TC-042240.step1.purchase.json, TD-TC-042240.step2.reversal.json<br>TC-042241 → TD-TC-042241.step1.purchase.json, TD-TC-042241.step2.timeout-reversal.json<br>TC-042242 → TD-TC-042242.step1.purchase.json, TD-TC-042242.step2.timeout-reversal.json<br>TC-042249 → TD-TC-042249.step1.purchase.json, TD-TC-042249.step2.timeout-reversal.json, TD-TC-042249.step3.timeout-reversal.json<br>TC-042250 → TD-TC-042250.step1.purchase.json, TD-TC-042250.step2.timeout-reversal.json<br>TC-042272 → TD-TC-042272.step1.purchase.json, TD-TC-042272.step2.reversal.json<br>TC-042273 → TD-TC-042273.step1.purchase.json, TD-TC-042273.step2.reversal.json<br>TC-042274 → TD-TC-042274.step1.purchase.json, TD-TC-042274.step2.timeout-reversal.json<br>TC-042275 → TD-TC-042275.step1.purchase.json, TD-TC-042275.step2.timeout-reversal.json<br>TC-042281 → TD-TC-042281.step1.purchase.json, TD-TC-042281.step2.timeout-reversal.json, TD-TC-042281.step3.timeout-reversal.json<br>TC-042282 → TD-TC-042282.step1.purchase.json, TD-TC-042282.step2.timeout-reversal.json<br>TC-042305 → TD-TC-042305.step1.purchase.json, TD-TC-042305.step2.reversal.json<br>TC-042306 → TD-TC-042306.step1.purchase.json, TD-TC-042306.step2.reversal.json<br>TC-042307 → TD-TC-042307.step1.purchase.json, TD-TC-042307.step2.timeout-reversal.json<br>TC-042308 → TD-TC-042308.step1.purchase.json, TD-TC-042308.step2.timeout-reversal.json<br>TC-042315 → TD-TC-042315.step1.purchase.json, TD-TC-042315.step2.timeout-reversal.json, TD-TC-042315.step3.timeout-reversal.json<br>TC-042316 → TD-TC-042316.step1.purchase.json, TD-TC-042316.step2.timeout-reversal.json<br>TC-042328 → TD-TC-042328.step1.return.json, TD-TC-042328.step2.void-return.json<br>TC-042329 → TD-TC-042329.step1.return.json, TD-TC-042329.step2.void-return.json<br>TC-042331 → TD-TC-042331.step1.return.json, TD-TC-042331.step2.void-return.json, TD-TC-042331.step3.void-return.json<br>TC-042337 → TD-TC-042337.step1.return.json, TD-TC-042337.step2.void-return.json<br>TC-042338 → TD-TC-042338.step1.return.json, TD-TC-042338.step2.void-return.json<br>TC-042340 → TD-TC-042340.step1.return.json, TD-TC-042340.step2.void-return.json, TD-TC-042340.step3.void-return.json<br>TC-042347 → TD-TC-042347.step1.return.json, TD-TC-042347.step2.void-return.json<br>TC-042348 → TD-TC-042348.step1.return.json, TD-TC-042348.step2.void-return.json<br>TC-042350 → TD-TC-042350.step1.return.json, TD-TC-042350.step2.void-return.json, TD-TC-042350.step3.void-return.json<br>TC-042355 → TD-TC-042355.step1.return.json, TD-TC-042355.step2.void-return.json<br>TC-042356 → TD-TC-042356.step1.return.json, TD-TC-042356.step2.void-return.json<br>TC-042358 → TD-TC-042358.step1.return.json, TD-TC-042358.step2.void-return.json, TD-TC-042358.step3.void-return.json<br>TC-042363 → TD-TC-042363.step1.return.json, TD-TC-042363.step2.void-return.json<br>TC-042364 → TD-TC-042364.step1.return.json, TD-TC-042364.step2.void-return.json<br>TC-042366 → TD-TC-042366.step1.return.json, TD-TC-042366.step2.void-return.json, TD-TC-042366.step3.void-return.json<br>TC-042371 → TD-TC-042371.step1.return.json, TD-TC-042371.step2.void-return.json<br>TC-042372 → TD-TC-042372.step1.return.json, TD-TC-042372.step2.void-return.json<br>TC-042374 → TD-TC-042374.step1.return.json, TD-TC-042374.step2.void-return.json, TD-TC-042374.step3.void-return.json<br>TC-042379 → TD-TC-042379.step1.return.json, TD-TC-042379.step2.void-return.json<br>TC-042380 → TD-TC-042380.step1.return.json, TD-TC-042380.step2.void-return.json<br>TC-042382 → TD-TC-042382.step1.return.json, TD-TC-042382.step2.void-return.json, TD-TC-042382.step3.void-return.json<br>TC-042387 → TD-TC-042387.step1.return.json, TD-TC-042387.step2.void-return.json<br>TC-042388 → TD-TC-042388.step1.return.json, TD-TC-042388.step2.void-return.json<br>TC-042390 → TD-TC-042390.step1.return.json, TD-TC-042390.step2.void-return.json, TD-TC-042390.step3.void-return.json<br>TC-042428 → TD-TC-042428.step1.purchase.json, TD-TC-042428.step2.reversal.json, TD-TC-042428.step3.reversal.json<br>TC-042431 → TD-TC-042431.step1.purchase.json, TD-TC-042431.step2.reversal.json, TD-TC-042431.step3.reversal.json<br>TC-042434 → TD-TC-042434.step1.purchase.json, TD-TC-042434.step2.reversal.json, TD-TC-042434.step3.reversal.json<br>TC-042436 → TD-TC-042436.step1.purchase.json, TD-TC-042436.step2.reversal.json, TD-TC-042436.step3.reversal.json<br>TC-042438 → TD-TC-042438.step1.purchase.json, TD-TC-042438.step2.reversal.json, TD-TC-042438.step3.reversal.json<br>TC-042440 → TD-TC-042440.step1.purchase.json, TD-TC-042440.step2.reversal.json, TD-TC-042440.step3.reversal.json<br>TC-042442 → TD-TC-042442.step1.purchase.json, TD-TC-042442.step2.reversal.json, TD-TC-042442.step3.reversal.json<br>TC-042457 → TD-TC-042457.json<br>TC-042458 → TD-TC-042458.json<br>TC-042459 → TD-TC-042459.json<br>TC-042460 → TD-TC-042460.json<br>TC-042461 → TD-TC-042461.json<br>TC-042462 → TD-TC-042462.json<br>TC-042463 → TD-TC-042463.json<br>TC-042468 → TD-TC-042468.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-042061.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042062** (BR74_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042062.step1.purchase.json`, `TD-TC-042062.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042062.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5562846483068479`**<br>• **Card Discretionary Block Data** = **`30062015635831894310`**<br>• **Encrypted PIN Block Data** = **`2A10890BC2DF49CE7BD8E8AF020785CD1B16`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042062.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562846483068479`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420621`**<br>• **Approval Number** = **`4R23A0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-042062.step1.purchase.json line 10](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042062.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-042272 → TD-TC-042272.step1.purchase.json, TD-TC-042272.step2.reversal.json<br>TC-042273 → TD-TC-042273.step1.purchase.json, TD-TC-042273.step2.reversal.json<br>TC-042274 → TD-TC-042274.step1.purchase.json, TD-TC-042274.step2.timeout-reversal.json<br>TC-042275 → TD-TC-042275.step1.purchase.json, TD-TC-042275.step2.timeout-reversal.json<br>TC-042281 → TD-TC-042281.step1.purchase.json, TD-TC-042281.step2.timeout-reversal.json, TD-TC-042281.step3.timeout-reversal.json<br>TC-042282 → TD-TC-042282.step1.purchase.json, TD-TC-042282.step2.timeout-reversal.json<br>TC-042379 → TD-TC-042379.step1.return.json, TD-TC-042379.step2.void-return.json<br>TC-042380 → TD-TC-042380.step1.return.json, TD-TC-042380.step2.void-return.json<br>TC-042382 → TD-TC-042382.step1.return.json, TD-TC-042382.step2.void-return.json, TD-TC-042382.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042272** (BR74_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042272.step1.purchase.json`, `TD-TC-042272.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042272.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532394309556333`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Encrypted PIN Block Data** = **`E8939E8B9B317DDB5B66177FF28B4D96B166`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`422721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-042272.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532394309556333`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`7CKJZ7`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-042272.step1.purchase.json line 27](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042272.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-042341 → TD-TC-042341.step1.return.json, TD-TC-042341.step2.void-return.json, TD-TC-042341.step3.totals.json<br>TC-042351 → TD-TC-042351.step1.return.json, TD-TC-042351.step2.void-return.json, TD-TC-042351.step3.totals.json<br>TC-042359 → TD-TC-042359.step1.return.json, TD-TC-042359.step2.void-return.json, TD-TC-042359.step3.totals.json<br>TC-042367 → TD-TC-042367.step1.return.json, TD-TC-042367.step2.void-return.json, TD-TC-042367.step3.totals.json<br>TC-042375 → TD-TC-042375.step1.return.json, TD-TC-042375.step2.void-return.json, TD-TC-042375.step3.totals.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042391 → TD-TC-042391.step1.return.json, TD-TC-042391.step2.void-return.json, TD-TC-042391.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-042332.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042341** (BR74_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-042341.step1.return.json`, `TD-TC-042341.step2.void-return.json`, `TD-TC-042341.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042341.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5533346176840231`**<br>• **Card Discretionary Block Data** = **`27082011601683751310`**<br>• **Encrypted PIN Block Data** = **`C05AE421AFAED1BBD722A122B1C0C0EECFA5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`423411`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042341.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5533346176840231`**<br>• **Card Discretionary Block Data** = **`2708`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`423411`**<br>• **Approval Number** = **`3ESDKT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-042341.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`1KJ9QP52`**<br>• **Software Version** = **`0Q65IC5Z`**<br>• **Firmware Version** = **`N7KAJRAV`**<br>• **Sequence Number** = **`423412`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-042341.step3.totals.json line 5](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042341.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-042050 → TD-TC-042050.json<br>TC-042051 → TD-TC-042051.json<br>TC-042052 → TD-TC-042052.json<br>TC-042053 → TD-TC-042053.json<br>TC-042054 → TD-TC-042054.json<br>TC-042055 → TD-TC-042055.json<br>TC-042056 → TD-TC-042056.json<br>TC-042057 → TD-TC-042057.json<br>TC-042058 → TD-TC-042058.json<br>TC-042059 → TD-TC-042059.json<br>TC-042060 → TD-TC-042060.json<br>TC-042065 → TD-TC-042065.json<br>TC-042066 → TD-TC-042066.json<br>TC-042067 → TD-TC-042067.json<br>TC-042068 → TD-TC-042068.json<br>TC-042069 → TD-TC-042069.step1.purchase.json, TD-TC-042069.step2.reversal.json<br>TC-042070 → TD-TC-042070.step1.purchase.json, TD-TC-042070.step2.timeout-reversal.json<br>TC-042073 → TD-TC-042073.step1.purchase.json, TD-TC-042073.step2.timeout-reversal.json<br>TC-042074 → TD-TC-042074.step1.purchase.json, TD-TC-042074.step2.timeout-reversal.json<br>TC-042075 → TD-TC-042075.step1.purchase.json, TD-TC-042075.step2.timeout-reversal.json, TD-TC-042075.step3.timeout-reversal.json, TD-TC-042075.step4.timeout-reversal.json<br>TC-042076 → TD-TC-042076.step1.purchase.json, TD-TC-042076.step2.reversal.json, TD-TC-042076.step3.totals.json<br>TC-042077 → TD-TC-042077.step1.purchase.json, TD-TC-042077.step2.totals.json<br>TC-042078 → TD-TC-042078.json<br>TC-042079 → TD-TC-042079.json<br>TC-042080 → TD-TC-042080.json<br>TC-042081 → TD-TC-042081.json<br>TC-042082 → TD-TC-042082.json<br>TC-042083 → TD-TC-042083.json<br>TC-042085 → TD-TC-042085.json<br>TC-042086 → TD-TC-042086.json<br>TC-042087 → TD-TC-042087.json<br>TC-042088 → TD-TC-042088.json<br>TC-042089 → TD-TC-042089.json<br>TC-042090 → TD-TC-042090.json<br>TC-042091 → TD-TC-042091.json<br>TC-042092 → TD-TC-042092.json<br>TC-042093 → TD-TC-042093.json<br>TC-042094 → TD-TC-042094.json<br>TC-042095 → TD-TC-042095.json<br>TC-042096 → TD-TC-042096.json<br>TC-042097 → TD-TC-042097.json<br>TC-042102 → TD-TC-042102.json<br>TC-042103 → TD-TC-042103.json<br>TC-042104 → TD-TC-042104.json<br>TC-042105 → TD-TC-042105.json<br>TC-042106 → TD-TC-042106.json<br>TC-042107 → TD-TC-042107.step1.purchase.json, TD-TC-042107.step2.reversal.json<br>TC-042108 → TD-TC-042108.step1.purchase.json, TD-TC-042108.step2.timeout-reversal.json<br>TC-042111 → TD-TC-042111.step1.purchase.json, TD-TC-042111.step2.timeout-reversal.json<br>TC-042112 → TD-TC-042112.step1.purchase.json, TD-TC-042112.step2.timeout-reversal.json<br>TC-042113 → TD-TC-042113.step1.purchase.json, TD-TC-042113.step2.timeout-reversal.json, TD-TC-042113.step3.timeout-reversal.json, TD-TC-042113.step4.timeout-reversal.json<br>TC-042114 → TD-TC-042114.step1.purchase.json, TD-TC-042114.step2.reversal.json, TD-TC-042114.step3.totals.json<br>TC-042115 → TD-TC-042115.step1.purchase.json, TD-TC-042115.step2.totals.json<br>TC-042116 → TD-TC-042116.json<br>TC-042117 → TD-TC-042117.json<br>TC-042118 → TD-TC-042118.json<br>TC-042119 → TD-TC-042119.json<br>TC-042121 → TD-TC-042121.json<br>TC-042122 → TD-TC-042122.step1.purchase.json, TD-TC-042122.step2.reversal.json<br>TC-042123 → TD-TC-042123.json<br>TC-042125 → TD-TC-042125.json<br>TC-042126 → TD-TC-042126.json<br>TC-042127 → TD-TC-042127.json<br>TC-042128 → TD-TC-042128.json<br>TC-042130 → TD-TC-042130.json<br>TC-042131 → TD-TC-042131.json<br>TC-042132 → TD-TC-042132.json<br>TC-042133 → TD-TC-042133.json<br>TC-042138 → TD-TC-042138.json<br>TC-042140 → TD-TC-042140.json<br>TC-042141 → TD-TC-042141.json<br>TC-042142 → TD-TC-042142.step1.purchase.json, TD-TC-042142.step2.reversal.json<br>TC-042143 → TD-TC-042143.step1.purchase.json, TD-TC-042143.step2.timeout-reversal.json<br>TC-042146 → TD-TC-042146.step1.purchase.json, TD-TC-042146.step2.timeout-reversal.json<br>TC-042147 → TD-TC-042147.step1.purchase.json, TD-TC-042147.step2.timeout-reversal.json<br>TC-042148 → TD-TC-042148.step1.purchase.json, TD-TC-042148.step2.timeout-reversal.json, TD-TC-042148.step3.timeout-reversal.json, TD-TC-042148.step4.timeout-reversal.json<br>TC-042149 → TD-TC-042149.step1.purchase.json, TD-TC-042149.step2.reversal.json, TD-TC-042149.step3.totals.json<br>TC-042150 → TD-TC-042150.step1.purchase.json, TD-TC-042150.step2.totals.json<br>TC-042152 → TD-TC-042152.json<br>TC-042153 → TD-TC-042153.json<br>TC-042156 → TD-TC-042156.json<br>TC-042157 → TD-TC-042157.json<br>TC-042158 → TD-TC-042158.json<br>TC-042160 → TD-TC-042160.json<br>TC-042161 → TD-TC-042161.json<br>TC-042162 → TD-TC-042162.json<br>TC-042164 → TD-TC-042164.json<br>TC-042165 → TD-TC-042165.json<br>TC-042166 → TD-TC-042166.json<br>TC-042167 → TD-TC-042167.json<br>TC-042169 → TD-TC-042169.json<br>TC-042170 → TD-TC-042170.json<br>TC-042171 → TD-TC-042171.json<br>TC-042172 → TD-TC-042172.json<br>TC-042177 → TD-TC-042177.json<br>TC-042179 → TD-TC-042179.json<br>TC-042180 → TD-TC-042180.json<br>TC-042181 → TD-TC-042181.step1.purchase.json, TD-TC-042181.step2.reversal.json<br>TC-042182 → TD-TC-042182.step1.purchase.json, TD-TC-042182.step2.timeout-reversal.json<br>TC-042185 → TD-TC-042185.step1.purchase.json, TD-TC-042185.step2.timeout-reversal.json<br>TC-042186 → TD-TC-042186.step1.purchase.json, TD-TC-042186.step2.timeout-reversal.json<br>TC-042187 → TD-TC-042187.step1.purchase.json, TD-TC-042187.step2.timeout-reversal.json, TD-TC-042187.step3.timeout-reversal.json, TD-TC-042187.step4.timeout-reversal.json<br>TC-042188 → TD-TC-042188.step1.purchase.json, TD-TC-042188.step2.reversal.json, TD-TC-042188.step3.totals.json<br>TC-042189 → TD-TC-042189.step1.purchase.json, TD-TC-042189.step2.totals.json<br>TC-042191 → TD-TC-042191.json<br>TC-042192 → TD-TC-042192.json<br>TC-042195 → TD-TC-042195.json<br>TC-042197 → TD-TC-042197.json<br>TC-042198 → TD-TC-042198.json<br>TC-042199 → TD-TC-042199.json<br>TC-042200 → TD-TC-042200.json<br>TC-042202 → TD-TC-042202.json<br>TC-042203 → TD-TC-042203.json<br>TC-042204 → TD-TC-042204.json<br>TC-042205 → TD-TC-042205.json<br>TC-042210 → TD-TC-042210.json<br>TC-042212 → TD-TC-042212.json<br>TC-042213 → TD-TC-042213.json<br>TC-042214 → TD-TC-042214.step1.purchase.json, TD-TC-042214.step2.reversal.json<br>TC-042215 → TD-TC-042215.step1.purchase.json, TD-TC-042215.step2.timeout-reversal.json<br>TC-042218 → TD-TC-042218.step1.purchase.json, TD-TC-042218.step2.timeout-reversal.json<br>TC-042219 → TD-TC-042219.step1.purchase.json, TD-TC-042219.step2.timeout-reversal.json<br>TC-042220 → TD-TC-042220.step1.purchase.json, TD-TC-042220.step2.timeout-reversal.json, TD-TC-042220.step3.timeout-reversal.json, TD-TC-042220.step4.timeout-reversal.json<br>TC-042221 → TD-TC-042221.step1.purchase.json, TD-TC-042221.step2.reversal.json, TD-TC-042221.step3.totals.json<br>TC-042222 → TD-TC-042222.step1.purchase.json, TD-TC-042222.step2.totals.json<br>TC-042224 → TD-TC-042224.json<br>TC-042225 → TD-TC-042225.json<br>TC-042228 → TD-TC-042228.json<br>TC-042230 → TD-TC-042230.json<br>TC-042231 → TD-TC-042231.json<br>TC-042232 → TD-TC-042232.json<br>TC-042233 → TD-TC-042233.json<br>TC-042235 → TD-TC-042235.json<br>TC-042236 → TD-TC-042236.json<br>TC-042237 → TD-TC-042237.json<br>TC-042238 → TD-TC-042238.json<br>TC-042243 → TD-TC-042243.json<br>TC-042245 → TD-TC-042245.json<br>TC-042246 → TD-TC-042246.json<br>TC-042247 → TD-TC-042247.step1.purchase.json, TD-TC-042247.step2.reversal.json<br>TC-042248 → TD-TC-042248.step1.purchase.json, TD-TC-042248.step2.timeout-reversal.json<br>TC-042251 → TD-TC-042251.step1.purchase.json, TD-TC-042251.step2.timeout-reversal.json<br>TC-042252 → TD-TC-042252.step1.purchase.json, TD-TC-042252.step2.timeout-reversal.json<br>TC-042253 → TD-TC-042253.step1.purchase.json, TD-TC-042253.step2.timeout-reversal.json, TD-TC-042253.step3.timeout-reversal.json, TD-TC-042253.step4.timeout-reversal.json<br>TC-042254 → TD-TC-042254.step1.purchase.json, TD-TC-042254.step2.reversal.json, TD-TC-042254.step3.totals.json<br>TC-042255 → TD-TC-042255.step1.purchase.json, TD-TC-042255.step2.totals.json<br>TC-042257 → TD-TC-042257.json<br>TC-042258 → TD-TC-042258.json<br>TC-042261 → TD-TC-042261.json<br>TC-042263 → TD-TC-042263.json<br>TC-042264 → TD-TC-042264.json<br>TC-042265 → TD-TC-042265.json<br>TC-042266 → TD-TC-042266.json<br>TC-042268 → TD-TC-042268.json<br>TC-042269 → TD-TC-042269.json<br>TC-042270 → TD-TC-042270.json<br>TC-042271 → TD-TC-042271.json<br>TC-042276 → TD-TC-042276.json<br>TC-042277 → TD-TC-042277.json<br>TC-042278 → TD-TC-042278.json<br>TC-042279 → TD-TC-042279.step1.purchase.json, TD-TC-042279.step2.reversal.json<br>TC-042280 → TD-TC-042280.step1.purchase.json, TD-TC-042280.step2.timeout-reversal.json<br>TC-042283 → TD-TC-042283.step1.purchase.json, TD-TC-042283.step2.timeout-reversal.json<br>TC-042284 → TD-TC-042284.step1.purchase.json, TD-TC-042284.step2.timeout-reversal.json<br>TC-042285 → TD-TC-042285.step1.purchase.json, TD-TC-042285.step2.timeout-reversal.json, TD-TC-042285.step3.timeout-reversal.json, TD-TC-042285.step4.timeout-reversal.json<br>TC-042286 → TD-TC-042286.step1.purchase.json, TD-TC-042286.step2.reversal.json, TD-TC-042286.step3.totals.json<br>TC-042287 → TD-TC-042287.step1.purchase.json, TD-TC-042287.step2.totals.json<br>TC-042288 → TD-TC-042288.json<br>TC-042289 → TD-TC-042289.json<br>TC-042293 → TD-TC-042293.json<br>TC-042294 → TD-TC-042294.json<br>TC-042296 → TD-TC-042296.json<br>TC-042297 → TD-TC-042297.json<br>TC-042298 → TD-TC-042298.json<br>TC-042299 → TD-TC-042299.json<br>TC-042301 → TD-TC-042301.json<br>TC-042302 → TD-TC-042302.json<br>TC-042303 → TD-TC-042303.json<br>TC-042304 → TD-TC-042304.json<br>TC-042309 → TD-TC-042309.json<br>TC-042311 → TD-TC-042311.json<br>TC-042312 → TD-TC-042312.json<br>TC-042313 → TD-TC-042313.step1.purchase.json, TD-TC-042313.step2.reversal.json<br>TC-042314 → TD-TC-042314.step1.purchase.json, TD-TC-042314.step2.timeout-reversal.json<br>TC-042317 → TD-TC-042317.step1.purchase.json, TD-TC-042317.step2.timeout-reversal.json<br>TC-042318 → TD-TC-042318.step1.purchase.json, TD-TC-042318.step2.timeout-reversal.json<br>TC-042319 → TD-TC-042319.step1.purchase.json, TD-TC-042319.step2.timeout-reversal.json, TD-TC-042319.step3.timeout-reversal.json, TD-TC-042319.step4.timeout-reversal.json<br>TC-042320 → TD-TC-042320.step1.purchase.json, TD-TC-042320.step2.reversal.json, TD-TC-042320.step3.totals.json<br>TC-042321 → TD-TC-042321.step1.purchase.json, TD-TC-042321.step2.totals.json<br>TC-042323 → TD-TC-042323.json<br>TC-042324 → TD-TC-042324.json<br>TC-042327 → TD-TC-042327.json<br>TC-042330 → TD-TC-042330.step1.return.json, TD-TC-042330.step2.void-return.json<br>TC-042332 → TD-TC-042332.step1.return.json, TD-TC-042332.step2.void-return.json, TD-TC-042332.step3.totals.json<br>TC-042333 → TD-TC-042333.step1.return.json, TD-TC-042333.step2.totals.json<br>TC-042334 → TD-TC-042334.json<br>TC-042336 → TD-TC-042336.json<br>TC-042339 → TD-TC-042339.step1.return.json, TD-TC-042339.step2.void-return.json<br>TC-042341 → TD-TC-042341.step1.return.json, TD-TC-042341.step2.void-return.json, TD-TC-042341.step3.totals.json<br>TC-042342 → TD-TC-042342.step1.return.json, TD-TC-042342.step2.totals.json<br>TC-042343 → TD-TC-042343.json<br>TC-042345 → TD-TC-042345.step1.return.json, TD-TC-042345.step2.void-return.json<br>TC-042346 → TD-TC-042346.json<br>TC-042349 → TD-TC-042349.step1.return.json, TD-TC-042349.step2.void-return.json<br>TC-042351 → TD-TC-042351.step1.return.json, TD-TC-042351.step2.void-return.json, TD-TC-042351.step3.totals.json<br>TC-042352 → TD-TC-042352.step1.return.json, TD-TC-042352.step2.totals.json<br>TC-042354 → TD-TC-042354.json<br>TC-042357 → TD-TC-042357.step1.return.json, TD-TC-042357.step2.void-return.json<br>TC-042359 → TD-TC-042359.step1.return.json, TD-TC-042359.step2.void-return.json, TD-TC-042359.step3.totals.json<br>TC-042360 → TD-TC-042360.step1.return.json, TD-TC-042360.step2.totals.json<br>TC-042362 → TD-TC-042362.json<br>TC-042365 → TD-TC-042365.step1.return.json, TD-TC-042365.step2.void-return.json<br>TC-042367 → TD-TC-042367.step1.return.json, TD-TC-042367.step2.void-return.json, TD-TC-042367.step3.totals.json<br>TC-042368 → TD-TC-042368.step1.return.json, TD-TC-042368.step2.totals.json<br>TC-042370 → TD-TC-042370.json<br>TC-042373 → TD-TC-042373.step1.return.json, TD-TC-042373.step2.void-return.json<br>TC-042375 → TD-TC-042375.step1.return.json, TD-TC-042375.step2.void-return.json, TD-TC-042375.step3.totals.json<br>TC-042376 → TD-TC-042376.step1.return.json, TD-TC-042376.step2.totals.json<br>TC-042378 → TD-TC-042378.json<br>TC-042381 → TD-TC-042381.step1.return.json, TD-TC-042381.step2.void-return.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042384 → TD-TC-042384.step1.return.json, TD-TC-042384.step2.totals.json<br>TC-042386 → TD-TC-042386.json<br>TC-042389 → TD-TC-042389.step1.return.json, TD-TC-042389.step2.void-return.json<br>TC-042391 → TD-TC-042391.step1.return.json, TD-TC-042391.step2.void-return.json, TD-TC-042391.step3.totals.json<br>TC-042392 → TD-TC-042392.step1.return.json, TD-TC-042392.step2.totals.json<br>TC-042394 → TD-TC-042394.json<br>TC-042395 → TD-TC-042395.step1.balance-inquiry.json, TD-TC-042395.step2.totals.json<br>TC-042396 → TD-TC-042396.json<br>TC-042398 → TD-TC-042398.json<br>TC-042399 → TD-TC-042399.step1.balance-inquiry.json, TD-TC-042399.step2.totals.json<br>TC-042400 → TD-TC-042400.json<br>TC-042402 → TD-TC-042402.json<br>TC-042403 → TD-TC-042403.step1.balance-inquiry.json, TD-TC-042403.step2.totals.json<br>TC-042405 → TD-TC-042405.json<br>TC-042406 → TD-TC-042406.step1.balance-inquiry.json, TD-TC-042406.step2.totals.json<br>TC-042408 → TD-TC-042408.json<br>TC-042409 → TD-TC-042409.step1.balance-inquiry.json, TD-TC-042409.step2.totals.json<br>TC-042411 → TD-TC-042411.json<br>TC-042412 → TD-TC-042412.step1.balance-inquiry.json, TD-TC-042412.step2.totals.json<br>TC-042414 → TD-TC-042414.json<br>TC-042415 → TD-TC-042415.step1.balance-inquiry.json, TD-TC-042415.step2.totals.json<br>TC-042417 → TD-TC-042417.json<br>TC-042418 → TD-TC-042418.step1.balance-inquiry.json, TD-TC-042418.step2.totals.json<br>TC-042420 → TD-TC-042420.json<br>TC-042421 → TD-TC-042421.json<br>TC-042422 → TD-TC-042422.json<br>TC-042423 → TD-TC-042423.json<br>TC-042424 → TD-TC-042424.json<br>TC-042425 → TD-TC-042425.json<br>TC-042426 → TD-TC-042426.json<br>TC-042427 → TD-TC-042427.json<br>TC-042429 → TD-TC-042429.json<br>TC-042430 → TD-TC-042430.json<br>TC-042432 → TD-TC-042432.json<br>TC-042433 → TD-TC-042433.json<br>TC-042435 → TD-TC-042435.json<br>TC-042437 → TD-TC-042437.json<br>TC-042439 → TD-TC-042439.json<br>TC-042441 → TD-TC-042441.json<br>TC-042443 → TD-TC-042443.json<br>TC-042444 → TD-TC-042444.json<br>TC-042445 → TD-TC-042445.json<br>TC-042446 → TD-TC-042446.json<br>TC-042447 → TD-TC-042447.json<br>TC-042448 → TD-TC-042448.json<br>TC-042449 → TD-TC-042449.json<br>TC-042450 → TD-TC-042450.json<br>TC-042451 → TD-TC-042451.json<br>TC-042452 → TD-TC-042452.json<br>TC-042453 → TD-TC-042453.json<br>TC-042454 → TD-TC-042454.json<br>TC-042455 → TD-TC-042455.json<br>TC-042456 → TD-TC-042456.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-042049.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042050** (BR74_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-042050.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5568927782968108`**<br>• **Card Discretionary Block Data** = **`29102015258762275510`**<br>• **Encrypted PIN Block Data** = **`0D407F75465D6290C927805E3B3AFD6F26F1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-042050.json line 10](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042050.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-042077 → TD-TC-042077.step1.purchase.json, TD-TC-042077.step2.totals.json<br>TC-042115 → TD-TC-042115.step1.purchase.json, TD-TC-042115.step2.totals.json<br>TC-042150 → TD-TC-042150.step1.purchase.json, TD-TC-042150.step2.totals.json<br>TC-042189 → TD-TC-042189.step1.purchase.json, TD-TC-042189.step2.totals.json<br>TC-042222 → TD-TC-042222.step1.purchase.json, TD-TC-042222.step2.totals.json<br>TC-042255 → TD-TC-042255.step1.purchase.json, TD-TC-042255.step2.totals.json<br>TC-042287 → TD-TC-042287.step1.purchase.json, TD-TC-042287.step2.totals.json<br>TC-042321 → TD-TC-042321.step1.purchase.json, TD-TC-042321.step2.totals.json<br>TC-042332 → TD-TC-042332.step1.return.json, TD-TC-042332.step2.void-return.json, TD-TC-042332.step3.totals.json<br>TC-042333 → TD-TC-042333.step1.return.json, TD-TC-042333.step2.totals.json<br>TC-042341 → TD-TC-042341.step1.return.json, TD-TC-042341.step2.void-return.json, TD-TC-042341.step3.totals.json<br>TC-042342 → TD-TC-042342.step1.return.json, TD-TC-042342.step2.totals.json<br>TC-042351 → TD-TC-042351.step1.return.json, TD-TC-042351.step2.void-return.json, TD-TC-042351.step3.totals.json<br>TC-042352 → TD-TC-042352.step1.return.json, TD-TC-042352.step2.totals.json<br>TC-042359 → TD-TC-042359.step1.return.json, TD-TC-042359.step2.void-return.json, TD-TC-042359.step3.totals.json<br>TC-042360 → TD-TC-042360.step1.return.json, TD-TC-042360.step2.totals.json<br>TC-042367 → TD-TC-042367.step1.return.json, TD-TC-042367.step2.void-return.json, TD-TC-042367.step3.totals.json<br>TC-042368 → TD-TC-042368.step1.return.json, TD-TC-042368.step2.totals.json<br>TC-042375 → TD-TC-042375.step1.return.json, TD-TC-042375.step2.void-return.json, TD-TC-042375.step3.totals.json<br>TC-042376 → TD-TC-042376.step1.return.json, TD-TC-042376.step2.totals.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042384 → TD-TC-042384.step1.return.json, TD-TC-042384.step2.totals.json<br>TC-042391 → TD-TC-042391.step1.return.json, TD-TC-042391.step2.void-return.json, TD-TC-042391.step3.totals.json<br>TC-042392 → TD-TC-042392.step1.return.json, TD-TC-042392.step2.totals.json<br>TC-042395 → TD-TC-042395.step1.balance-inquiry.json, TD-TC-042395.step2.totals.json<br>TC-042399 → TD-TC-042399.step1.balance-inquiry.json, TD-TC-042399.step2.totals.json<br>TC-042403 → TD-TC-042403.step1.balance-inquiry.json, TD-TC-042403.step2.totals.json<br>TC-042406 → TD-TC-042406.step1.balance-inquiry.json, TD-TC-042406.step2.totals.json<br>TC-042409 → TD-TC-042409.step1.balance-inquiry.json, TD-TC-042409.step2.totals.json<br>TC-042412 → TD-TC-042412.step1.balance-inquiry.json, TD-TC-042412.step2.totals.json<br>TC-042415 → TD-TC-042415.step1.balance-inquiry.json, TD-TC-042415.step2.totals.json<br>TC-042418 → TD-TC-042418.step1.balance-inquiry.json, TD-TC-042418.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042077** (BR74_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-042077.step1.purchase.json`, `TD-TC-042077.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042077.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560896053670289`**<br>• **Card Discretionary Block Data** = **`29022014425889137810`**<br>• **Encrypted PIN Block Data** = **`AD8DF5C1FE6AC15155927349B6C6E640DF64`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042077.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`3TSE9XHV`**<br>• **Software Version** = **`CH1N91ZD`**<br>• **Firmware Version** = **`IAJVU8GL`**<br>• **Sequence Number** = **`420772`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-042077.step2.totals.json line 20](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042077.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-042261 → TD-TC-042261.json<br>TC-042263 → TD-TC-042263.json<br>TC-042264 → TD-TC-042264.json<br>TC-042265 → TD-TC-042265.json<br>TC-042266 → TD-TC-042266.json<br>TC-042268 → TD-TC-042268.json<br>TC-042269 → TD-TC-042269.json<br>TC-042270 → TD-TC-042270.json<br>TC-042271 → TD-TC-042271.json<br>TC-042276 → TD-TC-042276.json<br>TC-042277 → TD-TC-042277.json<br>TC-042278 → TD-TC-042278.json<br>TC-042279 → TD-TC-042279.step1.purchase.json, TD-TC-042279.step2.reversal.json<br>TC-042280 → TD-TC-042280.step1.purchase.json, TD-TC-042280.step2.timeout-reversal.json<br>TC-042283 → TD-TC-042283.step1.purchase.json, TD-TC-042283.step2.timeout-reversal.json<br>TC-042284 → TD-TC-042284.step1.purchase.json, TD-TC-042284.step2.timeout-reversal.json<br>TC-042285 → TD-TC-042285.step1.purchase.json, TD-TC-042285.step2.timeout-reversal.json, TD-TC-042285.step3.timeout-reversal.json, TD-TC-042285.step4.timeout-reversal.json<br>TC-042286 → TD-TC-042286.step1.purchase.json, TD-TC-042286.step2.reversal.json, TD-TC-042286.step3.totals.json<br>TC-042287 → TD-TC-042287.step1.purchase.json, TD-TC-042287.step2.totals.json<br>TC-042288 → TD-TC-042288.json<br>TC-042289 → TD-TC-042289.json<br>TC-042293 → TD-TC-042293.json<br>TC-042378 → TD-TC-042378.json<br>TC-042381 → TD-TC-042381.step1.return.json, TD-TC-042381.step2.void-return.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042384 → TD-TC-042384.step1.return.json, TD-TC-042384.step2.totals.json<br>TC-042414 → TD-TC-042414.json<br>TC-042415 → TD-TC-042415.step1.balance-inquiry.json, TD-TC-042415.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561349029549988`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Encrypted PIN Block Data** = **`271EB91746199F3EA5D2AFF05F30FEBB062C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`422611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-042261.json line 27](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042261.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042160 → TD-TC-042160.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042160** (BR74_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-042160.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5533547019784789`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`421601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-042160.json line 23](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042160.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042458 → TD-TC-042458.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-042159.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042458** (BR74_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-042458.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533387477657494`**<br>• **Card Discretionary Block Data** = **`28032017992445542510`**<br>• **Encrypted PIN Block Data** = **`6EBF577D102F5177EFEB6EC46A90D80BEB12`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042062 → TD-TC-042062.step1.purchase.json, TD-TC-042062.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042062** (BR74_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042062.step1.purchase.json`, `TD-TC-042062.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042062.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562846483068479`**<br>• **Card Discretionary Block Data** = **`30062015635831894310`**<br>• **Encrypted PIN Block Data** = **`2A10890BC2DF49CE7BD8E8AF020785CD1B16`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042062.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562846483068479`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420621`**<br>• **Approval Number** = **`4R23A0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-042062.step2.reversal.json line 9](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_data/TD-TC-042062.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-042069 → TD-TC-042069.step1.purchase.json, TD-TC-042069.step2.reversal.json<br>TC-042070 → TD-TC-042070.step1.purchase.json, TD-TC-042070.step2.timeout-reversal.json<br>TC-042071 → TD-TC-042071.step1.purchase.json, TD-TC-042071.step2.timeout-reversal.json, TD-TC-042071.step3.timeout-reversal.json<br>TC-042073 → TD-TC-042073.step1.purchase.json, TD-TC-042073.step2.timeout-reversal.json<br>TC-042074 → TD-TC-042074.step1.purchase.json, TD-TC-042074.step2.timeout-reversal.json<br>TC-042075 → TD-TC-042075.step1.purchase.json, TD-TC-042075.step2.timeout-reversal.json, TD-TC-042075.step3.timeout-reversal.json, TD-TC-042075.step4.timeout-reversal.json<br>TC-042076 → TD-TC-042076.step1.purchase.json, TD-TC-042076.step2.reversal.json, TD-TC-042076.step3.totals.json<br>TC-042107 → TD-TC-042107.step1.purchase.json, TD-TC-042107.step2.reversal.json<br>TC-042108 → TD-TC-042108.step1.purchase.json, TD-TC-042108.step2.timeout-reversal.json<br>TC-042109 → TD-TC-042109.step1.purchase.json, TD-TC-042109.step2.timeout-reversal.json, TD-TC-042109.step3.timeout-reversal.json<br>TC-042111 → TD-TC-042111.step1.purchase.json, TD-TC-042111.step2.timeout-reversal.json<br>TC-042112 → TD-TC-042112.step1.purchase.json, TD-TC-042112.step2.timeout-reversal.json<br>TC-042113 → TD-TC-042113.step1.purchase.json, TD-TC-042113.step2.timeout-reversal.json, TD-TC-042113.step3.timeout-reversal.json, TD-TC-042113.step4.timeout-reversal.json<br>TC-042114 → TD-TC-042114.step1.purchase.json, TD-TC-042114.step2.reversal.json, TD-TC-042114.step3.totals.json<br>TC-042122 → TD-TC-042122.step1.purchase.json, TD-TC-042122.step2.reversal.json<br>TC-042142 → TD-TC-042142.step1.purchase.json, TD-TC-042142.step2.reversal.json<br>TC-042143 → TD-TC-042143.step1.purchase.json, TD-TC-042143.step2.timeout-reversal.json<br>TC-042144 → TD-TC-042144.step1.purchase.json, TD-TC-042144.step2.timeout-reversal.json, TD-TC-042144.step3.timeout-reversal.json<br>TC-042146 → TD-TC-042146.step1.purchase.json, TD-TC-042146.step2.timeout-reversal.json<br>TC-042147 → TD-TC-042147.step1.purchase.json, TD-TC-042147.step2.timeout-reversal.json<br>TC-042148 → TD-TC-042148.step1.purchase.json, TD-TC-042148.step2.timeout-reversal.json, TD-TC-042148.step3.timeout-reversal.json, TD-TC-042148.step4.timeout-reversal.json<br>TC-042149 → TD-TC-042149.step1.purchase.json, TD-TC-042149.step2.reversal.json, TD-TC-042149.step3.totals.json<br>TC-042161 → TD-TC-042161.json<br>TC-042181 → TD-TC-042181.step1.purchase.json, TD-TC-042181.step2.reversal.json<br>TC-042182 → TD-TC-042182.step1.purchase.json, TD-TC-042182.step2.timeout-reversal.json<br>TC-042183 → TD-TC-042183.step1.purchase.json, TD-TC-042183.step2.timeout-reversal.json, TD-TC-042183.step3.timeout-reversal.json<br>TC-042185 → TD-TC-042185.step1.purchase.json, TD-TC-042185.step2.timeout-reversal.json<br>TC-042186 → TD-TC-042186.step1.purchase.json, TD-TC-042186.step2.timeout-reversal.json<br>TC-042187 → TD-TC-042187.step1.purchase.json, TD-TC-042187.step2.timeout-reversal.json, TD-TC-042187.step3.timeout-reversal.json, TD-TC-042187.step4.timeout-reversal.json<br>TC-042188 → TD-TC-042188.step1.purchase.json, TD-TC-042188.step2.reversal.json, TD-TC-042188.step3.totals.json<br>TC-042214 → TD-TC-042214.step1.purchase.json, TD-TC-042214.step2.reversal.json<br>TC-042215 → TD-TC-042215.step1.purchase.json, TD-TC-042215.step2.timeout-reversal.json<br>TC-042216 → TD-TC-042216.step1.purchase.json, TD-TC-042216.step2.timeout-reversal.json, TD-TC-042216.step3.timeout-reversal.json<br>TC-042218 → TD-TC-042218.step1.purchase.json, TD-TC-042218.step2.timeout-reversal.json<br>TC-042219 → TD-TC-042219.step1.purchase.json, TD-TC-042219.step2.timeout-reversal.json<br>TC-042220 → TD-TC-042220.step1.purchase.json, TD-TC-042220.step2.timeout-reversal.json, TD-TC-042220.step3.timeout-reversal.json, TD-TC-042220.step4.timeout-reversal.json<br>TC-042221 → TD-TC-042221.step1.purchase.json, TD-TC-042221.step2.reversal.json, TD-TC-042221.step3.totals.json<br>TC-042247 → TD-TC-042247.step1.purchase.json, TD-TC-042247.step2.reversal.json<br>TC-042248 → TD-TC-042248.step1.purchase.json, TD-TC-042248.step2.timeout-reversal.json<br>TC-042249 → TD-TC-042249.step1.purchase.json, TD-TC-042249.step2.timeout-reversal.json, TD-TC-042249.step3.timeout-reversal.json<br>TC-042251 → TD-TC-042251.step1.purchase.json, TD-TC-042251.step2.timeout-reversal.json<br>TC-042252 → TD-TC-042252.step1.purchase.json, TD-TC-042252.step2.timeout-reversal.json<br>TC-042253 → TD-TC-042253.step1.purchase.json, TD-TC-042253.step2.timeout-reversal.json, TD-TC-042253.step3.timeout-reversal.json, TD-TC-042253.step4.timeout-reversal.json<br>TC-042254 → TD-TC-042254.step1.purchase.json, TD-TC-042254.step2.reversal.json, TD-TC-042254.step3.totals.json<br>TC-042279 → TD-TC-042279.step1.purchase.json, TD-TC-042279.step2.reversal.json<br>TC-042280 → TD-TC-042280.step1.purchase.json, TD-TC-042280.step2.timeout-reversal.json<br>TC-042281 → TD-TC-042281.step1.purchase.json, TD-TC-042281.step2.timeout-reversal.json, TD-TC-042281.step3.timeout-reversal.json<br>TC-042283 → TD-TC-042283.step1.purchase.json, TD-TC-042283.step2.timeout-reversal.json<br>TC-042284 → TD-TC-042284.step1.purchase.json, TD-TC-042284.step2.timeout-reversal.json<br>TC-042285 → TD-TC-042285.step1.purchase.json, TD-TC-042285.step2.timeout-reversal.json, TD-TC-042285.step3.timeout-reversal.json, TD-TC-042285.step4.timeout-reversal.json<br>TC-042286 → TD-TC-042286.step1.purchase.json, TD-TC-042286.step2.reversal.json, TD-TC-042286.step3.totals.json<br>TC-042313 → TD-TC-042313.step1.purchase.json, TD-TC-042313.step2.reversal.json<br>TC-042314 → TD-TC-042314.step1.purchase.json, TD-TC-042314.step2.timeout-reversal.json<br>TC-042315 → TD-TC-042315.step1.purchase.json, TD-TC-042315.step2.timeout-reversal.json, TD-TC-042315.step3.timeout-reversal.json<br>TC-042317 → TD-TC-042317.step1.purchase.json, TD-TC-042317.step2.timeout-reversal.json<br>TC-042318 → TD-TC-042318.step1.purchase.json, TD-TC-042318.step2.timeout-reversal.json<br>TC-042319 → TD-TC-042319.step1.purchase.json, TD-TC-042319.step2.timeout-reversal.json, TD-TC-042319.step3.timeout-reversal.json, TD-TC-042319.step4.timeout-reversal.json<br>TC-042320 → TD-TC-042320.step1.purchase.json, TD-TC-042320.step2.reversal.json, TD-TC-042320.step3.totals.json<br>TC-042327 → TD-TC-042327.json<br>TC-042328 → TD-TC-042328.step1.return.json, TD-TC-042328.step2.void-return.json<br>TC-042329 → TD-TC-042329.step1.return.json, TD-TC-042329.step2.void-return.json<br>TC-042330 → TD-TC-042330.step1.return.json, TD-TC-042330.step2.void-return.json<br>TC-042331 → TD-TC-042331.step1.return.json, TD-TC-042331.step2.void-return.json, TD-TC-042331.step3.void-return.json<br>TC-042332 → TD-TC-042332.step1.return.json, TD-TC-042332.step2.void-return.json, TD-TC-042332.step3.totals.json<br>TC-042333 → TD-TC-042333.step1.return.json, TD-TC-042333.step2.totals.json<br>TC-042334 → TD-TC-042334.json<br>TC-042336 → TD-TC-042336.json<br>TC-042337 → TD-TC-042337.step1.return.json, TD-TC-042337.step2.void-return.json<br>TC-042338 → TD-TC-042338.step1.return.json, TD-TC-042338.step2.void-return.json<br>TC-042339 → TD-TC-042339.step1.return.json, TD-TC-042339.step2.void-return.json<br>TC-042340 → TD-TC-042340.step1.return.json, TD-TC-042340.step2.void-return.json, TD-TC-042340.step3.void-return.json<br>TC-042341 → TD-TC-042341.step1.return.json, TD-TC-042341.step2.void-return.json, TD-TC-042341.step3.totals.json<br>TC-042342 → TD-TC-042342.step1.return.json, TD-TC-042342.step2.totals.json<br>TC-042343 → TD-TC-042343.json<br>TC-042345 → TD-TC-042345.step1.return.json, TD-TC-042345.step2.void-return.json<br>TC-042346 → TD-TC-042346.json<br>TC-042347 → TD-TC-042347.step1.return.json, TD-TC-042347.step2.void-return.json<br>TC-042348 → TD-TC-042348.step1.return.json, TD-TC-042348.step2.void-return.json<br>TC-042349 → TD-TC-042349.step1.return.json, TD-TC-042349.step2.void-return.json<br>TC-042350 → TD-TC-042350.step1.return.json, TD-TC-042350.step2.void-return.json, TD-TC-042350.step3.void-return.json<br>TC-042351 → TD-TC-042351.step1.return.json, TD-TC-042351.step2.void-return.json, TD-TC-042351.step3.totals.json<br>TC-042352 → TD-TC-042352.step1.return.json, TD-TC-042352.step2.totals.json<br>TC-042354 → TD-TC-042354.json<br>TC-042355 → TD-TC-042355.step1.return.json, TD-TC-042355.step2.void-return.json<br>TC-042356 → TD-TC-042356.step1.return.json, TD-TC-042356.step2.void-return.json<br>TC-042357 → TD-TC-042357.step1.return.json, TD-TC-042357.step2.void-return.json<br>TC-042358 → TD-TC-042358.step1.return.json, TD-TC-042358.step2.void-return.json, TD-TC-042358.step3.void-return.json<br>TC-042359 → TD-TC-042359.step1.return.json, TD-TC-042359.step2.void-return.json, TD-TC-042359.step3.totals.json<br>TC-042360 → TD-TC-042360.step1.return.json, TD-TC-042360.step2.totals.json<br>TC-042362 → TD-TC-042362.json<br>TC-042363 → TD-TC-042363.step1.return.json, TD-TC-042363.step2.void-return.json<br>TC-042364 → TD-TC-042364.step1.return.json, TD-TC-042364.step2.void-return.json<br>TC-042365 → TD-TC-042365.step1.return.json, TD-TC-042365.step2.void-return.json<br>TC-042366 → TD-TC-042366.step1.return.json, TD-TC-042366.step2.void-return.json, TD-TC-042366.step3.void-return.json<br>TC-042367 → TD-TC-042367.step1.return.json, TD-TC-042367.step2.void-return.json, TD-TC-042367.step3.totals.json<br>TC-042368 → TD-TC-042368.step1.return.json, TD-TC-042368.step2.totals.json<br>TC-042370 → TD-TC-042370.json<br>TC-042371 → TD-TC-042371.step1.return.json, TD-TC-042371.step2.void-return.json<br>TC-042372 → TD-TC-042372.step1.return.json, TD-TC-042372.step2.void-return.json<br>TC-042373 → TD-TC-042373.step1.return.json, TD-TC-042373.step2.void-return.json<br>TC-042374 → TD-TC-042374.step1.return.json, TD-TC-042374.step2.void-return.json, TD-TC-042374.step3.void-return.json<br>TC-042375 → TD-TC-042375.step1.return.json, TD-TC-042375.step2.void-return.json, TD-TC-042375.step3.totals.json<br>TC-042376 → TD-TC-042376.step1.return.json, TD-TC-042376.step2.totals.json<br>TC-042378 → TD-TC-042378.json<br>TC-042379 → TD-TC-042379.step1.return.json, TD-TC-042379.step2.void-return.json<br>TC-042380 → TD-TC-042380.step1.return.json, TD-TC-042380.step2.void-return.json<br>TC-042381 → TD-TC-042381.step1.return.json, TD-TC-042381.step2.void-return.json<br>TC-042382 → TD-TC-042382.step1.return.json, TD-TC-042382.step2.void-return.json, TD-TC-042382.step3.void-return.json<br>TC-042383 → TD-TC-042383.step1.return.json, TD-TC-042383.step2.void-return.json, TD-TC-042383.step3.totals.json<br>TC-042384 → TD-TC-042384.step1.return.json, TD-TC-042384.step2.totals.json<br>TC-042386 → TD-TC-042386.json<br>TC-042387 → TD-TC-042387.step1.return.json, TD-TC-042387.step2.void-return.json<br>TC-042388 → TD-TC-042388.step1.return.json, TD-TC-042388.step2.void-return.json<br>TC-042389 → TD-TC-042389.step1.return.json, TD-TC-042389.step2.void-return.json<br>TC-042390 → TD-TC-042390.step1.return.json, TD-TC-042390.step2.void-return.json, TD-TC-042390.step3.void-return.json<br>TC-042391 → TD-TC-042391.step1.return.json, TD-TC-042391.step2.void-return.json, TD-TC-042391.step3.totals.json<br>TC-042392 → TD-TC-042392.step1.return.json, TD-TC-042392.step2.totals.json<br>TC-042394 → TD-TC-042394.json<br>TC-042395 → TD-TC-042395.step1.balance-inquiry.json, TD-TC-042395.step2.totals.json<br>TC-042396 → TD-TC-042396.json<br>TC-042398 → TD-TC-042398.json<br>TC-042399 → TD-TC-042399.step1.balance-inquiry.json, TD-TC-042399.step2.totals.json<br>TC-042400 → TD-TC-042400.json<br>TC-042402 → TD-TC-042402.json<br>TC-042403 → TD-TC-042403.step1.balance-inquiry.json, TD-TC-042403.step2.totals.json<br>TC-042405 → TD-TC-042405.json<br>TC-042406 → TD-TC-042406.step1.balance-inquiry.json, TD-TC-042406.step2.totals.json<br>TC-042408 → TD-TC-042408.json<br>TC-042409 → TD-TC-042409.step1.balance-inquiry.json, TD-TC-042409.step2.totals.json<br>TC-042411 → TD-TC-042411.json<br>TC-042412 → TD-TC-042412.step1.balance-inquiry.json, TD-TC-042412.step2.totals.json<br>TC-042414 → TD-TC-042414.json<br>TC-042415 → TD-TC-042415.step1.balance-inquiry.json, TD-TC-042415.step2.totals.json<br>TC-042417 → TD-TC-042417.json<br>TC-042418 → TD-TC-042418.step1.balance-inquiry.json, TD-TC-042418.step2.totals.json<br>TC-042428 → TD-TC-042428.step1.purchase.json, TD-TC-042428.step2.reversal.json, TD-TC-042428.step3.reversal.json<br>TC-042431 → TD-TC-042431.step1.purchase.json, TD-TC-042431.step2.reversal.json, TD-TC-042431.step3.reversal.json<br>TC-042434 → TD-TC-042434.step1.purchase.json, TD-TC-042434.step2.reversal.json, TD-TC-042434.step3.reversal.json<br>TC-042436 → TD-TC-042436.step1.purchase.json, TD-TC-042436.step2.reversal.json, TD-TC-042436.step3.reversal.json<br>TC-042438 → TD-TC-042438.step1.purchase.json, TD-TC-042438.step2.reversal.json, TD-TC-042438.step3.reversal.json<br>TC-042440 → TD-TC-042440.step1.purchase.json, TD-TC-042440.step2.reversal.json, TD-TC-042440.step3.reversal.json<br>TC-042442 → TD-TC-042442.step1.purchase.json, TD-TC-042442.step2.reversal.json, TD-TC-042442.step3.reversal.json<br>TC-042443 → TD-TC-042443.json<br>TC-042444 → TD-TC-042444.json<br>TC-042445 → TD-TC-042445.json<br>TC-042446 → TD-TC-042446.json<br>TC-042447 → TD-TC-042447.json<br>TC-042448 → TD-TC-042448.json<br>TC-042449 → TD-TC-042449.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-042160.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042069** (BR74_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-042069.step1.purchase.json`, `TD-TC-042069.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042069.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533271989113743`**<br>• **Card Discretionary Block Data** = **`30052015647381821210`**<br>• **Encrypted PIN Block Data** = **`270C29ACFE205F8CE442123865BC16651FCD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-042069.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533271989113743`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420691`**<br>• **Approval Number** = **`HC438C`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-042050 → TD-TC-042050.json<br>TC-042056 → TD-TC-042056.json<br>TC-042057 → TD-TC-042057.json<br>TC-042065 → TD-TC-042065.json<br>TC-042087 → TD-TC-042087.json<br>TC-042093 → TD-TC-042093.json<br>TC-042094 → TD-TC-042094.json<br>TC-042102 → TD-TC-042102.json<br>TC-042123 → TD-TC-042123.json<br>TC-042130 → TD-TC-042130.json<br>TC-042138 → TD-TC-042138.json<br>TC-042162 → TD-TC-042162.json<br>TC-042169 → TD-TC-042169.json<br>TC-042177 → TD-TC-042177.json<br>TC-042195 → TD-TC-042195.json<br>TC-042202 → TD-TC-042202.json<br>TC-042210 → TD-TC-042210.json<br>TC-042228 → TD-TC-042228.json<br>TC-042235 → TD-TC-042235.json<br>TC-042243 → TD-TC-042243.json<br>TC-042261 → TD-TC-042261.json<br>TC-042268 → TD-TC-042268.json<br>TC-042276 → TD-TC-042276.json<br>TC-042294 → TD-TC-042294.json<br>TC-042301 → TD-TC-042301.json<br>TC-042309 → TD-TC-042309.json<br>TC-042457 → TD-TC-042457.json<br>TC-042459 → TD-TC-042459.json<br>TC-042460 → TD-TC-042460.json<br>TC-042461 → TD-TC-042461.json<br>TC-042462 → TD-TC-042462.json<br>TC-042463 → TD-TC-042463.json<br>TC-042466 → TD-TC-042466.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042050** (BR74_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-042050.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568927782968108`**<br>• **Card Discretionary Block Data** = **`29102015258762275510`**<br>• **Encrypted PIN Block Data** = **`0D407F75465D6290C927805E3B3AFD6F26F1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`420501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042468 → TD-TC-042468.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042468** (BR74_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-042468.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562052792973075`**<br>• **Card Discretionary Block Data** = **`29062013568384599810`**<br>• **Encrypted PIN Block Data** = **`1CE920B46A9882D5149B147F44798DFFD2F2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A7 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `5fe3b195`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/18); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A8 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `5d79b91f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/22); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A9 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `113c778e`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/26); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A10 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `65b7fb3e`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/25); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A11 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `3231d331`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/27); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A12 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `357407cc`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/28); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A13 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `45cda979`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/30); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD files of TC-042261/042263/042264; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-042332`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): opened the three TD files and the totals sidecar ('VOID_RETURN, follow-on has no stated bucket effect'); without a stated effect of the void the expected totals cannot be derived (precedent G-14).<br><br>**Action:** CODE-RULE-052 states no bucket effect for a Void of a Merchandise Return<br><br>**Recorded review:** `4a6c4532`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042332** (BR74_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-042332.step1.return.json`, `TD-TC-042332.step2.void-return.json`, `TD-TC-042332.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 (bucket EF)`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500 + Void of a Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened the three TD files and the totals sidecar ('VOID_RETURN, follow-on has no stated bucket effect'); without a stated effect of the void the expected totals cannot be derived (precedent G-14). ⚠️<br><br>**Step 4: Action.** CODE-RULE-052 states no bucket effect for a Void of a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-042160`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened the test case and TD file (Prompt Code S073); several codes accepted without a stated host setup (precedent G-14), and 10.5.3 does not list Cancellation for EBT.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `e4153d8a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042160** (BR74_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-042160.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (value null) for a Cancellation 'support to confirm'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the test case and TD file (Prompt Code S073); several codes accepted without a stated host setup (precedent G-14), and 10.5.3 does not list Cancellation for EBT. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-042261`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-042261.json (T005=101); the spec does not decide the expiry format for entry mode 10.<br><br>**Action:** MMYY or YYMM - not stated for stored credentials<br><br>**Recorded review:** `6dcd56cf`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042261** (BR74_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042261.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1231` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-042261.json (T005=101); the spec does not decide the expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** MMYY or YYMM - not stated for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-042333`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened both TD files and the totals sidecar; the representation of a negative net amount is not stated.<br><br>**Action:** negative net amount - sign not defined in ATL105<br><br>**Recorded review:** `5e52ad33`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042333** (BR74_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-042333.step1.return.json`, `TD-TC-042333.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Totals Request → Segment 105 Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened both TD files and the totals sidecar; the representation of a negative net amount is not stated. ⚠️<br><br>**Step 4: Action.** negative net amount - sign not defined in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-042064 → TD-TC-042064.step1.purchase.json, TD-TC-042064.step2.timeout-reversal.json<br>TC-042099 → TD-TC-042099.step1.purchase.json, TD-TC-042099.step2.reversal.json<br>TC-042101 → TD-TC-042101.step1.purchase.json, TD-TC-042101.step2.timeout-reversal.json<br>TC-042135 → TD-TC-042135.step1.purchase.json, TD-TC-042135.step2.reversal.json<br>TC-042137 → TD-TC-042137.step1.purchase.json, TD-TC-042137.step2.timeout-reversal.json<br>TC-042174 → TD-TC-042174.step1.purchase.json, TD-TC-042174.step2.reversal.json<br>TC-042176 → TD-TC-042176.step1.purchase.json, TD-TC-042176.step2.timeout-reversal.json<br>TC-042207 → TD-TC-042207.step1.purchase.json, TD-TC-042207.step2.reversal.json<br>TC-042209 → TD-TC-042209.step1.purchase.json, TD-TC-042209.step2.timeout-reversal.json<br>TC-042240 → TD-TC-042240.step1.purchase.json, TD-TC-042240.step2.reversal.json<br>TC-042242 → TD-TC-042242.step1.purchase.json, TD-TC-042242.step2.timeout-reversal.json<br>TC-042273 → TD-TC-042273.step1.purchase.json, TD-TC-042273.step2.reversal.json<br>TC-042275 → TD-TC-042275.step1.purchase.json, TD-TC-042275.step2.timeout-reversal.json<br>TC-042306 → TD-TC-042306.step1.purchase.json, TD-TC-042306.step2.reversal.json<br>TC-042308 → TD-TC-042308.step1.purchase.json, TD-TC-042308.step2.timeout-reversal.json<br>TC-042329 → TD-TC-042329.step1.return.json, TD-TC-042329.step2.void-return.json<br>TC-042338 → TD-TC-042338.step1.return.json, TD-TC-042338.step2.void-return.json<br>TC-042348 → TD-TC-042348.step1.return.json, TD-TC-042348.step2.void-return.json<br>TC-042356 → TD-TC-042356.step1.return.json, TD-TC-042356.step2.void-return.json<br>TC-042364 → TD-TC-042364.step1.return.json, TD-TC-042364.step2.void-return.json<br>TC-042372 → TD-TC-042372.step1.return.json, TD-TC-042372.step2.void-return.json<br>TC-042380 → TD-TC-042380.step1.return.json, TD-TC-042380.step2.void-return.json<br>TC-042388 → TD-TC-042388.step1.return.json, TD-TC-042388.step2.void-return.json<br>TC-042460 → TD-TC-042460.json<br>TC-042467 → TD-TC-042467.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042064** (BR74_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042064.step1.purchase.json`, `TD-TC-042064.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-042064.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-042061`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-042061 steps and Appendix E ('073 EBT food stamps EBT'); 073 is valid for the Lockheed Martin INS EBT BR, the Credit expectation is a brand mix-up.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `1474f30b`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042061** (BR74_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042061.step1.purchase.json`, `TD-TC-042061.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073 (Card Type 073)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-042061 steps and Appendix E ('073 EBT food stamps EBT'); 073 is valid for the Lockheed Martin INS EBT BR, the Credit expectation is a brand mix-up.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-042159`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-042159.json and ATL105 10.5.3 (EBT supported transaction types do not include Mail/Phone Reversal); the premise is in ATL105.<br><br>**Conclusion:** validator: Mail/Phone Reversal supported (10.1.2 credit list)<br><br>**Recorded review:** `c7dc6270`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042159** (BR74_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Lockheed Martin INS EBT card (transaction not supported) → declined<br>**File:** `TD-TC-042159.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective (Mail/Phone Reversal not supported)`<br><br>**Step 2: What the test data sends / setup.** `Prompt Code C073, Mail/Phone Reversal on an EBT card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-042159.json and ATL105 10.5.3 (EBT supported transaction types do not include Mail/Phone Reversal); the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Mail/Phone Reversal supported (10.1.2 credit list)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-042049`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-042049.json and Appendix E ('073 EBT food stamps EBT' is a financial prompt card type); 0073 is valid for this EBT BR.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `22c00389`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lockheed_martin_ins_ebt/Lockheed_Martin_INS_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042049** (BR74_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042049.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-042049.json and Appendix E ('073 EBT food stamps EBT' is a financial prompt card type); 0073 is valid for this EBT BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
</tbody>
</table>
