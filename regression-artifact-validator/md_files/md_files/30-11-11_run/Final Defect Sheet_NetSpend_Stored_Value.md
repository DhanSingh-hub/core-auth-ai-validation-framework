# Run Set 30-11-2026: Defect Sheet (NetSpend Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/netspend_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/netspend_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-a6ac512e84`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `netspend_stored_value:main:20261130-222453-921b4d` (status `finalized`)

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

**Main:** [NetSpend_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

14-28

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

29-30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

29-30

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `netspend_stored_value@20261130-222453-921b4d`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-021152 → TD-TC-021152.step1.purchase.json, TD-TC-021152.step2.reversal.json<br>TC-021153 → TD-TC-021153.step1.purchase.json, TD-TC-021153.step2.reversal.json<br>TC-021154 → TD-TC-021154.step1.purchase.json, TD-TC-021154.step2.timeout-reversal.json<br>TC-021155 → TD-TC-021155.step1.purchase.json, TD-TC-021155.step2.timeout-reversal.json<br>TC-021157 → TD-TC-021157.step1.purchase.json, TD-TC-021157.step2.reversal.json<br>TC-021158 → TD-TC-021158.step1.purchase.json, TD-TC-021158.step2.timeout-reversal.json<br>TC-021159 → TD-TC-021159.step1.purchase.json, TD-TC-021159.step2.timeout-reversal.json, TD-TC-021159.step3.timeout-reversal.json<br>TC-021160 → TD-TC-021160.step1.purchase.json, TD-TC-021160.step2.timeout-reversal.json<br>TC-021161 → TD-TC-021161.step1.purchase.json, TD-TC-021161.step2.timeout-reversal.json<br>TC-021162 → TD-TC-021162.step1.purchase.json, TD-TC-021162.step2.timeout-reversal.json<br>TC-021163 → TD-TC-021163.step1.purchase.json, TD-TC-021163.step2.timeout-reversal.json, TD-TC-021163.step3.timeout-reversal.json, TD-TC-021163.step4.timeout-reversal.json<br>TC-021164 → TD-TC-021164.step1.purchase.json, TD-TC-021164.step2.reversal.json, TD-TC-021164.step3.totals.json<br>TC-021168 → TD-TC-021168.step1.purchase.json, TD-TC-021168.step2.reversal.json<br>TC-021169 → TD-TC-021169.step1.purchase.json, TD-TC-021169.step2.reversal.json<br>TC-021170 → TD-TC-021170.step1.purchase.json, TD-TC-021170.step2.timeout-reversal.json<br>TC-021171 → TD-TC-021171.step1.purchase.json, TD-TC-021171.step2.timeout-reversal.json<br>TC-021173 → TD-TC-021173.step1.purchase.json, TD-TC-021173.step2.reversal.json<br>TC-021174 → TD-TC-021174.step1.purchase.json, TD-TC-021174.step2.timeout-reversal.json<br>TC-021175 → TD-TC-021175.step1.purchase.json, TD-TC-021175.step2.timeout-reversal.json, TD-TC-021175.step3.timeout-reversal.json<br>TC-021176 → TD-TC-021176.step1.purchase.json, TD-TC-021176.step2.timeout-reversal.json<br>TC-021177 → TD-TC-021177.step1.purchase.json, TD-TC-021177.step2.timeout-reversal.json<br>TC-021178 → TD-TC-021178.step1.purchase.json, TD-TC-021178.step2.timeout-reversal.json<br>TC-021179 → TD-TC-021179.step1.purchase.json, TD-TC-021179.step2.timeout-reversal.json, TD-TC-021179.step3.timeout-reversal.json, TD-TC-021179.step4.timeout-reversal.json<br>TC-021180 → TD-TC-021180.step1.purchase.json, TD-TC-021180.step2.reversal.json, TD-TC-021180.step3.totals.json<br>TC-021184 → TD-TC-021184.step1.purchase.json, TD-TC-021184.step2.reversal.json<br>TC-021185 → TD-TC-021185.step1.purchase.json, TD-TC-021185.step2.reversal.json<br>TC-021186 → TD-TC-021186.step1.purchase.json, TD-TC-021186.step2.timeout-reversal.json<br>TC-021187 → TD-TC-021187.step1.purchase.json, TD-TC-021187.step2.timeout-reversal.json<br>TC-021189 → TD-TC-021189.step1.purchase.json, TD-TC-021189.step2.reversal.json<br>TC-021190 → TD-TC-021190.step1.purchase.json, TD-TC-021190.step2.timeout-reversal.json<br>TC-021191 → TD-TC-021191.step1.purchase.json, TD-TC-021191.step2.timeout-reversal.json, TD-TC-021191.step3.timeout-reversal.json<br>TC-021192 → TD-TC-021192.step1.purchase.json, TD-TC-021192.step2.timeout-reversal.json<br>TC-021193 → TD-TC-021193.step1.purchase.json, TD-TC-021193.step2.timeout-reversal.json<br>TC-021194 → TD-TC-021194.step1.purchase.json, TD-TC-021194.step2.timeout-reversal.json<br>TC-021195 → TD-TC-021195.step1.purchase.json, TD-TC-021195.step2.timeout-reversal.json, TD-TC-021195.step3.timeout-reversal.json, TD-TC-021195.step4.timeout-reversal.json<br>TC-021196 → TD-TC-021196.step1.purchase.json, TD-TC-021196.step2.reversal.json, TD-TC-021196.step3.totals.json<br>TC-021376 → TD-TC-021376.step1.auth-only.json, TD-TC-021376.step2.cancellation.json<br>TC-021377 → TD-TC-021377.step1.auth-only.json, TD-TC-021377.step2.cancellation.json<br>TC-021382 → TD-TC-021382.step1.auth-only.json, TD-TC-021382.step2.cancellation.json<br>TC-021384 → TD-TC-021384.step1.auth-only.json, TD-TC-021384.step2.completion.json, TD-TC-021384.step3.reversal.json<br>TC-021385 → TD-TC-021385.step1.auth-only.json, TD-TC-021385.step2.completion.json, TD-TC-021385.step3.timeout-reversal.json<br>TC-021388 → TD-TC-021388.step1.auth-only.json, TD-TC-021388.step2.cancellation.json, TD-TC-021388.step3.cancellation.json<br>TC-021389 → TD-TC-021389.step1.auth-only.json, TD-TC-021389.step2.cancellation.json, TD-TC-021389.step3.totals.json<br>TC-021409 → TD-TC-021409.step1.auth-only.json, TD-TC-021409.step2.cancellation.json<br>TC-021410 → TD-TC-021410.step1.auth-only.json, TD-TC-021410.step2.cancellation.json<br>TC-021415 → TD-TC-021415.step1.auth-only.json, TD-TC-021415.step2.cancellation.json<br>TC-021417 → TD-TC-021417.step1.auth-only.json, TD-TC-021417.step2.completion.json, TD-TC-021417.step3.reversal.json<br>TC-021418 → TD-TC-021418.step1.auth-only.json, TD-TC-021418.step2.completion.json, TD-TC-021418.step3.timeout-reversal.json<br>TC-021421 → TD-TC-021421.step1.auth-only.json, TD-TC-021421.step2.cancellation.json, TD-TC-021421.step3.cancellation.json<br>TC-021422 → TD-TC-021422.step1.auth-only.json, TD-TC-021422.step2.cancellation.json, TD-TC-021422.step3.totals.json<br>TC-021442 → TD-TC-021442.step1.auth-only.json, TD-TC-021442.step2.cancellation.json<br>TC-021443 → TD-TC-021443.step1.auth-only.json, TD-TC-021443.step2.cancellation.json<br>TC-021447 → TD-TC-021447.step1.auth-only.json, TD-TC-021447.step2.cancellation.json<br>TC-021449 → TD-TC-021449.step1.auth-only.json, TD-TC-021449.step2.completion.json, TD-TC-021449.step3.reversal.json<br>TC-021450 → TD-TC-021450.step1.auth-only.json, TD-TC-021450.step2.completion.json, TD-TC-021450.step3.timeout-reversal.json<br>TC-021453 → TD-TC-021453.step1.auth-only.json, TD-TC-021453.step2.cancellation.json, TD-TC-021453.step3.cancellation.json<br>TC-021454 → TD-TC-021454.step1.auth-only.json, TD-TC-021454.step2.cancellation.json, TD-TC-021454.step3.totals.json<br>TC-021672 → TD-TC-021672.step1.purchase.json, TD-TC-021672.step2.reversal.json, TD-TC-021672.step3.reversal.json<br>TC-021674 → TD-TC-021674.step1.purchase.json, TD-TC-021674.step2.reversal.json, TD-TC-021674.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-021152.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0331' (March 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3103'; the file repeats '0331', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (3103)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021152** (BR23_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021152.step1.purchase.json`, `TD-TC-021152.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021152.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561063288317512`**<br>• **Card Discretionary Block Data** = **`0331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`211521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-021152.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5561063288317512`**<br>• **Card Discretionary Block Data** = **`0331`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`UGYDEK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-021152.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0331' (March 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3103'; the file repeats '0331', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0331` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3103` - the expiry as YYMM (the original's MMYY `0331` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (3103)<br><br>**Check by hand:** step 2, [TD-TC-021152.step2.reversal.json line 15](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021152.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-021097 → TD-TC-021097.step1.purchase.json, TD-TC-021097.step2.reversal.json, TD-TC-021097.step3.totals.json<br>TC-021098 → TD-TC-021098.step1.purchase.json, TD-TC-021098.step2.totals.json<br>TC-021114 → TD-TC-021114.step1.purchase.json, TD-TC-021114.step2.reversal.json, TD-TC-021114.step3.totals.json<br>TC-021115 → TD-TC-021115.step1.purchase.json, TD-TC-021115.step2.totals.json<br>TC-021132 → TD-TC-021132.step1.purchase.json, TD-TC-021132.step2.reversal.json, TD-TC-021132.step3.totals.json<br>TC-021133 → TD-TC-021133.step1.purchase.json, TD-TC-021133.step2.totals.json<br>TC-021148 → TD-TC-021148.step1.purchase.json, TD-TC-021148.step2.reversal.json, TD-TC-021148.step3.totals.json<br>TC-021149 → TD-TC-021149.step1.purchase.json, TD-TC-021149.step2.totals.json<br>TC-021164 → TD-TC-021164.step1.purchase.json, TD-TC-021164.step2.reversal.json, TD-TC-021164.step3.totals.json<br>TC-021165 → TD-TC-021165.step1.purchase.json, TD-TC-021165.step2.totals.json<br>TC-021180 → TD-TC-021180.step1.purchase.json, TD-TC-021180.step2.reversal.json, TD-TC-021180.step3.totals.json<br>TC-021181 → TD-TC-021181.step1.purchase.json, TD-TC-021181.step2.totals.json<br>TC-021196 → TD-TC-021196.step1.purchase.json, TD-TC-021196.step2.reversal.json, TD-TC-021196.step3.totals.json<br>TC-021197 → TD-TC-021197.step1.purchase.json, TD-TC-021197.step2.totals.json<br>TC-021212 → TD-TC-021212.step1.purchase.json, TD-TC-021212.step2.reversal.json, TD-TC-021212.step3.totals.json<br>TC-021213 → TD-TC-021213.step1.purchase.json, TD-TC-021213.step2.totals.json<br>TC-021243 → TD-TC-021243.step1.auth-only.json, TD-TC-021243.step2.completion.json, TD-TC-021243.step3.totals.json<br>TC-021244 → TD-TC-021244.step1.auth-only.json, TD-TC-021244.step2.totals.json<br>TC-021283 → TD-TC-021283.step1.auth-only.json, TD-TC-021283.step2.completion.json, TD-TC-021283.step3.totals.json<br>TC-021284 → TD-TC-021284.step1.auth-only.json, TD-TC-021284.step2.totals.json<br>TC-021319 → TD-TC-021319.step1.auth-only.json, TD-TC-021319.step2.completion.json, TD-TC-021319.step3.totals.json<br>TC-021320 → TD-TC-021320.step1.auth-only.json, TD-TC-021320.step2.totals.json<br>TC-021357 → TD-TC-021357.step1.auth-only.json, TD-TC-021357.step2.completion.json, TD-TC-021357.step3.totals.json<br>TC-021358 → TD-TC-021358.step1.auth-only.json, TD-TC-021358.step2.totals.json<br>TC-021390 → TD-TC-021390.step1.auth-only.json, TD-TC-021390.step2.completion.json, TD-TC-021390.step3.totals.json<br>TC-021391 → TD-TC-021391.step1.auth-only.json, TD-TC-021391.step2.totals.json<br>TC-021423 → TD-TC-021423.step1.auth-only.json, TD-TC-021423.step2.completion.json, TD-TC-021423.step3.totals.json<br>TC-021424 → TD-TC-021424.step1.auth-only.json, TD-TC-021424.step2.totals.json<br>TC-021455 → TD-TC-021455.step1.auth-only.json, TD-TC-021455.step2.completion.json, TD-TC-021455.step3.totals.json<br>TC-021456 → TD-TC-021456.step1.auth-only.json, TD-TC-021456.step2.totals.json<br>TC-021489 → TD-TC-021489.step1.auth-only.json, TD-TC-021489.step2.completion.json, TD-TC-021489.step3.totals.json<br>TC-021490 → TD-TC-021490.step1.auth-only.json, TD-TC-021490.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** bucket nets to 0/0 (not sent), grand total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Reversal −count/−amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021097** (BR23_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-021097.step1.purchase.json`, `TD-TC-021097.step2.reversal.json`, `TD-TC-021097.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021097.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569366922944472`**<br>• **Card Discretionary Block Data** = **`31122013841949183410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021097.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569366922944472`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210971`**<br>• **Approval Number** = **`SARA13`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-021097.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`0AYPT3II`**<br>• **Software Version** = **`YQWO3M19`**<br>• **Firmware Version** = **`NUUYKHD1`**<br>• **Sequence Number** = **`210972`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** bucket nets to 0/0 (not sent), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-021097.step3.totals.json line 5](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021097.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-021719 → TD-TC-021719.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-021719.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562302134716280' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Account Number of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021719** (BR23_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-021719.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5562302134716280`** ❌<br>• **Card Discretionary Block Data** = **`27052011717659895510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-021719.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562302134716280' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5562302134716280` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Account Number of exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-021719.json line 14](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021719.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-021086 → TD-TC-021086.step1.purchase.json, TD-TC-021086.step2.reversal.json<br>TC-021087 → TD-TC-021087.step1.purchase.json, TD-TC-021087.step2.timeout-reversal.json<br>TC-021088 → TD-TC-021088.step1.purchase.json, TD-TC-021088.step2.timeout-reversal.json<br>TC-021092 → TD-TC-021092.step1.purchase.json, TD-TC-021092.step2.timeout-reversal.json, TD-TC-021092.step3.timeout-reversal.json<br>TC-021093 → TD-TC-021093.step1.purchase.json, TD-TC-021093.step2.timeout-reversal.json<br>TC-021102 → TD-TC-021102.step1.purchase.json, TD-TC-021102.step2.reversal.json<br>TC-021103 → TD-TC-021103.step1.purchase.json, TD-TC-021103.step2.reversal.json<br>TC-021104 → TD-TC-021104.step1.purchase.json, TD-TC-021104.step2.timeout-reversal.json<br>TC-021105 → TD-TC-021105.step1.purchase.json, TD-TC-021105.step2.timeout-reversal.json<br>TC-021109 → TD-TC-021109.step1.purchase.json, TD-TC-021109.step2.timeout-reversal.json, TD-TC-021109.step3.timeout-reversal.json<br>TC-021110 → TD-TC-021110.step1.purchase.json, TD-TC-021110.step2.timeout-reversal.json<br>TC-021120 → TD-TC-021120.step1.purchase.json, TD-TC-021120.step2.reversal.json<br>TC-021121 → TD-TC-021121.step1.purchase.json, TD-TC-021121.step2.reversal.json<br>TC-021122 → TD-TC-021122.step1.purchase.json, TD-TC-021122.step2.timeout-reversal.json<br>TC-021123 → TD-TC-021123.step1.purchase.json, TD-TC-021123.step2.timeout-reversal.json<br>TC-021127 → TD-TC-021127.step1.purchase.json, TD-TC-021127.step2.timeout-reversal.json, TD-TC-021127.step3.timeout-reversal.json<br>TC-021128 → TD-TC-021128.step1.purchase.json, TD-TC-021128.step2.timeout-reversal.json<br>TC-021136 → TD-TC-021136.step1.purchase.json, TD-TC-021136.step2.reversal.json<br>TC-021137 → TD-TC-021137.step1.purchase.json, TD-TC-021137.step2.reversal.json<br>TC-021138 → TD-TC-021138.step1.purchase.json, TD-TC-021138.step2.timeout-reversal.json<br>TC-021139 → TD-TC-021139.step1.purchase.json, TD-TC-021139.step2.timeout-reversal.json<br>TC-021143 → TD-TC-021143.step1.purchase.json, TD-TC-021143.step2.timeout-reversal.json, TD-TC-021143.step3.timeout-reversal.json<br>TC-021144 → TD-TC-021144.step1.purchase.json, TD-TC-021144.step2.timeout-reversal.json<br>TC-021152 → TD-TC-021152.step1.purchase.json, TD-TC-021152.step2.reversal.json<br>TC-021153 → TD-TC-021153.step1.purchase.json, TD-TC-021153.step2.reversal.json<br>TC-021154 → TD-TC-021154.step1.purchase.json, TD-TC-021154.step2.timeout-reversal.json<br>TC-021155 → TD-TC-021155.step1.purchase.json, TD-TC-021155.step2.timeout-reversal.json<br>TC-021159 → TD-TC-021159.step1.purchase.json, TD-TC-021159.step2.timeout-reversal.json, TD-TC-021159.step3.timeout-reversal.json<br>TC-021160 → TD-TC-021160.step1.purchase.json, TD-TC-021160.step2.timeout-reversal.json<br>TC-021168 → TD-TC-021168.step1.purchase.json, TD-TC-021168.step2.reversal.json<br>TC-021169 → TD-TC-021169.step1.purchase.json, TD-TC-021169.step2.reversal.json<br>TC-021170 → TD-TC-021170.step1.purchase.json, TD-TC-021170.step2.timeout-reversal.json<br>TC-021171 → TD-TC-021171.step1.purchase.json, TD-TC-021171.step2.timeout-reversal.json<br>TC-021175 → TD-TC-021175.step1.purchase.json, TD-TC-021175.step2.timeout-reversal.json, TD-TC-021175.step3.timeout-reversal.json<br>TC-021176 → TD-TC-021176.step1.purchase.json, TD-TC-021176.step2.timeout-reversal.json<br>TC-021184 → TD-TC-021184.step1.purchase.json, TD-TC-021184.step2.reversal.json<br>TC-021185 → TD-TC-021185.step1.purchase.json, TD-TC-021185.step2.reversal.json<br>TC-021186 → TD-TC-021186.step1.purchase.json, TD-TC-021186.step2.timeout-reversal.json<br>TC-021187 → TD-TC-021187.step1.purchase.json, TD-TC-021187.step2.timeout-reversal.json<br>TC-021191 → TD-TC-021191.step1.purchase.json, TD-TC-021191.step2.timeout-reversal.json, TD-TC-021191.step3.timeout-reversal.json<br>TC-021192 → TD-TC-021192.step1.purchase.json, TD-TC-021192.step2.timeout-reversal.json<br>TC-021200 → TD-TC-021200.step1.purchase.json, TD-TC-021200.step2.reversal.json<br>TC-021201 → TD-TC-021201.step1.purchase.json, TD-TC-021201.step2.reversal.json<br>TC-021202 → TD-TC-021202.step1.purchase.json, TD-TC-021202.step2.timeout-reversal.json<br>TC-021203 → TD-TC-021203.step1.purchase.json, TD-TC-021203.step2.timeout-reversal.json<br>TC-021207 → TD-TC-021207.step1.purchase.json, TD-TC-021207.step2.timeout-reversal.json, TD-TC-021207.step3.timeout-reversal.json<br>TC-021208 → TD-TC-021208.step1.purchase.json, TD-TC-021208.step2.timeout-reversal.json<br>TC-021227 → TD-TC-021227.step1.auth-only.json, TD-TC-021227.step2.cancellation.json<br>TC-021228 → TD-TC-021228.step1.auth-only.json, TD-TC-021228.step2.cancellation.json<br>TC-021229 → TD-TC-021229.step1.auth-only.json, TD-TC-021229.step2.completion.json<br>TC-021230 → TD-TC-021230.step1.auth-only.json, TD-TC-021230.step2.completion.json<br>TC-021241 → TD-TC-021241.step1.auth-only.json, TD-TC-021241.step2.cancellation.json, TD-TC-021241.step3.cancellation.json<br>TC-021249 → TD-TC-021249.step1.auth-only.json, TD-TC-021249.step2.completion.json<br>TC-021266 → TD-TC-021266.step1.auth-only.json, TD-TC-021266.step2.cancellation.json<br>TC-021267 → TD-TC-021267.step1.auth-only.json, TD-TC-021267.step2.cancellation.json<br>TC-021268 → TD-TC-021268.step1.auth-only.json, TD-TC-021268.step2.completion.json<br>TC-021269 → TD-TC-021269.step1.auth-only.json, TD-TC-021269.step2.completion.json<br>TC-021281 → TD-TC-021281.step1.auth-only.json, TD-TC-021281.step2.cancellation.json, TD-TC-021281.step3.cancellation.json<br>TC-021287 → TD-TC-021287.step1.auth-only.json, TD-TC-021287.step2.completion.json<br>TC-021305 → TD-TC-021305.step1.auth-only.json, TD-TC-021305.step2.cancellation.json<br>TC-021306 → TD-TC-021306.step1.auth-only.json, TD-TC-021306.step2.cancellation.json<br>TC-021307 → TD-TC-021307.step1.auth-only.json, TD-TC-021307.step2.completion.json<br>TC-021308 → TD-TC-021308.step1.auth-only.json, TD-TC-021308.step2.completion.json<br>TC-021317 → TD-TC-021317.step1.auth-only.json, TD-TC-021317.step2.cancellation.json, TD-TC-021317.step3.cancellation.json<br>TC-021322 → TD-TC-021322.step1.auth-only.json, TD-TC-021322.step2.completion.json<br>TC-021329 → TD-TC-021329.json<br>TC-021330 → TD-TC-021330.json<br>TC-021343 → TD-TC-021343.step1.auth-only.json, TD-TC-021343.step2.cancellation.json<br>TC-021344 → TD-TC-021344.step1.auth-only.json, TD-TC-021344.step2.cancellation.json<br>TC-021345 → TD-TC-021345.step1.auth-only.json, TD-TC-021345.step2.completion.json<br>TC-021346 → TD-TC-021346.step1.auth-only.json, TD-TC-021346.step2.completion.json<br>TC-021355 → TD-TC-021355.step1.auth-only.json, TD-TC-021355.step2.cancellation.json, TD-TC-021355.step3.cancellation.json<br>TC-021360 → TD-TC-021360.step1.auth-only.json, TD-TC-021360.step2.completion.json<br>TC-021376 → TD-TC-021376.step1.auth-only.json, TD-TC-021376.step2.cancellation.json<br>TC-021377 → TD-TC-021377.step1.auth-only.json, TD-TC-021377.step2.cancellation.json<br>TC-021378 → TD-TC-021378.step1.auth-only.json, TD-TC-021378.step2.completion.json<br>TC-021379 → TD-TC-021379.step1.auth-only.json, TD-TC-021379.step2.completion.json<br>TC-021388 → TD-TC-021388.step1.auth-only.json, TD-TC-021388.step2.cancellation.json, TD-TC-021388.step3.cancellation.json<br>TC-021393 → TD-TC-021393.step1.auth-only.json, TD-TC-021393.step2.completion.json<br>TC-021409 → TD-TC-021409.step1.auth-only.json, TD-TC-021409.step2.cancellation.json<br>TC-021410 → TD-TC-021410.step1.auth-only.json, TD-TC-021410.step2.cancellation.json<br>TC-021411 → TD-TC-021411.step1.auth-only.json, TD-TC-021411.step2.completion.json<br>TC-021412 → TD-TC-021412.step1.auth-only.json, TD-TC-021412.step2.completion.json<br>TC-021421 → TD-TC-021421.step1.auth-only.json, TD-TC-021421.step2.cancellation.json, TD-TC-021421.step3.cancellation.json<br>TC-021426 → TD-TC-021426.step1.auth-only.json, TD-TC-021426.step2.completion.json<br>TC-021442 → TD-TC-021442.step1.auth-only.json, TD-TC-021442.step2.cancellation.json<br>TC-021443 → TD-TC-021443.step1.auth-only.json, TD-TC-021443.step2.cancellation.json<br>TC-021444 → TD-TC-021444.step1.auth-only.json, TD-TC-021444.step2.completion.json<br>TC-021445 → TD-TC-021445.step1.auth-only.json, TD-TC-021445.step2.completion.json<br>TC-021453 → TD-TC-021453.step1.auth-only.json, TD-TC-021453.step2.cancellation.json, TD-TC-021453.step3.cancellation.json<br>TC-021457 → TD-TC-021457.step1.auth-only.json, TD-TC-021457.step2.completion.json<br>TC-021475 → TD-TC-021475.step1.auth-only.json, TD-TC-021475.step2.cancellation.json<br>TC-021476 → TD-TC-021476.step1.auth-only.json, TD-TC-021476.step2.cancellation.json<br>TC-021477 → TD-TC-021477.step1.auth-only.json, TD-TC-021477.step2.completion.json<br>TC-021478 → TD-TC-021478.step1.auth-only.json, TD-TC-021478.step2.completion.json<br>TC-021487 → TD-TC-021487.step1.auth-only.json, TD-TC-021487.step2.cancellation.json, TD-TC-021487.step3.cancellation.json<br>TC-021492 → TD-TC-021492.step1.auth-only.json, TD-TC-021492.step2.completion.json<br>TC-021552 → TD-TC-021552.json<br>TC-021553 → TD-TC-021553.json<br>TC-021572 → TD-TC-021572.json<br>TC-021573 → TD-TC-021573.json<br>TC-021592 → TD-TC-021592.json<br>TC-021593 → TD-TC-021593.json<br>TC-021612 → TD-TC-021612.json<br>TC-021613 → TD-TC-021613.json<br>TC-021632 → TD-TC-021632.json<br>TC-021633 → TD-TC-021633.json<br>TC-021664 → TD-TC-021664.step1.purchase.json, TD-TC-021664.step2.reversal.json, TD-TC-021664.step3.reversal.json<br>TC-021666 → TD-TC-021666.step1.purchase.json, TD-TC-021666.step2.reversal.json, TD-TC-021666.step3.reversal.json<br>TC-021668 → TD-TC-021668.step1.purchase.json, TD-TC-021668.step2.reversal.json, TD-TC-021668.step3.reversal.json<br>TC-021670 → TD-TC-021670.step1.purchase.json, TD-TC-021670.step2.reversal.json, TD-TC-021670.step3.reversal.json<br>TC-021672 → TD-TC-021672.step1.purchase.json, TD-TC-021672.step2.reversal.json, TD-TC-021672.step3.reversal.json<br>TC-021674 → TD-TC-021674.step1.purchase.json, TD-TC-021674.step2.reversal.json, TD-TC-021674.step3.reversal.json<br>TC-021676 → TD-TC-021676.step1.purchase.json, TD-TC-021676.step2.reversal.json, TD-TC-021676.step3.reversal.json<br>TC-021707 → TD-TC-021707.json<br>TC-021708 → TD-TC-021708.json<br>TC-021709 → TD-TC-021709.json<br>TC-021710 → TD-TC-021710.json<br>TC-021711 → TD-TC-021711.json<br>TC-021712 → TD-TC-021712.json<br>TC-021714 → TD-TC-021714.json<br>TC-021715 → TD-TC-021715.json<br>TC-021717 → TD-TC-021717.json<br>TC-021718 → TD-TC-021718.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-021085.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021086** (BR23_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-021086.step1.purchase.json`, `TD-TC-021086.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021086.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5563542412987009`**<br>• **Card Discretionary Block Data** = **`28022012708812263210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021086.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563542412987009`**<br>• **Card Discretionary Block Data** = **`2802`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210861`**<br>• **Approval Number** = **`OST62S`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-021086.step1.purchase.json line 10](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021086.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-021184 → TD-TC-021184.step1.purchase.json, TD-TC-021184.step2.reversal.json<br>TC-021185 → TD-TC-021185.step1.purchase.json, TD-TC-021185.step2.reversal.json<br>TC-021186 → TD-TC-021186.step1.purchase.json, TD-TC-021186.step2.timeout-reversal.json<br>TC-021187 → TD-TC-021187.step1.purchase.json, TD-TC-021187.step2.timeout-reversal.json<br>TC-021191 → TD-TC-021191.step1.purchase.json, TD-TC-021191.step2.timeout-reversal.json, TD-TC-021191.step3.timeout-reversal.json<br>TC-021192 → TD-TC-021192.step1.purchase.json, TD-TC-021192.step2.timeout-reversal.json<br>TC-021442 → TD-TC-021442.step1.auth-only.json, TD-TC-021442.step2.cancellation.json<br>TC-021443 → TD-TC-021443.step1.auth-only.json, TD-TC-021443.step2.cancellation.json<br>TC-021444 → TD-TC-021444.step1.auth-only.json, TD-TC-021444.step2.completion.json<br>TC-021445 → TD-TC-021445.step1.auth-only.json, TD-TC-021445.step2.completion.json<br>TC-021453 → TD-TC-021453.step1.auth-only.json, TD-TC-021453.step2.cancellation.json, TD-TC-021453.step3.cancellation.json<br>TC-021457 → TD-TC-021457.step1.auth-only.json, TD-TC-021457.step2.completion.json<br>TC-021709 → TD-TC-021709.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021184** (BR23_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021184.step1.purchase.json`, `TD-TC-021184.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021184.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5532552478107671`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`211841`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-021184.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5532552478107671`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`NVRH6E`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-021184.step1.purchase.json line 27](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021184.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-021709 → TD-TC-021709.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021709** (BR23_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-021709.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5560990762254004`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Sequence Number** = **`217091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-021709.json line 27](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021709.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-021718 → TD-TC-021718.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021718** (BR23_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-021718.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`217181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-021718.json line 15](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021718.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-021089 → TD-TC-021089.json<br>TC-021090 → TD-TC-021090.step1.purchase.json, TD-TC-021090.step2.reversal.json<br>TC-021091 → TD-TC-021091.step1.purchase.json, TD-TC-021091.step2.timeout-reversal.json<br>TC-021094 → TD-TC-021094.step1.purchase.json, TD-TC-021094.step2.timeout-reversal.json<br>TC-021095 → TD-TC-021095.step1.purchase.json, TD-TC-021095.step2.timeout-reversal.json<br>TC-021096 → TD-TC-021096.step1.purchase.json, TD-TC-021096.step2.timeout-reversal.json, TD-TC-021096.step3.timeout-reversal.json, TD-TC-021096.step4.timeout-reversal.json<br>TC-021097 → TD-TC-021097.step1.purchase.json, TD-TC-021097.step2.reversal.json, TD-TC-021097.step3.totals.json<br>TC-021098 → TD-TC-021098.step1.purchase.json, TD-TC-021098.step2.totals.json<br>TC-021099 → TD-TC-021099.json<br>TC-021101 → TD-TC-021101.json<br>TC-021106 → TD-TC-021106.json<br>TC-021107 → TD-TC-021107.step1.purchase.json, TD-TC-021107.step2.reversal.json<br>TC-021108 → TD-TC-021108.step1.purchase.json, TD-TC-021108.step2.timeout-reversal.json<br>TC-021111 → TD-TC-021111.step1.purchase.json, TD-TC-021111.step2.timeout-reversal.json<br>TC-021112 → TD-TC-021112.step1.purchase.json, TD-TC-021112.step2.timeout-reversal.json<br>TC-021113 → TD-TC-021113.step1.purchase.json, TD-TC-021113.step2.timeout-reversal.json, TD-TC-021113.step3.timeout-reversal.json, TD-TC-021113.step4.timeout-reversal.json<br>TC-021114 → TD-TC-021114.step1.purchase.json, TD-TC-021114.step2.reversal.json, TD-TC-021114.step3.totals.json<br>TC-021115 → TD-TC-021115.step1.purchase.json, TD-TC-021115.step2.totals.json<br>TC-021116 → TD-TC-021116.json<br>TC-021118 → TD-TC-021118.step1.purchase.json, TD-TC-021118.step2.reversal.json<br>TC-021119 → TD-TC-021119.json<br>TC-021124 → TD-TC-021124.json<br>TC-021125 → TD-TC-021125.step1.purchase.json, TD-TC-021125.step2.reversal.json<br>TC-021126 → TD-TC-021126.step1.purchase.json, TD-TC-021126.step2.timeout-reversal.json<br>TC-021129 → TD-TC-021129.step1.purchase.json, TD-TC-021129.step2.timeout-reversal.json<br>TC-021130 → TD-TC-021130.step1.purchase.json, TD-TC-021130.step2.timeout-reversal.json<br>TC-021131 → TD-TC-021131.step1.purchase.json, TD-TC-021131.step2.timeout-reversal.json, TD-TC-021131.step3.timeout-reversal.json, TD-TC-021131.step4.timeout-reversal.json<br>TC-021132 → TD-TC-021132.step1.purchase.json, TD-TC-021132.step2.reversal.json, TD-TC-021132.step3.totals.json<br>TC-021133 → TD-TC-021133.step1.purchase.json, TD-TC-021133.step2.totals.json<br>TC-021135 → TD-TC-021135.json<br>TC-021140 → TD-TC-021140.json<br>TC-021141 → TD-TC-021141.step1.purchase.json, TD-TC-021141.step2.reversal.json<br>TC-021142 → TD-TC-021142.step1.purchase.json, TD-TC-021142.step2.timeout-reversal.json<br>TC-021145 → TD-TC-021145.step1.purchase.json, TD-TC-021145.step2.timeout-reversal.json<br>TC-021146 → TD-TC-021146.step1.purchase.json, TD-TC-021146.step2.timeout-reversal.json<br>TC-021147 → TD-TC-021147.step1.purchase.json, TD-TC-021147.step2.timeout-reversal.json, TD-TC-021147.step3.timeout-reversal.json, TD-TC-021147.step4.timeout-reversal.json<br>TC-021148 → TD-TC-021148.step1.purchase.json, TD-TC-021148.step2.reversal.json, TD-TC-021148.step3.totals.json<br>TC-021149 → TD-TC-021149.step1.purchase.json, TD-TC-021149.step2.totals.json<br>TC-021151 → TD-TC-021151.json<br>TC-021156 → TD-TC-021156.json<br>TC-021157 → TD-TC-021157.step1.purchase.json, TD-TC-021157.step2.reversal.json<br>TC-021158 → TD-TC-021158.step1.purchase.json, TD-TC-021158.step2.timeout-reversal.json<br>TC-021161 → TD-TC-021161.step1.purchase.json, TD-TC-021161.step2.timeout-reversal.json<br>TC-021162 → TD-TC-021162.step1.purchase.json, TD-TC-021162.step2.timeout-reversal.json<br>TC-021163 → TD-TC-021163.step1.purchase.json, TD-TC-021163.step2.timeout-reversal.json, TD-TC-021163.step3.timeout-reversal.json, TD-TC-021163.step4.timeout-reversal.json<br>TC-021164 → TD-TC-021164.step1.purchase.json, TD-TC-021164.step2.reversal.json, TD-TC-021164.step3.totals.json<br>TC-021165 → TD-TC-021165.step1.purchase.json, TD-TC-021165.step2.totals.json<br>TC-021167 → TD-TC-021167.json<br>TC-021172 → TD-TC-021172.json<br>TC-021173 → TD-TC-021173.step1.purchase.json, TD-TC-021173.step2.reversal.json<br>TC-021174 → TD-TC-021174.step1.purchase.json, TD-TC-021174.step2.timeout-reversal.json<br>TC-021177 → TD-TC-021177.step1.purchase.json, TD-TC-021177.step2.timeout-reversal.json<br>TC-021178 → TD-TC-021178.step1.purchase.json, TD-TC-021178.step2.timeout-reversal.json<br>TC-021179 → TD-TC-021179.step1.purchase.json, TD-TC-021179.step2.timeout-reversal.json, TD-TC-021179.step3.timeout-reversal.json, TD-TC-021179.step4.timeout-reversal.json<br>TC-021180 → TD-TC-021180.step1.purchase.json, TD-TC-021180.step2.reversal.json, TD-TC-021180.step3.totals.json<br>TC-021181 → TD-TC-021181.step1.purchase.json, TD-TC-021181.step2.totals.json<br>TC-021183 → TD-TC-021183.json<br>TC-021188 → TD-TC-021188.json<br>TC-021189 → TD-TC-021189.step1.purchase.json, TD-TC-021189.step2.reversal.json<br>TC-021190 → TD-TC-021190.step1.purchase.json, TD-TC-021190.step2.timeout-reversal.json<br>TC-021193 → TD-TC-021193.step1.purchase.json, TD-TC-021193.step2.timeout-reversal.json<br>TC-021194 → TD-TC-021194.step1.purchase.json, TD-TC-021194.step2.timeout-reversal.json<br>TC-021195 → TD-TC-021195.step1.purchase.json, TD-TC-021195.step2.timeout-reversal.json, TD-TC-021195.step3.timeout-reversal.json, TD-TC-021195.step4.timeout-reversal.json<br>TC-021196 → TD-TC-021196.step1.purchase.json, TD-TC-021196.step2.reversal.json, TD-TC-021196.step3.totals.json<br>TC-021197 → TD-TC-021197.step1.purchase.json, TD-TC-021197.step2.totals.json<br>TC-021199 → TD-TC-021199.json<br>TC-021204 → TD-TC-021204.json<br>TC-021205 → TD-TC-021205.step1.purchase.json, TD-TC-021205.step2.reversal.json<br>TC-021206 → TD-TC-021206.step1.purchase.json, TD-TC-021206.step2.timeout-reversal.json<br>TC-021209 → TD-TC-021209.step1.purchase.json, TD-TC-021209.step2.timeout-reversal.json<br>TC-021210 → TD-TC-021210.step1.purchase.json, TD-TC-021210.step2.timeout-reversal.json<br>TC-021211 → TD-TC-021211.step1.purchase.json, TD-TC-021211.step2.timeout-reversal.json, TD-TC-021211.step3.timeout-reversal.json, TD-TC-021211.step4.timeout-reversal.json<br>TC-021212 → TD-TC-021212.step1.purchase.json, TD-TC-021212.step2.reversal.json, TD-TC-021212.step3.totals.json<br>TC-021213 → TD-TC-021213.step1.purchase.json, TD-TC-021213.step2.totals.json<br>TC-021215 → TD-TC-021215.json<br>TC-021216 → TD-TC-021216.json<br>TC-021217 → TD-TC-021217.json<br>TC-021218 → TD-TC-021218.json<br>TC-021219 → TD-TC-021219.json<br>TC-021220 → TD-TC-021220.json<br>TC-021221 → TD-TC-021221.json<br>TC-021222 → TD-TC-021222.json<br>TC-021223 → TD-TC-021223.json<br>TC-021224 → TD-TC-021224.json<br>TC-021225 → TD-TC-021225.json<br>TC-021226 → TD-TC-021226.json<br>TC-021231 → TD-TC-021231.json<br>TC-021232 → TD-TC-021232.json<br>TC-021233 → TD-TC-021233.step1.auth-only.json, TD-TC-021233.step2.cancellation.json<br>TC-021234 → TD-TC-021234.step1.auth-only.json, TD-TC-021234.step2.completion.json<br>TC-021235 → TD-TC-021235.step1.auth-only.json, TD-TC-021235.step2.completion.json, TD-TC-021235.step3.reversal.json<br>TC-021236 → TD-TC-021236.step1.auth-only.json, TD-TC-021236.step2.completion.json, TD-TC-021236.step3.timeout-reversal.json<br>TC-021237 → TD-TC-021237.step1.auth-only.json, TD-TC-021237.step2.completion.json<br>TC-021238 → TD-TC-021238.step1.auth-only.json, TD-TC-021238.step2.completion.json<br>TC-021239 → TD-TC-021239.step1.auth-only.json, TD-TC-021239.step2.completion.json<br>TC-021240 → TD-TC-021240.step1.auth-only.json, TD-TC-021240.step2.completion.json<br>TC-021242 → TD-TC-021242.step1.auth-only.json, TD-TC-021242.step2.cancellation.json, TD-TC-021242.step3.totals.json<br>TC-021243 → TD-TC-021243.step1.auth-only.json, TD-TC-021243.step2.completion.json, TD-TC-021243.step3.totals.json<br>TC-021244 → TD-TC-021244.step1.auth-only.json, TD-TC-021244.step2.totals.json<br>TC-021245 → TD-TC-021245.json<br>TC-021246 → TD-TC-021246.json<br>TC-021247 → TD-TC-021247.json<br>TC-021248 → TD-TC-021248.json<br>TC-021250 → TD-TC-021250.json<br>TC-021251 → TD-TC-021251.json<br>TC-021253 → TD-TC-021253.json<br>TC-021254 → TD-TC-021254.json<br>TC-021255 → TD-TC-021255.json<br>TC-021256 → TD-TC-021256.json<br>TC-021257 → TD-TC-021257.json<br>TC-021258 → TD-TC-021258.json<br>TC-021259 → TD-TC-021259.json<br>TC-021260 → TD-TC-021260.json<br>TC-021261 → TD-TC-021261.json<br>TC-021262 → TD-TC-021262.json<br>TC-021263 → TD-TC-021263.json<br>TC-021264 → TD-TC-021264.json<br>TC-021265 → TD-TC-021265.json<br>TC-021270 → TD-TC-021270.json<br>TC-021271 → TD-TC-021271.json<br>TC-021272 → TD-TC-021272.json<br>TC-021273 → TD-TC-021273.step1.auth-only.json, TD-TC-021273.step2.cancellation.json<br>TC-021274 → TD-TC-021274.step1.auth-only.json, TD-TC-021274.step2.completion.json<br>TC-021275 → TD-TC-021275.step1.auth-only.json, TD-TC-021275.step2.completion.json, TD-TC-021275.step3.reversal.json<br>TC-021276 → TD-TC-021276.step1.auth-only.json, TD-TC-021276.step2.completion.json, TD-TC-021276.step3.timeout-reversal.json<br>TC-021277 → TD-TC-021277.step1.auth-only.json, TD-TC-021277.step2.completion.json<br>TC-021278 → TD-TC-021278.step1.auth-only.json, TD-TC-021278.step2.completion.json<br>TC-021279 → TD-TC-021279.step1.auth-only.json, TD-TC-021279.step2.completion.json<br>TC-021280 → TD-TC-021280.step1.auth-only.json, TD-TC-021280.step2.completion.json<br>TC-021282 → TD-TC-021282.step1.auth-only.json, TD-TC-021282.step2.cancellation.json, TD-TC-021282.step3.totals.json<br>TC-021283 → TD-TC-021283.step1.auth-only.json, TD-TC-021283.step2.completion.json, TD-TC-021283.step3.totals.json<br>TC-021284 → TD-TC-021284.step1.auth-only.json, TD-TC-021284.step2.totals.json<br>TC-021285 → TD-TC-021285.json<br>TC-021286 → TD-TC-021286.json<br>TC-021288 → TD-TC-021288.json<br>TC-021289 → TD-TC-021289.json<br>TC-021291 → TD-TC-021291.json<br>TC-021292 → TD-TC-021292.step1.auth-only.json, TD-TC-021292.step2.cancellation.json<br>TC-021293 → TD-TC-021293.step1.auth-only.json, TD-TC-021293.step2.completion.json<br>TC-021294 → TD-TC-021294.json<br>TC-021296 → TD-TC-021296.json<br>TC-021297 → TD-TC-021297.json<br>TC-021298 → TD-TC-021298.json<br>TC-021299 → TD-TC-021299.json<br>TC-021301 → TD-TC-021301.json<br>TC-021302 → TD-TC-021302.json<br>TC-021303 → TD-TC-021303.json<br>TC-021304 → TD-TC-021304.json<br>TC-021309 → TD-TC-021309.json<br>TC-021311 → TD-TC-021311.step1.auth-only.json, TD-TC-021311.step2.cancellation.json<br>TC-021312 → TD-TC-021312.step1.auth-only.json, TD-TC-021312.step2.completion.json<br>TC-021313 → TD-TC-021313.step1.auth-only.json, TD-TC-021313.step2.completion.json, TD-TC-021313.step3.reversal.json<br>TC-021314 → TD-TC-021314.step1.auth-only.json, TD-TC-021314.step2.completion.json, TD-TC-021314.step3.timeout-reversal.json<br>TC-021315 → TD-TC-021315.step1.auth-only.json, TD-TC-021315.step2.completion.json<br>TC-021316 → TD-TC-021316.step1.auth-only.json, TD-TC-021316.step2.completion.json<br>TC-021318 → TD-TC-021318.step1.auth-only.json, TD-TC-021318.step2.cancellation.json, TD-TC-021318.step3.totals.json<br>TC-021319 → TD-TC-021319.step1.auth-only.json, TD-TC-021319.step2.completion.json, TD-TC-021319.step3.totals.json<br>TC-021320 → TD-TC-021320.step1.auth-only.json, TD-TC-021320.step2.totals.json<br>TC-021321 → TD-TC-021321.json<br>TC-021323 → TD-TC-021323.json<br>TC-021324 → TD-TC-021324.json<br>TC-021327 → TD-TC-021327.json<br>TC-021328 → TD-TC-021328.json<br>TC-021331 → TD-TC-021331.json<br>TC-021332 → TD-TC-021332.json<br>TC-021334 → TD-TC-021334.json<br>TC-021335 → TD-TC-021335.json<br>TC-021336 → TD-TC-021336.json<br>TC-021337 → TD-TC-021337.json<br>TC-021339 → TD-TC-021339.json<br>TC-021340 → TD-TC-021340.json<br>TC-021341 → TD-TC-021341.json<br>TC-021342 → TD-TC-021342.json<br>TC-021347 → TD-TC-021347.json<br>TC-021349 → TD-TC-021349.step1.auth-only.json, TD-TC-021349.step2.cancellation.json<br>TC-021350 → TD-TC-021350.step1.auth-only.json, TD-TC-021350.step2.completion.json<br>TC-021351 → TD-TC-021351.step1.auth-only.json, TD-TC-021351.step2.completion.json, TD-TC-021351.step3.reversal.json<br>TC-021352 → TD-TC-021352.step1.auth-only.json, TD-TC-021352.step2.completion.json, TD-TC-021352.step3.timeout-reversal.json<br>TC-021353 → TD-TC-021353.step1.auth-only.json, TD-TC-021353.step2.completion.json<br>TC-021354 → TD-TC-021354.step1.auth-only.json, TD-TC-021354.step2.completion.json<br>TC-021356 → TD-TC-021356.step1.auth-only.json, TD-TC-021356.step2.cancellation.json, TD-TC-021356.step3.totals.json<br>TC-021357 → TD-TC-021357.step1.auth-only.json, TD-TC-021357.step2.completion.json, TD-TC-021357.step3.totals.json<br>TC-021358 → TD-TC-021358.step1.auth-only.json, TD-TC-021358.step2.totals.json<br>TC-021359 → TD-TC-021359.json<br>TC-021361 → TD-TC-021361.json<br>TC-021362 → TD-TC-021362.json<br>TC-021365 → TD-TC-021365.json<br>TC-021367 → TD-TC-021367.json<br>TC-021368 → TD-TC-021368.json<br>TC-021369 → TD-TC-021369.json<br>TC-021370 → TD-TC-021370.json<br>TC-021372 → TD-TC-021372.json<br>TC-021373 → TD-TC-021373.json<br>TC-021374 → TD-TC-021374.json<br>TC-021375 → TD-TC-021375.json<br>TC-021380 → TD-TC-021380.json<br>TC-021382 → TD-TC-021382.step1.auth-only.json, TD-TC-021382.step2.cancellation.json<br>TC-021383 → TD-TC-021383.step1.auth-only.json, TD-TC-021383.step2.completion.json<br>TC-021384 → TD-TC-021384.step1.auth-only.json, TD-TC-021384.step2.completion.json, TD-TC-021384.step3.reversal.json<br>TC-021385 → TD-TC-021385.step1.auth-only.json, TD-TC-021385.step2.completion.json, TD-TC-021385.step3.timeout-reversal.json<br>TC-021386 → TD-TC-021386.step1.auth-only.json, TD-TC-021386.step2.completion.json<br>TC-021387 → TD-TC-021387.step1.auth-only.json, TD-TC-021387.step2.completion.json<br>TC-021389 → TD-TC-021389.step1.auth-only.json, TD-TC-021389.step2.cancellation.json, TD-TC-021389.step3.totals.json<br>TC-021390 → TD-TC-021390.step1.auth-only.json, TD-TC-021390.step2.completion.json, TD-TC-021390.step3.totals.json<br>TC-021391 → TD-TC-021391.step1.auth-only.json, TD-TC-021391.step2.totals.json<br>TC-021392 → TD-TC-021392.json<br>TC-021394 → TD-TC-021394.json<br>TC-021395 → TD-TC-021395.json<br>TC-021398 → TD-TC-021398.json<br>TC-021400 → TD-TC-021400.json<br>TC-021401 → TD-TC-021401.json<br>TC-021402 → TD-TC-021402.json<br>TC-021403 → TD-TC-021403.json<br>TC-021405 → TD-TC-021405.json<br>TC-021406 → TD-TC-021406.json<br>TC-021407 → TD-TC-021407.json<br>TC-021408 → TD-TC-021408.json<br>TC-021413 → TD-TC-021413.json<br>TC-021415 → TD-TC-021415.step1.auth-only.json, TD-TC-021415.step2.cancellation.json<br>TC-021416 → TD-TC-021416.step1.auth-only.json, TD-TC-021416.step2.completion.json<br>TC-021417 → TD-TC-021417.step1.auth-only.json, TD-TC-021417.step2.completion.json, TD-TC-021417.step3.reversal.json<br>TC-021418 → TD-TC-021418.step1.auth-only.json, TD-TC-021418.step2.completion.json, TD-TC-021418.step3.timeout-reversal.json<br>TC-021419 → TD-TC-021419.step1.auth-only.json, TD-TC-021419.step2.completion.json<br>TC-021420 → TD-TC-021420.step1.auth-only.json, TD-TC-021420.step2.completion.json<br>TC-021422 → TD-TC-021422.step1.auth-only.json, TD-TC-021422.step2.cancellation.json, TD-TC-021422.step3.totals.json<br>TC-021423 → TD-TC-021423.step1.auth-only.json, TD-TC-021423.step2.completion.json, TD-TC-021423.step3.totals.json<br>TC-021424 → TD-TC-021424.step1.auth-only.json, TD-TC-021424.step2.totals.json<br>TC-021425 → TD-TC-021425.json<br>TC-021427 → TD-TC-021427.json<br>TC-021428 → TD-TC-021428.json<br>TC-021431 → TD-TC-021431.json<br>TC-021433 → TD-TC-021433.json<br>TC-021434 → TD-TC-021434.json<br>TC-021435 → TD-TC-021435.json<br>TC-021436 → TD-TC-021436.json<br>TC-021438 → TD-TC-021438.json<br>TC-021439 → TD-TC-021439.json<br>TC-021440 → TD-TC-021440.json<br>TC-021441 → TD-TC-021441.json<br>TC-021446 → TD-TC-021446.json<br>TC-021447 → TD-TC-021447.step1.auth-only.json, TD-TC-021447.step2.cancellation.json<br>TC-021448 → TD-TC-021448.step1.auth-only.json, TD-TC-021448.step2.completion.json<br>TC-021449 → TD-TC-021449.step1.auth-only.json, TD-TC-021449.step2.completion.json, TD-TC-021449.step3.reversal.json<br>TC-021450 → TD-TC-021450.step1.auth-only.json, TD-TC-021450.step2.completion.json, TD-TC-021450.step3.timeout-reversal.json<br>TC-021451 → TD-TC-021451.step1.auth-only.json, TD-TC-021451.step2.completion.json<br>TC-021452 → TD-TC-021452.step1.auth-only.json, TD-TC-021452.step2.completion.json<br>TC-021454 → TD-TC-021454.step1.auth-only.json, TD-TC-021454.step2.cancellation.json, TD-TC-021454.step3.totals.json<br>TC-021455 → TD-TC-021455.step1.auth-only.json, TD-TC-021455.step2.completion.json, TD-TC-021455.step3.totals.json<br>TC-021456 → TD-TC-021456.step1.auth-only.json, TD-TC-021456.step2.totals.json<br>TC-021458 → TD-TC-021458.json<br>TC-021459 → TD-TC-021459.json<br>TC-021463 → TD-TC-021463.json<br>TC-021464 → TD-TC-021464.json<br>TC-021466 → TD-TC-021466.json<br>TC-021467 → TD-TC-021467.json<br>TC-021468 → TD-TC-021468.json<br>TC-021469 → TD-TC-021469.json<br>TC-021471 → TD-TC-021471.json<br>TC-021472 → TD-TC-021472.json<br>TC-021473 → TD-TC-021473.json<br>TC-021474 → TD-TC-021474.json<br>TC-021479 → TD-TC-021479.json<br>TC-021481 → TD-TC-021481.step1.auth-only.json, TD-TC-021481.step2.cancellation.json<br>TC-021482 → TD-TC-021482.step1.auth-only.json, TD-TC-021482.step2.completion.json<br>TC-021483 → TD-TC-021483.step1.auth-only.json, TD-TC-021483.step2.completion.json, TD-TC-021483.step3.reversal.json<br>TC-021484 → TD-TC-021484.step1.auth-only.json, TD-TC-021484.step2.completion.json, TD-TC-021484.step3.timeout-reversal.json<br>TC-021485 → TD-TC-021485.step1.auth-only.json, TD-TC-021485.step2.completion.json<br>TC-021486 → TD-TC-021486.step1.auth-only.json, TD-TC-021486.step2.completion.json<br>TC-021488 → TD-TC-021488.step1.auth-only.json, TD-TC-021488.step2.cancellation.json, TD-TC-021488.step3.totals.json<br>TC-021489 → TD-TC-021489.step1.auth-only.json, TD-TC-021489.step2.completion.json, TD-TC-021489.step3.totals.json<br>TC-021490 → TD-TC-021490.step1.auth-only.json, TD-TC-021490.step2.totals.json<br>TC-021491 → TD-TC-021491.json<br>TC-021493 → TD-TC-021493.json<br>TC-021494 → TD-TC-021494.json<br>TC-021497 → TD-TC-021497.json<br>TC-021498 → TD-TC-021498.step1.return.json, TD-TC-021498.step2.totals.json<br>TC-021499 → TD-TC-021499.json<br>TC-021501 → TD-TC-021501.json<br>TC-021502 → TD-TC-021502.step1.return.json, TD-TC-021502.step2.totals.json<br>TC-021503 → TD-TC-021503.json<br>TC-021505 → TD-TC-021505.json<br>TC-021506 → TD-TC-021506.step1.return.json, TD-TC-021506.step2.totals.json<br>TC-021508 → TD-TC-021508.json<br>TC-021509 → TD-TC-021509.step1.return.json, TD-TC-021509.step2.totals.json<br>TC-021511 → TD-TC-021511.json<br>TC-021512 → TD-TC-021512.step1.return.json, TD-TC-021512.step2.totals.json<br>TC-021514 → TD-TC-021514.json<br>TC-021515 → TD-TC-021515.step1.return.json, TD-TC-021515.step2.totals.json<br>TC-021517 → TD-TC-021517.json<br>TC-021518 → TD-TC-021518.step1.return.json, TD-TC-021518.step2.totals.json<br>TC-021520 → TD-TC-021520.json<br>TC-021521 → TD-TC-021521.step1.return.json, TD-TC-021521.step2.totals.json<br>TC-021523 → TD-TC-021523.json<br>TC-021524 → TD-TC-021524.step1.balance-inquiry.json, TD-TC-021524.step2.totals.json<br>TC-021525 → TD-TC-021525.json<br>TC-021527 → TD-TC-021527.json<br>TC-021528 → TD-TC-021528.step1.balance-inquiry.json, TD-TC-021528.step2.totals.json<br>TC-021529 → TD-TC-021529.json<br>TC-021531 → TD-TC-021531.json<br>TC-021532 → TD-TC-021532.step1.balance-inquiry.json, TD-TC-021532.step2.totals.json<br>TC-021534 → TD-TC-021534.json<br>TC-021535 → TD-TC-021535.step1.balance-inquiry.json, TD-TC-021535.step2.totals.json<br>TC-021537 → TD-TC-021537.json<br>TC-021538 → TD-TC-021538.step1.balance-inquiry.json, TD-TC-021538.step2.totals.json<br>TC-021540 → TD-TC-021540.json<br>TC-021541 → TD-TC-021541.step1.balance-inquiry.json, TD-TC-021541.step2.totals.json<br>TC-021543 → TD-TC-021543.json<br>TC-021544 → TD-TC-021544.step1.balance-inquiry.json, TD-TC-021544.step2.totals.json<br>TC-021546 → TD-TC-021546.json<br>TC-021547 → TD-TC-021547.step1.balance-inquiry.json, TD-TC-021547.step2.totals.json<br>TC-021549 → TD-TC-021549.json<br>TC-021550 → TD-TC-021550.step1.sv-activation.json, TD-TC-021550.step2.totals.json<br>TC-021554 → TD-TC-021554.json<br>TC-021555 → TD-TC-021555.step1.sv-activation.json, TD-TC-021555.step2.totals.json<br>TC-021557 → TD-TC-021557.json<br>TC-021558 → TD-TC-021558.step1.sv-activation.json, TD-TC-021558.step2.totals.json<br>TC-021560 → TD-TC-021560.json<br>TC-021561 → TD-TC-021561.step1.sv-activation.json, TD-TC-021561.step2.totals.json<br>TC-021563 → TD-TC-021563.json<br>TC-021564 → TD-TC-021564.step1.sv-activation.json, TD-TC-021564.step2.totals.json<br>TC-021566 → TD-TC-021566.json<br>TC-021567 → TD-TC-021567.step1.sv-activation.json, TD-TC-021567.step2.totals.json<br>TC-021569 → TD-TC-021569.json<br>TC-021570 → TD-TC-021570.step1.sv-deactivation.json, TD-TC-021570.step2.totals.json<br>TC-021574 → TD-TC-021574.json<br>TC-021575 → TD-TC-021575.step1.sv-deactivation.json, TD-TC-021575.step2.totals.json<br>TC-021577 → TD-TC-021577.json<br>TC-021578 → TD-TC-021578.step1.sv-deactivation.json, TD-TC-021578.step2.totals.json<br>TC-021580 → TD-TC-021580.json<br>TC-021581 → TD-TC-021581.step1.sv-deactivation.json, TD-TC-021581.step2.totals.json<br>TC-021583 → TD-TC-021583.json<br>TC-021584 → TD-TC-021584.step1.sv-deactivation.json, TD-TC-021584.step2.totals.json<br>TC-021586 → TD-TC-021586.json<br>TC-021587 → TD-TC-021587.step1.sv-deactivation.json, TD-TC-021587.step2.totals.json<br>TC-021589 → TD-TC-021589.json<br>TC-021590 → TD-TC-021590.step1.sv-balance-merge.json, TD-TC-021590.step2.totals.json<br>TC-021594 → TD-TC-021594.json<br>TC-021595 → TD-TC-021595.step1.sv-balance-merge.json, TD-TC-021595.step2.totals.json<br>TC-021597 → TD-TC-021597.json<br>TC-021598 → TD-TC-021598.step1.sv-balance-merge.json, TD-TC-021598.step2.totals.json<br>TC-021600 → TD-TC-021600.json<br>TC-021601 → TD-TC-021601.step1.sv-balance-merge.json, TD-TC-021601.step2.totals.json<br>TC-021603 → TD-TC-021603.json<br>TC-021604 → TD-TC-021604.step1.sv-balance-merge.json, TD-TC-021604.step2.totals.json<br>TC-021606 → TD-TC-021606.json<br>TC-021607 → TD-TC-021607.step1.sv-balance-merge.json, TD-TC-021607.step2.totals.json<br>TC-021609 → TD-TC-021609.json<br>TC-021610 → TD-TC-021610.step1.sv-replace-card.json, TD-TC-021610.step2.totals.json<br>TC-021614 → TD-TC-021614.json<br>TC-021615 → TD-TC-021615.step1.sv-replace-card.json, TD-TC-021615.step2.totals.json<br>TC-021617 → TD-TC-021617.json<br>TC-021618 → TD-TC-021618.step1.sv-replace-card.json, TD-TC-021618.step2.totals.json<br>TC-021620 → TD-TC-021620.json<br>TC-021621 → TD-TC-021621.step1.sv-replace-card.json, TD-TC-021621.step2.totals.json<br>TC-021623 → TD-TC-021623.json<br>TC-021624 → TD-TC-021624.step1.sv-replace-card.json, TD-TC-021624.step2.totals.json<br>TC-021626 → TD-TC-021626.json<br>TC-021627 → TD-TC-021627.step1.sv-replace-card.json, TD-TC-021627.step2.totals.json<br>TC-021629 → TD-TC-021629.json<br>TC-021630 → TD-TC-021630.step1.sv-recharge.json, TD-TC-021630.step2.totals.json<br>TC-021634 → TD-TC-021634.json<br>TC-021635 → TD-TC-021635.step1.sv-recharge.json, TD-TC-021635.step2.totals.json<br>TC-021637 → TD-TC-021637.json<br>TC-021638 → TD-TC-021638.step1.sv-recharge.json, TD-TC-021638.step2.totals.json<br>TC-021640 → TD-TC-021640.json<br>TC-021641 → TD-TC-021641.step1.sv-recharge.json, TD-TC-021641.step2.totals.json<br>TC-021643 → TD-TC-021643.json<br>TC-021644 → TD-TC-021644.step1.sv-recharge.json, TD-TC-021644.step2.totals.json<br>TC-021646 → TD-TC-021646.json<br>TC-021647 → TD-TC-021647.step1.sv-recharge.json, TD-TC-021647.step2.totals.json<br>TC-021649 → TD-TC-021649.json<br>TC-021650 → TD-TC-021650.json<br>TC-021651 → TD-TC-021651.json<br>TC-021652 → TD-TC-021652.json<br>TC-021653 → TD-TC-021653.json<br>TC-021654 → TD-TC-021654.json<br>TC-021655 → TD-TC-021655.json<br>TC-021656 → TD-TC-021656.json<br>TC-021657 → TD-TC-021657.json<br>TC-021658 → TD-TC-021658.json<br>TC-021659 → TD-TC-021659.json<br>TC-021660 → TD-TC-021660.json<br>TC-021661 → TD-TC-021661.json<br>TC-021662 → TD-TC-021662.json<br>TC-021663 → TD-TC-021663.json<br>TC-021665 → TD-TC-021665.json<br>TC-021667 → TD-TC-021667.json<br>TC-021669 → TD-TC-021669.json<br>TC-021671 → TD-TC-021671.json<br>TC-021673 → TD-TC-021673.json<br>TC-021675 → TD-TC-021675.json<br>TC-021677 → TD-TC-021677.json<br>TC-021678 → TD-TC-021678.json<br>TC-021680 → TD-TC-021680.json<br>TC-021681 → TD-TC-021681.json<br>TC-021683 → TD-TC-021683.json<br>TC-021685 → TD-TC-021685.json<br>TC-021687 → TD-TC-021687.json<br>TC-021689 → TD-TC-021689.json<br>TC-021691 → TD-TC-021691.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-021084.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021089** (BR23_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-021089.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5561249731599802`**<br>• **Card Discretionary Block Data** = **`27082018439883549210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`3819`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-021089.json line 10](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021089.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-021183 → TD-TC-021183.json<br>TC-021188 → TD-TC-021188.json<br>TC-021189 → TD-TC-021189.step1.purchase.json, TD-TC-021189.step2.reversal.json<br>TC-021190 → TD-TC-021190.step1.purchase.json, TD-TC-021190.step2.timeout-reversal.json<br>TC-021193 → TD-TC-021193.step1.purchase.json, TD-TC-021193.step2.timeout-reversal.json<br>TC-021194 → TD-TC-021194.step1.purchase.json, TD-TC-021194.step2.timeout-reversal.json<br>TC-021195 → TD-TC-021195.step1.purchase.json, TD-TC-021195.step2.timeout-reversal.json, TD-TC-021195.step3.timeout-reversal.json, TD-TC-021195.step4.timeout-reversal.json<br>TC-021196 → TD-TC-021196.step1.purchase.json, TD-TC-021196.step2.reversal.json, TD-TC-021196.step3.totals.json<br>TC-021197 → TD-TC-021197.step1.purchase.json, TD-TC-021197.step2.totals.json<br>TC-021431 → TD-TC-021431.json<br>TC-021433 → TD-TC-021433.json<br>TC-021434 → TD-TC-021434.json<br>TC-021435 → TD-TC-021435.json<br>TC-021436 → TD-TC-021436.json<br>TC-021438 → TD-TC-021438.json<br>TC-021439 → TD-TC-021439.json<br>TC-021440 → TD-TC-021440.json<br>TC-021441 → TD-TC-021441.json<br>TC-021446 → TD-TC-021446.json<br>TC-021447 → TD-TC-021447.step1.auth-only.json, TD-TC-021447.step2.cancellation.json<br>TC-021448 → TD-TC-021448.step1.auth-only.json, TD-TC-021448.step2.completion.json<br>TC-021449 → TD-TC-021449.step1.auth-only.json, TD-TC-021449.step2.completion.json, TD-TC-021449.step3.reversal.json<br>TC-021450 → TD-TC-021450.step1.auth-only.json, TD-TC-021450.step2.completion.json, TD-TC-021450.step3.timeout-reversal.json<br>TC-021451 → TD-TC-021451.step1.auth-only.json, TD-TC-021451.step2.completion.json<br>TC-021452 → TD-TC-021452.step1.auth-only.json, TD-TC-021452.step2.completion.json<br>TC-021454 → TD-TC-021454.step1.auth-only.json, TD-TC-021454.step2.cancellation.json, TD-TC-021454.step3.totals.json<br>TC-021455 → TD-TC-021455.step1.auth-only.json, TD-TC-021455.step2.completion.json, TD-TC-021455.step3.totals.json<br>TC-021456 → TD-TC-021456.step1.auth-only.json, TD-TC-021456.step2.totals.json<br>TC-021458 → TD-TC-021458.json<br>TC-021459 → TD-TC-021459.json<br>TC-021463 → TD-TC-021463.json<br>TC-021517 → TD-TC-021517.json<br>TC-021518 → TD-TC-021518.step1.return.json, TD-TC-021518.step2.totals.json<br>TC-021543 → TD-TC-021543.json<br>TC-021544 → TD-TC-021544.step1.balance-inquiry.json, TD-TC-021544.step2.totals.json<br>TC-021563 → TD-TC-021563.json<br>TC-021564 → TD-TC-021564.step1.sv-activation.json, TD-TC-021564.step2.totals.json<br>TC-021583 → TD-TC-021583.json<br>TC-021584 → TD-TC-021584.step1.sv-deactivation.json, TD-TC-021584.step2.totals.json<br>TC-021603 → TD-TC-021603.json<br>TC-021604 → TD-TC-021604.step1.sv-balance-merge.json, TD-TC-021604.step2.totals.json<br>TC-021623 → TD-TC-021623.json<br>TC-021624 → TD-TC-021624.step1.sv-replace-card.json, TD-TC-021624.step2.totals.json<br>TC-021643 → TD-TC-021643.json<br>TC-021644 → TD-TC-021644.step1.sv-recharge.json, TD-TC-021644.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569135823561259`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`211831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-021183.json line 27](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021183.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-021244 → TD-TC-021244.step1.auth-only.json, TD-TC-021244.step2.totals.json<br>TC-021284 → TD-TC-021284.step1.auth-only.json, TD-TC-021284.step2.totals.json<br>TC-021320 → TD-TC-021320.step1.auth-only.json, TD-TC-021320.step2.totals.json<br>TC-021358 → TD-TC-021358.step1.auth-only.json, TD-TC-021358.step2.totals.json<br>TC-021391 → TD-TC-021391.step1.auth-only.json, TD-TC-021391.step2.totals.json<br>TC-021424 → TD-TC-021424.step1.auth-only.json, TD-TC-021424.step2.totals.json<br>TC-021456 → TD-TC-021456.step1.auth-only.json, TD-TC-021456.step2.totals.json<br>TC-021490 → TD-TC-021490.step1.auth-only.json, TD-TC-021490.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021244** (BR23_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-021244.step1.auth-only.json`, `TD-TC-021244.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021244.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5569790354958751`**<br>• **Card Discretionary Block Data** = **`30072016443536263810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`212441`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021244.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`LN1277QD`**<br>• **Software Version** = **`5AXFIOJ2`**<br>• **Firmware Version** = **`C6QSADVU`**<br>• **Sequence Number** = **`212442`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-021244.step2.totals.json line 20](<../../../../30_11_11_full_run/netspend_stored_value/test_data/TD-TC-021244.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-021090 → TD-TC-021090.step1.purchase.json, TD-TC-021090.step2.reversal.json<br>TC-021091 → TD-TC-021091.step1.purchase.json, TD-TC-021091.step2.timeout-reversal.json<br>TC-021092 → TD-TC-021092.step1.purchase.json, TD-TC-021092.step2.timeout-reversal.json, TD-TC-021092.step3.timeout-reversal.json<br>TC-021094 → TD-TC-021094.step1.purchase.json, TD-TC-021094.step2.timeout-reversal.json<br>TC-021095 → TD-TC-021095.step1.purchase.json, TD-TC-021095.step2.timeout-reversal.json<br>TC-021096 → TD-TC-021096.step1.purchase.json, TD-TC-021096.step2.timeout-reversal.json, TD-TC-021096.step3.timeout-reversal.json, TD-TC-021096.step4.timeout-reversal.json<br>TC-021107 → TD-TC-021107.step1.purchase.json, TD-TC-021107.step2.reversal.json<br>TC-021108 → TD-TC-021108.step1.purchase.json, TD-TC-021108.step2.timeout-reversal.json<br>TC-021109 → TD-TC-021109.step1.purchase.json, TD-TC-021109.step2.timeout-reversal.json, TD-TC-021109.step3.timeout-reversal.json<br>TC-021111 → TD-TC-021111.step1.purchase.json, TD-TC-021111.step2.timeout-reversal.json<br>TC-021112 → TD-TC-021112.step1.purchase.json, TD-TC-021112.step2.timeout-reversal.json<br>TC-021113 → TD-TC-021113.step1.purchase.json, TD-TC-021113.step2.timeout-reversal.json, TD-TC-021113.step3.timeout-reversal.json, TD-TC-021113.step4.timeout-reversal.json<br>TC-021114 → TD-TC-021114.step1.purchase.json, TD-TC-021114.step2.reversal.json, TD-TC-021114.step3.totals.json<br>TC-021118 → TD-TC-021118.step1.purchase.json, TD-TC-021118.step2.reversal.json<br>TC-021125 → TD-TC-021125.step1.purchase.json, TD-TC-021125.step2.reversal.json<br>TC-021126 → TD-TC-021126.step1.purchase.json, TD-TC-021126.step2.timeout-reversal.json<br>TC-021127 → TD-TC-021127.step1.purchase.json, TD-TC-021127.step2.timeout-reversal.json, TD-TC-021127.step3.timeout-reversal.json<br>TC-021129 → TD-TC-021129.step1.purchase.json, TD-TC-021129.step2.timeout-reversal.json<br>TC-021130 → TD-TC-021130.step1.purchase.json, TD-TC-021130.step2.timeout-reversal.json<br>TC-021131 → TD-TC-021131.step1.purchase.json, TD-TC-021131.step2.timeout-reversal.json, TD-TC-021131.step3.timeout-reversal.json, TD-TC-021131.step4.timeout-reversal.json<br>TC-021132 → TD-TC-021132.step1.purchase.json, TD-TC-021132.step2.reversal.json, TD-TC-021132.step3.totals.json<br>TC-021141 → TD-TC-021141.step1.purchase.json, TD-TC-021141.step2.reversal.json<br>TC-021142 → TD-TC-021142.step1.purchase.json, TD-TC-021142.step2.timeout-reversal.json<br>TC-021143 → TD-TC-021143.step1.purchase.json, TD-TC-021143.step2.timeout-reversal.json, TD-TC-021143.step3.timeout-reversal.json<br>TC-021145 → TD-TC-021145.step1.purchase.json, TD-TC-021145.step2.timeout-reversal.json<br>TC-021146 → TD-TC-021146.step1.purchase.json, TD-TC-021146.step2.timeout-reversal.json<br>TC-021147 → TD-TC-021147.step1.purchase.json, TD-TC-021147.step2.timeout-reversal.json, TD-TC-021147.step3.timeout-reversal.json, TD-TC-021147.step4.timeout-reversal.json<br>TC-021148 → TD-TC-021148.step1.purchase.json, TD-TC-021148.step2.reversal.json, TD-TC-021148.step3.totals.json<br>TC-021157 → TD-TC-021157.step1.purchase.json, TD-TC-021157.step2.reversal.json<br>TC-021158 → TD-TC-021158.step1.purchase.json, TD-TC-021158.step2.timeout-reversal.json<br>TC-021159 → TD-TC-021159.step1.purchase.json, TD-TC-021159.step2.timeout-reversal.json, TD-TC-021159.step3.timeout-reversal.json<br>TC-021161 → TD-TC-021161.step1.purchase.json, TD-TC-021161.step2.timeout-reversal.json<br>TC-021162 → TD-TC-021162.step1.purchase.json, TD-TC-021162.step2.timeout-reversal.json<br>TC-021163 → TD-TC-021163.step1.purchase.json, TD-TC-021163.step2.timeout-reversal.json, TD-TC-021163.step3.timeout-reversal.json, TD-TC-021163.step4.timeout-reversal.json<br>TC-021164 → TD-TC-021164.step1.purchase.json, TD-TC-021164.step2.reversal.json, TD-TC-021164.step3.totals.json<br>TC-021173 → TD-TC-021173.step1.purchase.json, TD-TC-021173.step2.reversal.json<br>TC-021174 → TD-TC-021174.step1.purchase.json, TD-TC-021174.step2.timeout-reversal.json<br>TC-021175 → TD-TC-021175.step1.purchase.json, TD-TC-021175.step2.timeout-reversal.json, TD-TC-021175.step3.timeout-reversal.json<br>TC-021177 → TD-TC-021177.step1.purchase.json, TD-TC-021177.step2.timeout-reversal.json<br>TC-021178 → TD-TC-021178.step1.purchase.json, TD-TC-021178.step2.timeout-reversal.json<br>TC-021179 → TD-TC-021179.step1.purchase.json, TD-TC-021179.step2.timeout-reversal.json, TD-TC-021179.step3.timeout-reversal.json, TD-TC-021179.step4.timeout-reversal.json<br>TC-021180 → TD-TC-021180.step1.purchase.json, TD-TC-021180.step2.reversal.json, TD-TC-021180.step3.totals.json<br>TC-021189 → TD-TC-021189.step1.purchase.json, TD-TC-021189.step2.reversal.json<br>TC-021190 → TD-TC-021190.step1.purchase.json, TD-TC-021190.step2.timeout-reversal.json<br>TC-021191 → TD-TC-021191.step1.purchase.json, TD-TC-021191.step2.timeout-reversal.json, TD-TC-021191.step3.timeout-reversal.json<br>TC-021193 → TD-TC-021193.step1.purchase.json, TD-TC-021193.step2.timeout-reversal.json<br>TC-021194 → TD-TC-021194.step1.purchase.json, TD-TC-021194.step2.timeout-reversal.json<br>TC-021195 → TD-TC-021195.step1.purchase.json, TD-TC-021195.step2.timeout-reversal.json, TD-TC-021195.step3.timeout-reversal.json, TD-TC-021195.step4.timeout-reversal.json<br>TC-021196 → TD-TC-021196.step1.purchase.json, TD-TC-021196.step2.reversal.json, TD-TC-021196.step3.totals.json<br>TC-021205 → TD-TC-021205.step1.purchase.json, TD-TC-021205.step2.reversal.json<br>TC-021206 → TD-TC-021206.step1.purchase.json, TD-TC-021206.step2.timeout-reversal.json<br>TC-021207 → TD-TC-021207.step1.purchase.json, TD-TC-021207.step2.timeout-reversal.json, TD-TC-021207.step3.timeout-reversal.json<br>TC-021209 → TD-TC-021209.step1.purchase.json, TD-TC-021209.step2.timeout-reversal.json<br>TC-021210 → TD-TC-021210.step1.purchase.json, TD-TC-021210.step2.timeout-reversal.json<br>TC-021211 → TD-TC-021211.step1.purchase.json, TD-TC-021211.step2.timeout-reversal.json, TD-TC-021211.step3.timeout-reversal.json, TD-TC-021211.step4.timeout-reversal.json<br>TC-021212 → TD-TC-021212.step1.purchase.json, TD-TC-021212.step2.reversal.json, TD-TC-021212.step3.totals.json<br>TC-021233 → TD-TC-021233.step1.auth-only.json, TD-TC-021233.step2.cancellation.json<br>TC-021235 → TD-TC-021235.step1.auth-only.json, TD-TC-021235.step2.completion.json, TD-TC-021235.step3.reversal.json<br>TC-021236 → TD-TC-021236.step1.auth-only.json, TD-TC-021236.step2.completion.json, TD-TC-021236.step3.timeout-reversal.json<br>TC-021241 → TD-TC-021241.step1.auth-only.json, TD-TC-021241.step2.cancellation.json, TD-TC-021241.step3.cancellation.json<br>TC-021242 → TD-TC-021242.step1.auth-only.json, TD-TC-021242.step2.cancellation.json, TD-TC-021242.step3.totals.json<br>TC-021273 → TD-TC-021273.step1.auth-only.json, TD-TC-021273.step2.cancellation.json<br>TC-021275 → TD-TC-021275.step1.auth-only.json, TD-TC-021275.step2.completion.json, TD-TC-021275.step3.reversal.json<br>TC-021276 → TD-TC-021276.step1.auth-only.json, TD-TC-021276.step2.completion.json, TD-TC-021276.step3.timeout-reversal.json<br>TC-021281 → TD-TC-021281.step1.auth-only.json, TD-TC-021281.step2.cancellation.json, TD-TC-021281.step3.cancellation.json<br>TC-021282 → TD-TC-021282.step1.auth-only.json, TD-TC-021282.step2.cancellation.json, TD-TC-021282.step3.totals.json<br>TC-021292 → TD-TC-021292.step1.auth-only.json, TD-TC-021292.step2.cancellation.json<br>TC-021311 → TD-TC-021311.step1.auth-only.json, TD-TC-021311.step2.cancellation.json<br>TC-021313 → TD-TC-021313.step1.auth-only.json, TD-TC-021313.step2.completion.json, TD-TC-021313.step3.reversal.json<br>TC-021314 → TD-TC-021314.step1.auth-only.json, TD-TC-021314.step2.completion.json, TD-TC-021314.step3.timeout-reversal.json<br>TC-021317 → TD-TC-021317.step1.auth-only.json, TD-TC-021317.step2.cancellation.json, TD-TC-021317.step3.cancellation.json<br>TC-021318 → TD-TC-021318.step1.auth-only.json, TD-TC-021318.step2.cancellation.json, TD-TC-021318.step3.totals.json<br>TC-021331 → TD-TC-021331.json<br>TC-021349 → TD-TC-021349.step1.auth-only.json, TD-TC-021349.step2.cancellation.json<br>TC-021351 → TD-TC-021351.step1.auth-only.json, TD-TC-021351.step2.completion.json, TD-TC-021351.step3.reversal.json<br>TC-021352 → TD-TC-021352.step1.auth-only.json, TD-TC-021352.step2.completion.json, TD-TC-021352.step3.timeout-reversal.json<br>TC-021355 → TD-TC-021355.step1.auth-only.json, TD-TC-021355.step2.cancellation.json, TD-TC-021355.step3.cancellation.json<br>TC-021356 → TD-TC-021356.step1.auth-only.json, TD-TC-021356.step2.cancellation.json, TD-TC-021356.step3.totals.json<br>TC-021382 → TD-TC-021382.step1.auth-only.json, TD-TC-021382.step2.cancellation.json<br>TC-021384 → TD-TC-021384.step1.auth-only.json, TD-TC-021384.step2.completion.json, TD-TC-021384.step3.reversal.json<br>TC-021385 → TD-TC-021385.step1.auth-only.json, TD-TC-021385.step2.completion.json, TD-TC-021385.step3.timeout-reversal.json<br>TC-021388 → TD-TC-021388.step1.auth-only.json, TD-TC-021388.step2.cancellation.json, TD-TC-021388.step3.cancellation.json<br>TC-021389 → TD-TC-021389.step1.auth-only.json, TD-TC-021389.step2.cancellation.json, TD-TC-021389.step3.totals.json<br>TC-021415 → TD-TC-021415.step1.auth-only.json, TD-TC-021415.step2.cancellation.json<br>TC-021417 → TD-TC-021417.step1.auth-only.json, TD-TC-021417.step2.completion.json, TD-TC-021417.step3.reversal.json<br>TC-021418 → TD-TC-021418.step1.auth-only.json, TD-TC-021418.step2.completion.json, TD-TC-021418.step3.timeout-reversal.json<br>TC-021421 → TD-TC-021421.step1.auth-only.json, TD-TC-021421.step2.cancellation.json, TD-TC-021421.step3.cancellation.json<br>TC-021422 → TD-TC-021422.step1.auth-only.json, TD-TC-021422.step2.cancellation.json, TD-TC-021422.step3.totals.json<br>TC-021447 → TD-TC-021447.step1.auth-only.json, TD-TC-021447.step2.cancellation.json<br>TC-021449 → TD-TC-021449.step1.auth-only.json, TD-TC-021449.step2.completion.json, TD-TC-021449.step3.reversal.json<br>TC-021450 → TD-TC-021450.step1.auth-only.json, TD-TC-021450.step2.completion.json, TD-TC-021450.step3.timeout-reversal.json<br>TC-021453 → TD-TC-021453.step1.auth-only.json, TD-TC-021453.step2.cancellation.json, TD-TC-021453.step3.cancellation.json<br>TC-021454 → TD-TC-021454.step1.auth-only.json, TD-TC-021454.step2.cancellation.json, TD-TC-021454.step3.totals.json<br>TC-021481 → TD-TC-021481.step1.auth-only.json, TD-TC-021481.step2.cancellation.json<br>TC-021483 → TD-TC-021483.step1.auth-only.json, TD-TC-021483.step2.completion.json, TD-TC-021483.step3.reversal.json<br>TC-021484 → TD-TC-021484.step1.auth-only.json, TD-TC-021484.step2.completion.json, TD-TC-021484.step3.timeout-reversal.json<br>TC-021487 → TD-TC-021487.step1.auth-only.json, TD-TC-021487.step2.cancellation.json, TD-TC-021487.step3.cancellation.json<br>TC-021488 → TD-TC-021488.step1.auth-only.json, TD-TC-021488.step2.cancellation.json, TD-TC-021488.step3.totals.json<br>TC-021497 → TD-TC-021497.json<br>TC-021498 → TD-TC-021498.step1.return.json, TD-TC-021498.step2.totals.json<br>TC-021499 → TD-TC-021499.json<br>TC-021501 → TD-TC-021501.json<br>TC-021502 → TD-TC-021502.step1.return.json, TD-TC-021502.step2.totals.json<br>TC-021503 → TD-TC-021503.json<br>TC-021505 → TD-TC-021505.json<br>TC-021506 → TD-TC-021506.step1.return.json, TD-TC-021506.step2.totals.json<br>TC-021508 → TD-TC-021508.json<br>TC-021509 → TD-TC-021509.step1.return.json, TD-TC-021509.step2.totals.json<br>TC-021511 → TD-TC-021511.json<br>TC-021512 → TD-TC-021512.step1.return.json, TD-TC-021512.step2.totals.json<br>TC-021514 → TD-TC-021514.json<br>TC-021515 → TD-TC-021515.step1.return.json, TD-TC-021515.step2.totals.json<br>TC-021517 → TD-TC-021517.json<br>TC-021518 → TD-TC-021518.step1.return.json, TD-TC-021518.step2.totals.json<br>TC-021520 → TD-TC-021520.json<br>TC-021521 → TD-TC-021521.step1.return.json, TD-TC-021521.step2.totals.json<br>TC-021523 → TD-TC-021523.json<br>TC-021524 → TD-TC-021524.step1.balance-inquiry.json, TD-TC-021524.step2.totals.json<br>TC-021525 → TD-TC-021525.json<br>TC-021527 → TD-TC-021527.json<br>TC-021528 → TD-TC-021528.step1.balance-inquiry.json, TD-TC-021528.step2.totals.json<br>TC-021529 → TD-TC-021529.json<br>TC-021531 → TD-TC-021531.json<br>TC-021532 → TD-TC-021532.step1.balance-inquiry.json, TD-TC-021532.step2.totals.json<br>TC-021534 → TD-TC-021534.json<br>TC-021535 → TD-TC-021535.step1.balance-inquiry.json, TD-TC-021535.step2.totals.json<br>TC-021537 → TD-TC-021537.json<br>TC-021538 → TD-TC-021538.step1.balance-inquiry.json, TD-TC-021538.step2.totals.json<br>TC-021540 → TD-TC-021540.json<br>TC-021541 → TD-TC-021541.step1.balance-inquiry.json, TD-TC-021541.step2.totals.json<br>TC-021543 → TD-TC-021543.json<br>TC-021544 → TD-TC-021544.step1.balance-inquiry.json, TD-TC-021544.step2.totals.json<br>TC-021546 → TD-TC-021546.json<br>TC-021547 → TD-TC-021547.step1.balance-inquiry.json, TD-TC-021547.step2.totals.json<br>TC-021549 → TD-TC-021549.json<br>TC-021550 → TD-TC-021550.step1.sv-activation.json, TD-TC-021550.step2.totals.json<br>TC-021554 → TD-TC-021554.json<br>TC-021555 → TD-TC-021555.step1.sv-activation.json, TD-TC-021555.step2.totals.json<br>TC-021557 → TD-TC-021557.json<br>TC-021558 → TD-TC-021558.step1.sv-activation.json, TD-TC-021558.step2.totals.json<br>TC-021560 → TD-TC-021560.json<br>TC-021561 → TD-TC-021561.step1.sv-activation.json, TD-TC-021561.step2.totals.json<br>TC-021563 → TD-TC-021563.json<br>TC-021564 → TD-TC-021564.step1.sv-activation.json, TD-TC-021564.step2.totals.json<br>TC-021566 → TD-TC-021566.json<br>TC-021567 → TD-TC-021567.step1.sv-activation.json, TD-TC-021567.step2.totals.json<br>TC-021569 → TD-TC-021569.json<br>TC-021570 → TD-TC-021570.step1.sv-deactivation.json, TD-TC-021570.step2.totals.json<br>TC-021574 → TD-TC-021574.json<br>TC-021575 → TD-TC-021575.step1.sv-deactivation.json, TD-TC-021575.step2.totals.json<br>TC-021577 → TD-TC-021577.json<br>TC-021578 → TD-TC-021578.step1.sv-deactivation.json, TD-TC-021578.step2.totals.json<br>TC-021580 → TD-TC-021580.json<br>TC-021581 → TD-TC-021581.step1.sv-deactivation.json, TD-TC-021581.step2.totals.json<br>TC-021583 → TD-TC-021583.json<br>TC-021584 → TD-TC-021584.step1.sv-deactivation.json, TD-TC-021584.step2.totals.json<br>TC-021586 → TD-TC-021586.json<br>TC-021587 → TD-TC-021587.step1.sv-deactivation.json, TD-TC-021587.step2.totals.json<br>TC-021589 → TD-TC-021589.json<br>TC-021590 → TD-TC-021590.step1.sv-balance-merge.json, TD-TC-021590.step2.totals.json<br>TC-021594 → TD-TC-021594.json<br>TC-021595 → TD-TC-021595.step1.sv-balance-merge.json, TD-TC-021595.step2.totals.json<br>TC-021597 → TD-TC-021597.json<br>TC-021598 → TD-TC-021598.step1.sv-balance-merge.json, TD-TC-021598.step2.totals.json<br>TC-021600 → TD-TC-021600.json<br>TC-021601 → TD-TC-021601.step1.sv-balance-merge.json, TD-TC-021601.step2.totals.json<br>TC-021603 → TD-TC-021603.json<br>TC-021604 → TD-TC-021604.step1.sv-balance-merge.json, TD-TC-021604.step2.totals.json<br>TC-021606 → TD-TC-021606.json<br>TC-021607 → TD-TC-021607.step1.sv-balance-merge.json, TD-TC-021607.step2.totals.json<br>TC-021609 → TD-TC-021609.json<br>TC-021610 → TD-TC-021610.step1.sv-replace-card.json, TD-TC-021610.step2.totals.json<br>TC-021614 → TD-TC-021614.json<br>TC-021615 → TD-TC-021615.step1.sv-replace-card.json, TD-TC-021615.step2.totals.json<br>TC-021617 → TD-TC-021617.json<br>TC-021618 → TD-TC-021618.step1.sv-replace-card.json, TD-TC-021618.step2.totals.json<br>TC-021620 → TD-TC-021620.json<br>TC-021621 → TD-TC-021621.step1.sv-replace-card.json, TD-TC-021621.step2.totals.json<br>TC-021623 → TD-TC-021623.json<br>TC-021624 → TD-TC-021624.step1.sv-replace-card.json, TD-TC-021624.step2.totals.json<br>TC-021626 → TD-TC-021626.json<br>TC-021627 → TD-TC-021627.step1.sv-replace-card.json, TD-TC-021627.step2.totals.json<br>TC-021629 → TD-TC-021629.json<br>TC-021630 → TD-TC-021630.step1.sv-recharge.json, TD-TC-021630.step2.totals.json<br>TC-021634 → TD-TC-021634.json<br>TC-021635 → TD-TC-021635.step1.sv-recharge.json, TD-TC-021635.step2.totals.json<br>TC-021637 → TD-TC-021637.json<br>TC-021638 → TD-TC-021638.step1.sv-recharge.json, TD-TC-021638.step2.totals.json<br>TC-021640 → TD-TC-021640.json<br>TC-021641 → TD-TC-021641.step1.sv-recharge.json, TD-TC-021641.step2.totals.json<br>TC-021643 → TD-TC-021643.json<br>TC-021644 → TD-TC-021644.step1.sv-recharge.json, TD-TC-021644.step2.totals.json<br>TC-021646 → TD-TC-021646.json<br>TC-021647 → TD-TC-021647.step1.sv-recharge.json, TD-TC-021647.step2.totals.json<br>TC-021664 → TD-TC-021664.step1.purchase.json, TD-TC-021664.step2.reversal.json, TD-TC-021664.step3.reversal.json<br>TC-021666 → TD-TC-021666.step1.purchase.json, TD-TC-021666.step2.reversal.json, TD-TC-021666.step3.reversal.json<br>TC-021668 → TD-TC-021668.step1.purchase.json, TD-TC-021668.step2.reversal.json, TD-TC-021668.step3.reversal.json<br>TC-021670 → TD-TC-021670.step1.purchase.json, TD-TC-021670.step2.reversal.json, TD-TC-021670.step3.reversal.json<br>TC-021672 → TD-TC-021672.step1.purchase.json, TD-TC-021672.step2.reversal.json, TD-TC-021672.step3.reversal.json<br>TC-021674 → TD-TC-021674.step1.purchase.json, TD-TC-021674.step2.reversal.json, TD-TC-021674.step3.reversal.json<br>TC-021676 → TD-TC-021676.step1.purchase.json, TD-TC-021676.step2.reversal.json, TD-TC-021676.step3.reversal.json<br>TC-021693 → TD-TC-021693.json<br>TC-021694 → TD-TC-021694.json<br>TC-021695 → TD-TC-021695.json<br>TC-021696 → TD-TC-021696.json<br>TC-021697 → TD-TC-021697.json<br>TC-021698 → TD-TC-021698.json<br>TC-021699 → TD-TC-021699.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-021097.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021090** (BR23_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-021090.step1.purchase.json`, `TD-TC-021090.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021090.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561281295254961`**<br>• **Card Discretionary Block Data** = **`30072018171041755110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021090.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5561281295254961`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210901`**<br>• **Approval Number** = **`31BSGP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/netspend_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-021216 → TD-TC-021216.json<br>TC-021222 → TD-TC-021222.json<br>TC-021223 → TD-TC-021223.json<br>TC-021231 → TD-TC-021231.json<br>TC-021255 → TD-TC-021255.json<br>TC-021261 → TD-TC-021261.json<br>TC-021262 → TD-TC-021262.json<br>TC-021270 → TD-TC-021270.json<br>TC-021294 → TD-TC-021294.json<br>TC-021301 → TD-TC-021301.json<br>TC-021309 → TD-TC-021309.json<br>TC-021332 → TD-TC-021332.json<br>TC-021339 → TD-TC-021339.json<br>TC-021347 → TD-TC-021347.json<br>TC-021365 → TD-TC-021365.json<br>TC-021372 → TD-TC-021372.json<br>TC-021380 → TD-TC-021380.json<br>TC-021398 → TD-TC-021398.json<br>TC-021405 → TD-TC-021405.json<br>TC-021413 → TD-TC-021413.json<br>TC-021431 → TD-TC-021431.json<br>TC-021438 → TD-TC-021438.json<br>TC-021446 → TD-TC-021446.json<br>TC-021464 → TD-TC-021464.json<br>TC-021471 → TD-TC-021471.json<br>TC-021479 → TD-TC-021479.json<br>TC-021707 → TD-TC-021707.json<br>TC-021708 → TD-TC-021708.json<br>TC-021709 → TD-TC-021709.json<br>TC-021710 → TD-TC-021710.json<br>TC-021711 → TD-TC-021711.json<br>TC-021712 → TD-TC-021712.json<br>TC-021714 → TD-TC-021714.json<br>TC-021715 → TD-TC-021715.json<br>TC-021718 → TD-TC-021718.json<br>TC-021719 → TD-TC-021719.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021216** (BR23_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-021216.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5567156042397004`**<br>• **Card Discretionary Block Data** = **`31042016370031879910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`212161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/netspend_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-021717 → TD-TC-021717.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021717** (BR23_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-021717.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533433130442914`**<br>• **Card Discretionary Block Data** = **`32092014738601751510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217171`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/netspend_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d7f0baad`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `24b489ec`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `ba2bebde`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `268d1209`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `5a04792e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `0808e2d3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `4d4c0201`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-021183/184/185 send T049 '021C' (sub-table 02 = C) only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-021183, TD-TC-021184, TD-TC-021185; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-021085`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-021085 steps 1-2 and Appendix E-2b: NetSpend is a Stored Value authorizer (Appendix C 22); ATL105 does not state whether NetSpend uses 078, 079 or 020<br><br>**Action:** validator expects card type 020<br><br>**Recorded review:** `aa349db8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021085** (BR23_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021085.step1.purchase.json`, `TD-TC-021085.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (card type 078 = Phone stored value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-021085 steps 1-2 and Appendix E-2b: NetSpend is a Stored Value authorizer (Appendix C 22); ATL105 does not state whether NetSpend uses 078, 079 or 020 ⚠️<br><br>**Step 4: Action.** validator expects card type 020

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-021084`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-021084.json and Appendix E-2b: ATL105 does not state which card type a NetSpend stored value card uses (078, 079 or 020)<br><br>**Action:** validator expects card type 020<br><br>**Recorded review:** `5f96c3f0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021084** (BR23_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021084.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078 = Phone stored value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-021084.json and Appendix E-2b: ATL105 does not state which card type a NetSpend stored value card uses (078, 079 or 020) ⚠️<br><br>**Step 4: Action.** validator expects card type 020

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-021097`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-021097 (expected_response INFER, value null) and its test data; the expected code depends on the BUYPASS host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** the expected Response Code<br><br>**Recorded review:** `61f84c91`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021097** (BR23_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-021097.step1.purchase.json`, `TD-TC-021097.step2.reversal.json`, `TD-TC-021097.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response step 2`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG) - no Response Code stated` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-021097 (expected_response INFER, value null) and its test data; the expected code depends on the BUYPASS host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** the expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-021183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-021183.json (Table 005 = 101); no rule found for the entry-mode-10 expiry format (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `c5b4ce49`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021183** (BR23_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0527` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-021183.json (Table 005 = 101); no rule found for the entry-mode-10 expiry format (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-021229`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TD-TC-021229.step2.completion.json: no Segment 130; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `db08b847`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021229** (BR23_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021229.step1.auth-only.json`, `TD-TC-021229.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-021229.step2.completion.json: no Segment 130; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-021243`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-021243.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `776ac3b5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021243** (BR23_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-021243.step1.auth-only.json`, `TD-TC-021243.step2.completion.json`, `TD-TC-021243.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only CC bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-021243.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-021498`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-021498 steps 1-2; ATL105 defines no sign for a negative totals amount (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `b73dd5f9`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021498** (BR23_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-021498.step1.return.json`, `TD-TC-021498.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-021498 steps 1-2; ATL105 defines no sign for a negative totals amount (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-021086 → TD-TC-021086.step1.purchase.json, TD-TC-021086.step2.reversal.json<br>TC-021088 → TD-TC-021088.step1.purchase.json, TD-TC-021088.step2.timeout-reversal.json<br>TC-021103 → TD-TC-021103.step1.purchase.json, TD-TC-021103.step2.reversal.json<br>TC-021105 → TD-TC-021105.step1.purchase.json, TD-TC-021105.step2.timeout-reversal.json<br>TC-021121 → TD-TC-021121.step1.purchase.json, TD-TC-021121.step2.reversal.json<br>TC-021123 → TD-TC-021123.step1.purchase.json, TD-TC-021123.step2.timeout-reversal.json<br>TC-021137 → TD-TC-021137.step1.purchase.json, TD-TC-021137.step2.reversal.json<br>TC-021139 → TD-TC-021139.step1.purchase.json, TD-TC-021139.step2.timeout-reversal.json<br>TC-021153 → TD-TC-021153.step1.purchase.json, TD-TC-021153.step2.reversal.json<br>TC-021155 → TD-TC-021155.step1.purchase.json, TD-TC-021155.step2.timeout-reversal.json<br>TC-021169 → TD-TC-021169.step1.purchase.json, TD-TC-021169.step2.reversal.json<br>TC-021171 → TD-TC-021171.step1.purchase.json, TD-TC-021171.step2.timeout-reversal.json<br>TC-021185 → TD-TC-021185.step1.purchase.json, TD-TC-021185.step2.reversal.json<br>TC-021187 → TD-TC-021187.step1.purchase.json, TD-TC-021187.step2.timeout-reversal.json<br>TC-021201 → TD-TC-021201.step1.purchase.json, TD-TC-021201.step2.reversal.json<br>TC-021203 → TD-TC-021203.step1.purchase.json, TD-TC-021203.step2.timeout-reversal.json<br>TC-021228 → TD-TC-021228.step1.auth-only.json, TD-TC-021228.step2.cancellation.json<br>TC-021230 → TD-TC-021230.step1.auth-only.json, TD-TC-021230.step2.completion.json<br>TC-021267 → TD-TC-021267.step1.auth-only.json, TD-TC-021267.step2.cancellation.json<br>TC-021269 → TD-TC-021269.step1.auth-only.json, TD-TC-021269.step2.completion.json<br>TC-021306 → TD-TC-021306.step1.auth-only.json, TD-TC-021306.step2.cancellation.json<br>TC-021308 → TD-TC-021308.step1.auth-only.json, TD-TC-021308.step2.completion.json<br>TC-021344 → TD-TC-021344.step1.auth-only.json, TD-TC-021344.step2.cancellation.json<br>TC-021346 → TD-TC-021346.step1.auth-only.json, TD-TC-021346.step2.completion.json<br>TC-021377 → TD-TC-021377.step1.auth-only.json, TD-TC-021377.step2.cancellation.json<br>TC-021379 → TD-TC-021379.step1.auth-only.json, TD-TC-021379.step2.completion.json<br>TC-021410 → TD-TC-021410.step1.auth-only.json, TD-TC-021410.step2.cancellation.json<br>TC-021412 → TD-TC-021412.step1.auth-only.json, TD-TC-021412.step2.completion.json<br>TC-021443 → TD-TC-021443.step1.auth-only.json, TD-TC-021443.step2.cancellation.json<br>TC-021445 → TD-TC-021445.step1.auth-only.json, TD-TC-021445.step2.completion.json<br>TC-021476 → TD-TC-021476.step1.auth-only.json, TD-TC-021476.step2.cancellation.json<br>TC-021478 → TD-TC-021478.step1.auth-only.json, TD-TC-021478.step2.completion.json<br>TC-021710 → TD-TC-021710.json<br>TC-021716 → TD-TC-021716.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021086** (BR23_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-021086.step1.purchase.json`, `TD-TC-021086.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-021086.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-021330`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-021330.json and spec p.126: Section 10.7.3 SVC list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `3532c976`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021330** (BR23_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NetSpend Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-021330.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on NetSpend Stored Value card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-021330.json and spec p.126: Section 10.7.3 SVC list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-021709`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-021709.json: the negative test omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is TID omission<br><br>**Recorded review:** `9fdb9672`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/netspend_stored_value/NetSpend_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021709** (BR23_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-021709.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-021709.json: the negative test omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is TID omission

</td>
</tr>
</tbody>
</table>
