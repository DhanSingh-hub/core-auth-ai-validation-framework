# Run Set 30-11-2026: Defect Sheet (Safeway Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/safeway_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/safeway_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-51fcacc8c8`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `safeway_stored_value:main:20261201-155131-3e9e09` (status `finalized`)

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

**Main:** [Safeway_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [Safeway_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

14-23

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

24-25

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

24-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

2 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `safeway_stored_value@20261201-155131-3e9e09`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-018900 → TD-TC-018900.step1.purchase.json, TD-TC-018900.step2.reversal.json<br>TC-018901 → TD-TC-018901.step1.purchase.json, TD-TC-018901.step2.reversal.json<br>TC-018902 → TD-TC-018902.step1.purchase.json, TD-TC-018902.step2.timeout-reversal.json<br>TC-018903 → TD-TC-018903.step1.purchase.json, TD-TC-018903.step2.timeout-reversal.json<br>TC-018905 → TD-TC-018905.step1.purchase.json, TD-TC-018905.step2.reversal.json<br>TC-018906 → TD-TC-018906.step1.purchase.json, TD-TC-018906.step2.timeout-reversal.json<br>TC-018907 → TD-TC-018907.step1.purchase.json, TD-TC-018907.step2.timeout-reversal.json, TD-TC-018907.step3.timeout-reversal.json<br>TC-018908 → TD-TC-018908.step1.purchase.json, TD-TC-018908.step2.timeout-reversal.json<br>TC-018909 → TD-TC-018909.step1.purchase.json, TD-TC-018909.step2.timeout-reversal.json<br>TC-018910 → TD-TC-018910.step1.purchase.json, TD-TC-018910.step2.timeout-reversal.json<br>TC-018911 → TD-TC-018911.step1.purchase.json, TD-TC-018911.step2.timeout-reversal.json, TD-TC-018911.step3.timeout-reversal.json, TD-TC-018911.step4.timeout-reversal.json<br>TC-018912 → TD-TC-018912.step1.purchase.json, TD-TC-018912.step2.reversal.json, TD-TC-018912.step3.totals.json<br>TC-018916 → TD-TC-018916.step1.purchase.json, TD-TC-018916.step2.reversal.json<br>TC-018917 → TD-TC-018917.step1.purchase.json, TD-TC-018917.step2.reversal.json<br>TC-018918 → TD-TC-018918.step1.purchase.json, TD-TC-018918.step2.timeout-reversal.json<br>TC-018919 → TD-TC-018919.step1.purchase.json, TD-TC-018919.step2.timeout-reversal.json<br>TC-018921 → TD-TC-018921.step1.purchase.json, TD-TC-018921.step2.reversal.json<br>TC-018922 → TD-TC-018922.step1.purchase.json, TD-TC-018922.step2.timeout-reversal.json<br>TC-018923 → TD-TC-018923.step1.purchase.json, TD-TC-018923.step2.timeout-reversal.json, TD-TC-018923.step3.timeout-reversal.json<br>TC-018924 → TD-TC-018924.step1.purchase.json, TD-TC-018924.step2.timeout-reversal.json<br>TC-018925 → TD-TC-018925.step1.purchase.json, TD-TC-018925.step2.timeout-reversal.json<br>TC-018926 → TD-TC-018926.step1.purchase.json, TD-TC-018926.step2.timeout-reversal.json<br>TC-018927 → TD-TC-018927.step1.purchase.json, TD-TC-018927.step2.timeout-reversal.json, TD-TC-018927.step3.timeout-reversal.json, TD-TC-018927.step4.timeout-reversal.json<br>TC-018928 → TD-TC-018928.step1.purchase.json, TD-TC-018928.step2.reversal.json, TD-TC-018928.step3.totals.json<br>TC-018932 → TD-TC-018932.step1.purchase.json, TD-TC-018932.step2.reversal.json<br>TC-018933 → TD-TC-018933.step1.purchase.json, TD-TC-018933.step2.reversal.json<br>TC-018934 → TD-TC-018934.step1.purchase.json, TD-TC-018934.step2.timeout-reversal.json<br>TC-018935 → TD-TC-018935.step1.purchase.json, TD-TC-018935.step2.timeout-reversal.json<br>TC-018937 → TD-TC-018937.step1.purchase.json, TD-TC-018937.step2.reversal.json<br>TC-018938 → TD-TC-018938.step1.purchase.json, TD-TC-018938.step2.timeout-reversal.json<br>TC-018939 → TD-TC-018939.step1.purchase.json, TD-TC-018939.step2.timeout-reversal.json, TD-TC-018939.step3.timeout-reversal.json<br>TC-018940 → TD-TC-018940.step1.purchase.json, TD-TC-018940.step2.timeout-reversal.json<br>TC-018941 → TD-TC-018941.step1.purchase.json, TD-TC-018941.step2.timeout-reversal.json<br>TC-018942 → TD-TC-018942.step1.purchase.json, TD-TC-018942.step2.timeout-reversal.json<br>TC-018943 → TD-TC-018943.step1.purchase.json, TD-TC-018943.step2.timeout-reversal.json, TD-TC-018943.step3.timeout-reversal.json, TD-TC-018943.step4.timeout-reversal.json<br>TC-018944 → TD-TC-018944.step1.purchase.json, TD-TC-018944.step2.reversal.json, TD-TC-018944.step3.totals.json<br>TC-019124 → TD-TC-019124.step1.auth-only.json, TD-TC-019124.step2.cancellation.json<br>TC-019125 → TD-TC-019125.step1.auth-only.json, TD-TC-019125.step2.cancellation.json<br>TC-019130 → TD-TC-019130.step1.auth-only.json, TD-TC-019130.step2.cancellation.json<br>TC-019132 → TD-TC-019132.step1.auth-only.json, TD-TC-019132.step2.completion.json, TD-TC-019132.step3.reversal.json<br>TC-019133 → TD-TC-019133.step1.auth-only.json, TD-TC-019133.step2.completion.json, TD-TC-019133.step3.timeout-reversal.json<br>TC-019136 → TD-TC-019136.step1.auth-only.json, TD-TC-019136.step2.cancellation.json, TD-TC-019136.step3.cancellation.json<br>TC-019137 → TD-TC-019137.step1.auth-only.json, TD-TC-019137.step2.cancellation.json, TD-TC-019137.step3.totals.json<br>TC-019157 → TD-TC-019157.step1.auth-only.json, TD-TC-019157.step2.cancellation.json<br>TC-019158 → TD-TC-019158.step1.auth-only.json, TD-TC-019158.step2.cancellation.json<br>TC-019163 → TD-TC-019163.step1.auth-only.json, TD-TC-019163.step2.cancellation.json<br>TC-019165 → TD-TC-019165.step1.auth-only.json, TD-TC-019165.step2.completion.json, TD-TC-019165.step3.reversal.json<br>TC-019166 → TD-TC-019166.step1.auth-only.json, TD-TC-019166.step2.completion.json, TD-TC-019166.step3.timeout-reversal.json<br>TC-019169 → TD-TC-019169.step1.auth-only.json, TD-TC-019169.step2.cancellation.json, TD-TC-019169.step3.cancellation.json<br>TC-019170 → TD-TC-019170.step1.auth-only.json, TD-TC-019170.step2.cancellation.json, TD-TC-019170.step3.totals.json<br>TC-019190 → TD-TC-019190.step1.auth-only.json, TD-TC-019190.step2.cancellation.json<br>TC-019191 → TD-TC-019191.step1.auth-only.json, TD-TC-019191.step2.cancellation.json<br>TC-019195 → TD-TC-019195.step1.auth-only.json, TD-TC-019195.step2.cancellation.json<br>TC-019197 → TD-TC-019197.step1.auth-only.json, TD-TC-019197.step2.completion.json, TD-TC-019197.step3.reversal.json<br>TC-019198 → TD-TC-019198.step1.auth-only.json, TD-TC-019198.step2.completion.json, TD-TC-019198.step3.timeout-reversal.json<br>TC-019201 → TD-TC-019201.step1.auth-only.json, TD-TC-019201.step2.cancellation.json, TD-TC-019201.step3.cancellation.json<br>TC-019202 → TD-TC-019202.step1.auth-only.json, TD-TC-019202.step2.cancellation.json, TD-TC-019202.step3.totals.json<br>TC-019420 → TD-TC-019420.step1.purchase.json, TD-TC-019420.step2.reversal.json, TD-TC-019420.step3.reversal.json<br>TC-019422 → TD-TC-019422.step1.purchase.json, TD-TC-019422.step2.reversal.json, TD-TC-019422.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-018900.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (3110)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018900** (BR18_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018900.step1.purchase.json`, `TD-TC-018900.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018900.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560917117356465`**<br>• **Card Discretionary Block Data** = **`1031`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`189001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-018900.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560917117356465`**<br>• **Card Discretionary Block Data** = **`1031`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LMHK8R`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-018900.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `1031` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (3110)<br><br>**Check by hand:** step 2, [TD-TC-018900.step2.reversal.json line 15](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-018845 → TD-TC-018845.step1.purchase.json, TD-TC-018845.step2.reversal.json, TD-TC-018845.step3.totals.json<br>TC-018846 → TD-TC-018846.step1.purchase.json, TD-TC-018846.step2.totals.json<br>TC-018862 → TD-TC-018862.step1.purchase.json, TD-TC-018862.step2.reversal.json, TD-TC-018862.step3.totals.json<br>TC-018863 → TD-TC-018863.step1.purchase.json, TD-TC-018863.step2.totals.json<br>TC-018880 → TD-TC-018880.step1.purchase.json, TD-TC-018880.step2.reversal.json, TD-TC-018880.step3.totals.json<br>TC-018881 → TD-TC-018881.step1.purchase.json, TD-TC-018881.step2.totals.json<br>TC-018896 → TD-TC-018896.step1.purchase.json, TD-TC-018896.step2.reversal.json, TD-TC-018896.step3.totals.json<br>TC-018897 → TD-TC-018897.step1.purchase.json, TD-TC-018897.step2.totals.json<br>TC-018912 → TD-TC-018912.step1.purchase.json, TD-TC-018912.step2.reversal.json, TD-TC-018912.step3.totals.json<br>TC-018913 → TD-TC-018913.step1.purchase.json, TD-TC-018913.step2.totals.json<br>TC-018928 → TD-TC-018928.step1.purchase.json, TD-TC-018928.step2.reversal.json, TD-TC-018928.step3.totals.json<br>TC-018929 → TD-TC-018929.step1.purchase.json, TD-TC-018929.step2.totals.json<br>TC-018944 → TD-TC-018944.step1.purchase.json, TD-TC-018944.step2.reversal.json, TD-TC-018944.step3.totals.json<br>TC-018945 → TD-TC-018945.step1.purchase.json, TD-TC-018945.step2.totals.json<br>TC-018960 → TD-TC-018960.step1.purchase.json, TD-TC-018960.step2.reversal.json, TD-TC-018960.step3.totals.json<br>TC-018961 → TD-TC-018961.step1.purchase.json, TD-TC-018961.step2.totals.json<br>TC-018991 → TD-TC-018991.step1.auth-only.json, TD-TC-018991.step2.completion.json, TD-TC-018991.step3.totals.json<br>TC-018992 → TD-TC-018992.step1.auth-only.json, TD-TC-018992.step2.totals.json<br>TC-019031 → TD-TC-019031.step1.auth-only.json, TD-TC-019031.step2.completion.json, TD-TC-019031.step3.totals.json<br>TC-019032 → TD-TC-019032.step1.auth-only.json, TD-TC-019032.step2.totals.json<br>TC-019067 → TD-TC-019067.step1.auth-only.json, TD-TC-019067.step2.completion.json, TD-TC-019067.step3.totals.json<br>TC-019068 → TD-TC-019068.step1.auth-only.json, TD-TC-019068.step2.totals.json<br>TC-019105 → TD-TC-019105.step1.auth-only.json, TD-TC-019105.step2.completion.json, TD-TC-019105.step3.totals.json<br>TC-019106 → TD-TC-019106.step1.auth-only.json, TD-TC-019106.step2.totals.json<br>TC-019138 → TD-TC-019138.step1.auth-only.json, TD-TC-019138.step2.completion.json, TD-TC-019138.step3.totals.json<br>TC-019139 → TD-TC-019139.step1.auth-only.json, TD-TC-019139.step2.totals.json<br>TC-019171 → TD-TC-019171.step1.auth-only.json, TD-TC-019171.step2.completion.json, TD-TC-019171.step3.totals.json<br>TC-019172 → TD-TC-019172.step1.auth-only.json, TD-TC-019172.step2.totals.json<br>TC-019203 → TD-TC-019203.step1.auth-only.json, TD-TC-019203.step2.completion.json, TD-TC-019203.step3.totals.json<br>TC-019204 → TD-TC-019204.step1.auth-only.json, TD-TC-019204.step2.totals.json<br>TC-019237 → TD-TC-019237.step1.auth-only.json, TD-TC-019237.step2.completion.json, TD-TC-019237.step3.totals.json<br>TC-019238 → TD-TC-019238.step1.auth-only.json, TD-TC-019238.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no CC bucket (purchase reversed: net count 0, amount 0), grand total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018845** (BR18_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018845.step1.purchase.json`, `TD-TC-018845.step2.reversal.json`, `TD-TC-018845.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018845.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567103438558625`**<br>• **Card Discretionary Block Data** = **`31102013282280366110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188451`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018845.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5567103438558625`**<br>• **Card Discretionary Block Data** = **`3110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188451`**<br>• **Approval Number** = **`Y5MH0A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018845.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`TUU38T2M`**<br>• **Software Version** = **`IPALWIPW`**<br>• **Firmware Version** = **`N3069P5Y`**<br>• **Sequence Number** = **`188452`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** no CC bucket (purchase reversed: net count 0, amount 0), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-018845.step3.totals.json line 5](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-019467 → TD-TC-019467.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-019467.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562784312368143' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Account Number of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019467** (BR18_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-019467.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5562784312368143`** ❌<br>• **Card Discretionary Block Data** = **`28102015244691102110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-019467.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562784312368143' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5562784312368143` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Account Number of exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-019467.json line 14](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-019467.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-018834 → TD-TC-018834.step1.purchase.json, TD-TC-018834.step2.reversal.json<br>TC-018835 → TD-TC-018835.step1.purchase.json, TD-TC-018835.step2.timeout-reversal.json<br>TC-018836 → TD-TC-018836.step1.purchase.json, TD-TC-018836.step2.timeout-reversal.json<br>TC-018840 → TD-TC-018840.step1.purchase.json, TD-TC-018840.step2.timeout-reversal.json, TD-TC-018840.step3.timeout-reversal.json<br>TC-018841 → TD-TC-018841.step1.purchase.json, TD-TC-018841.step2.timeout-reversal.json<br>TC-018850 → TD-TC-018850.step1.purchase.json, TD-TC-018850.step2.reversal.json<br>TC-018851 → TD-TC-018851.step1.purchase.json, TD-TC-018851.step2.reversal.json<br>TC-018852 → TD-TC-018852.step1.purchase.json, TD-TC-018852.step2.timeout-reversal.json<br>TC-018853 → TD-TC-018853.step1.purchase.json, TD-TC-018853.step2.timeout-reversal.json<br>TC-018857 → TD-TC-018857.step1.purchase.json, TD-TC-018857.step2.timeout-reversal.json, TD-TC-018857.step3.timeout-reversal.json<br>TC-018858 → TD-TC-018858.step1.purchase.json, TD-TC-018858.step2.timeout-reversal.json<br>TC-018868 → TD-TC-018868.step1.purchase.json, TD-TC-018868.step2.reversal.json<br>TC-018869 → TD-TC-018869.step1.purchase.json, TD-TC-018869.step2.reversal.json<br>TC-018870 → TD-TC-018870.step1.purchase.json, TD-TC-018870.step2.timeout-reversal.json<br>TC-018871 → TD-TC-018871.step1.purchase.json, TD-TC-018871.step2.timeout-reversal.json<br>TC-018875 → TD-TC-018875.step1.purchase.json, TD-TC-018875.step2.timeout-reversal.json, TD-TC-018875.step3.timeout-reversal.json<br>TC-018876 → TD-TC-018876.step1.purchase.json, TD-TC-018876.step2.timeout-reversal.json<br>TC-018884 → TD-TC-018884.step1.purchase.json, TD-TC-018884.step2.reversal.json<br>TC-018885 → TD-TC-018885.step1.purchase.json, TD-TC-018885.step2.reversal.json<br>TC-018886 → TD-TC-018886.step1.purchase.json, TD-TC-018886.step2.timeout-reversal.json<br>TC-018887 → TD-TC-018887.step1.purchase.json, TD-TC-018887.step2.timeout-reversal.json<br>TC-018891 → TD-TC-018891.step1.purchase.json, TD-TC-018891.step2.timeout-reversal.json, TD-TC-018891.step3.timeout-reversal.json<br>TC-018892 → TD-TC-018892.step1.purchase.json, TD-TC-018892.step2.timeout-reversal.json<br>TC-018900 → TD-TC-018900.step1.purchase.json, TD-TC-018900.step2.reversal.json<br>TC-018901 → TD-TC-018901.step1.purchase.json, TD-TC-018901.step2.reversal.json<br>TC-018902 → TD-TC-018902.step1.purchase.json, TD-TC-018902.step2.timeout-reversal.json<br>TC-018903 → TD-TC-018903.step1.purchase.json, TD-TC-018903.step2.timeout-reversal.json<br>TC-018907 → TD-TC-018907.step1.purchase.json, TD-TC-018907.step2.timeout-reversal.json, TD-TC-018907.step3.timeout-reversal.json<br>TC-018908 → TD-TC-018908.step1.purchase.json, TD-TC-018908.step2.timeout-reversal.json<br>TC-018916 → TD-TC-018916.step1.purchase.json, TD-TC-018916.step2.reversal.json<br>TC-018917 → TD-TC-018917.step1.purchase.json, TD-TC-018917.step2.reversal.json<br>TC-018918 → TD-TC-018918.step1.purchase.json, TD-TC-018918.step2.timeout-reversal.json<br>TC-018919 → TD-TC-018919.step1.purchase.json, TD-TC-018919.step2.timeout-reversal.json<br>TC-018923 → TD-TC-018923.step1.purchase.json, TD-TC-018923.step2.timeout-reversal.json, TD-TC-018923.step3.timeout-reversal.json<br>TC-018924 → TD-TC-018924.step1.purchase.json, TD-TC-018924.step2.timeout-reversal.json<br>TC-018932 → TD-TC-018932.step1.purchase.json, TD-TC-018932.step2.reversal.json<br>TC-018933 → TD-TC-018933.step1.purchase.json, TD-TC-018933.step2.reversal.json<br>TC-018934 → TD-TC-018934.step1.purchase.json, TD-TC-018934.step2.timeout-reversal.json<br>TC-018935 → TD-TC-018935.step1.purchase.json, TD-TC-018935.step2.timeout-reversal.json<br>TC-018939 → TD-TC-018939.step1.purchase.json, TD-TC-018939.step2.timeout-reversal.json, TD-TC-018939.step3.timeout-reversal.json<br>TC-018940 → TD-TC-018940.step1.purchase.json, TD-TC-018940.step2.timeout-reversal.json<br>TC-018948 → TD-TC-018948.step1.purchase.json, TD-TC-018948.step2.reversal.json<br>TC-018949 → TD-TC-018949.step1.purchase.json, TD-TC-018949.step2.reversal.json<br>TC-018950 → TD-TC-018950.step1.purchase.json, TD-TC-018950.step2.timeout-reversal.json<br>TC-018951 → TD-TC-018951.step1.purchase.json, TD-TC-018951.step2.timeout-reversal.json<br>TC-018955 → TD-TC-018955.step1.purchase.json, TD-TC-018955.step2.timeout-reversal.json, TD-TC-018955.step3.timeout-reversal.json<br>TC-018956 → TD-TC-018956.step1.purchase.json, TD-TC-018956.step2.timeout-reversal.json<br>TC-018975 → TD-TC-018975.step1.auth-only.json, TD-TC-018975.step2.cancellation.json<br>TC-018976 → TD-TC-018976.step1.auth-only.json, TD-TC-018976.step2.cancellation.json<br>TC-018977 → TD-TC-018977.step1.auth-only.json, TD-TC-018977.step2.completion.json<br>TC-018978 → TD-TC-018978.step1.auth-only.json, TD-TC-018978.step2.completion.json<br>TC-018989 → TD-TC-018989.step1.auth-only.json, TD-TC-018989.step2.cancellation.json, TD-TC-018989.step3.cancellation.json<br>TC-018997 → TD-TC-018997.step1.auth-only.json, TD-TC-018997.step2.completion.json<br>TC-019014 → TD-TC-019014.step1.auth-only.json, TD-TC-019014.step2.cancellation.json<br>TC-019015 → TD-TC-019015.step1.auth-only.json, TD-TC-019015.step2.cancellation.json<br>TC-019016 → TD-TC-019016.step1.auth-only.json, TD-TC-019016.step2.completion.json<br>TC-019017 → TD-TC-019017.step1.auth-only.json, TD-TC-019017.step2.completion.json<br>TC-019029 → TD-TC-019029.step1.auth-only.json, TD-TC-019029.step2.cancellation.json, TD-TC-019029.step3.cancellation.json<br>TC-019035 → TD-TC-019035.step1.auth-only.json, TD-TC-019035.step2.completion.json<br>TC-019053 → TD-TC-019053.step1.auth-only.json, TD-TC-019053.step2.cancellation.json<br>TC-019054 → TD-TC-019054.step1.auth-only.json, TD-TC-019054.step2.cancellation.json<br>TC-019055 → TD-TC-019055.step1.auth-only.json, TD-TC-019055.step2.completion.json<br>TC-019056 → TD-TC-019056.step1.auth-only.json, TD-TC-019056.step2.completion.json<br>TC-019065 → TD-TC-019065.step1.auth-only.json, TD-TC-019065.step2.cancellation.json, TD-TC-019065.step3.cancellation.json<br>TC-019070 → TD-TC-019070.step1.auth-only.json, TD-TC-019070.step2.completion.json<br>TC-019077 → TD-TC-019077.json<br>TC-019078 → TD-TC-019078.json<br>TC-019091 → TD-TC-019091.step1.auth-only.json, TD-TC-019091.step2.cancellation.json<br>TC-019092 → TD-TC-019092.step1.auth-only.json, TD-TC-019092.step2.cancellation.json<br>TC-019093 → TD-TC-019093.step1.auth-only.json, TD-TC-019093.step2.completion.json<br>TC-019094 → TD-TC-019094.step1.auth-only.json, TD-TC-019094.step2.completion.json<br>TC-019103 → TD-TC-019103.step1.auth-only.json, TD-TC-019103.step2.cancellation.json, TD-TC-019103.step3.cancellation.json<br>TC-019108 → TD-TC-019108.step1.auth-only.json, TD-TC-019108.step2.completion.json<br>TC-019124 → TD-TC-019124.step1.auth-only.json, TD-TC-019124.step2.cancellation.json<br>TC-019125 → TD-TC-019125.step1.auth-only.json, TD-TC-019125.step2.cancellation.json<br>TC-019126 → TD-TC-019126.step1.auth-only.json, TD-TC-019126.step2.completion.json<br>TC-019127 → TD-TC-019127.step1.auth-only.json, TD-TC-019127.step2.completion.json<br>TC-019136 → TD-TC-019136.step1.auth-only.json, TD-TC-019136.step2.cancellation.json, TD-TC-019136.step3.cancellation.json<br>TC-019141 → TD-TC-019141.step1.auth-only.json, TD-TC-019141.step2.completion.json<br>TC-019157 → TD-TC-019157.step1.auth-only.json, TD-TC-019157.step2.cancellation.json<br>TC-019158 → TD-TC-019158.step1.auth-only.json, TD-TC-019158.step2.cancellation.json<br>TC-019159 → TD-TC-019159.step1.auth-only.json, TD-TC-019159.step2.completion.json<br>TC-019160 → TD-TC-019160.step1.auth-only.json, TD-TC-019160.step2.completion.json<br>TC-019169 → TD-TC-019169.step1.auth-only.json, TD-TC-019169.step2.cancellation.json, TD-TC-019169.step3.cancellation.json<br>TC-019174 → TD-TC-019174.step1.auth-only.json, TD-TC-019174.step2.completion.json<br>TC-019190 → TD-TC-019190.step1.auth-only.json, TD-TC-019190.step2.cancellation.json<br>TC-019191 → TD-TC-019191.step1.auth-only.json, TD-TC-019191.step2.cancellation.json<br>TC-019192 → TD-TC-019192.step1.auth-only.json, TD-TC-019192.step2.completion.json<br>TC-019193 → TD-TC-019193.step1.auth-only.json, TD-TC-019193.step2.completion.json<br>TC-019201 → TD-TC-019201.step1.auth-only.json, TD-TC-019201.step2.cancellation.json, TD-TC-019201.step3.cancellation.json<br>TC-019205 → TD-TC-019205.step1.auth-only.json, TD-TC-019205.step2.completion.json<br>TC-019223 → TD-TC-019223.step1.auth-only.json, TD-TC-019223.step2.cancellation.json<br>TC-019224 → TD-TC-019224.step1.auth-only.json, TD-TC-019224.step2.cancellation.json<br>TC-019225 → TD-TC-019225.step1.auth-only.json, TD-TC-019225.step2.completion.json<br>TC-019226 → TD-TC-019226.step1.auth-only.json, TD-TC-019226.step2.completion.json<br>TC-019235 → TD-TC-019235.step1.auth-only.json, TD-TC-019235.step2.cancellation.json, TD-TC-019235.step3.cancellation.json<br>TC-019240 → TD-TC-019240.step1.auth-only.json, TD-TC-019240.step2.completion.json<br>TC-019300 → TD-TC-019300.json<br>TC-019301 → TD-TC-019301.json<br>TC-019320 → TD-TC-019320.json<br>TC-019321 → TD-TC-019321.json<br>TC-019340 → TD-TC-019340.json<br>TC-019341 → TD-TC-019341.json<br>TC-019360 → TD-TC-019360.json<br>TC-019361 → TD-TC-019361.json<br>TC-019380 → TD-TC-019380.json<br>TC-019381 → TD-TC-019381.json<br>TC-019412 → TD-TC-019412.step1.purchase.json, TD-TC-019412.step2.reversal.json, TD-TC-019412.step3.reversal.json<br>TC-019414 → TD-TC-019414.step1.purchase.json, TD-TC-019414.step2.reversal.json, TD-TC-019414.step3.reversal.json<br>TC-019416 → TD-TC-019416.step1.purchase.json, TD-TC-019416.step2.reversal.json, TD-TC-019416.step3.reversal.json<br>TC-019418 → TD-TC-019418.step1.purchase.json, TD-TC-019418.step2.reversal.json, TD-TC-019418.step3.reversal.json<br>TC-019420 → TD-TC-019420.step1.purchase.json, TD-TC-019420.step2.reversal.json, TD-TC-019420.step3.reversal.json<br>TC-019422 → TD-TC-019422.step1.purchase.json, TD-TC-019422.step2.reversal.json, TD-TC-019422.step3.reversal.json<br>TC-019424 → TD-TC-019424.step1.purchase.json, TD-TC-019424.step2.reversal.json, TD-TC-019424.step3.reversal.json<br>TC-019455 → TD-TC-019455.json<br>TC-019456 → TD-TC-019456.json<br>TC-019457 → TD-TC-019457.json<br>TC-019458 → TD-TC-019458.json<br>TC-019459 → TD-TC-019459.json<br>TC-019460 → TD-TC-019460.json<br>TC-019462 → TD-TC-019462.json<br>TC-019463 → TD-TC-019463.json<br>TC-019465 → TD-TC-019465.json<br>TC-019466 → TD-TC-019466.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-018833.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018834** (BR18_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018834.step1.purchase.json`, `TD-TC-018834.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018834.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5560873269712841`**<br>• **Card Discretionary Block Data** = **`31032012428665621410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018834.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560873269712841`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188341`**<br>• **Approval Number** = **`YMJSDM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-018834.step1.purchase.json line 10](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018834.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-018932 → TD-TC-018932.step1.purchase.json, TD-TC-018932.step2.reversal.json<br>TC-018933 → TD-TC-018933.step1.purchase.json, TD-TC-018933.step2.reversal.json<br>TC-018934 → TD-TC-018934.step1.purchase.json, TD-TC-018934.step2.timeout-reversal.json<br>TC-018935 → TD-TC-018935.step1.purchase.json, TD-TC-018935.step2.timeout-reversal.json<br>TC-018939 → TD-TC-018939.step1.purchase.json, TD-TC-018939.step2.timeout-reversal.json, TD-TC-018939.step3.timeout-reversal.json<br>TC-018940 → TD-TC-018940.step1.purchase.json, TD-TC-018940.step2.timeout-reversal.json<br>TC-019190 → TD-TC-019190.step1.auth-only.json, TD-TC-019190.step2.cancellation.json<br>TC-019191 → TD-TC-019191.step1.auth-only.json, TD-TC-019191.step2.cancellation.json<br>TC-019192 → TD-TC-019192.step1.auth-only.json, TD-TC-019192.step2.completion.json<br>TC-019193 → TD-TC-019193.step1.auth-only.json, TD-TC-019193.step2.completion.json<br>TC-019201 → TD-TC-019201.step1.auth-only.json, TD-TC-019201.step2.cancellation.json, TD-TC-019201.step3.cancellation.json<br>TC-019205 → TD-TC-019205.step1.auth-only.json, TD-TC-019205.step2.completion.json<br>TC-019457 → TD-TC-019457.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018932** (BR18_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018932.step1.purchase.json`, `TD-TC-018932.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018932.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564859153677295`**<br>• **Card Discretionary Block Data** = **`0427`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`189321`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-018932.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564859153677295`**<br>• **Card Discretionary Block Data** = **`0427`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ZFPN6N`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-018932.step1.purchase.json line 27](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-019457 → TD-TC-019457.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019457** (BR18_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-019457.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5560925209376812`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Sequence Number** = **`194571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-019457.json line 27](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-019457.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-019466 → TD-TC-019466.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019466** (BR18_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-019466.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`194661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-019466.json line 15](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-019466.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-018837 → TD-TC-018837.json<br>TC-018838 → TD-TC-018838.step1.purchase.json, TD-TC-018838.step2.reversal.json<br>TC-018839 → TD-TC-018839.step1.purchase.json, TD-TC-018839.step2.timeout-reversal.json<br>TC-018842 → TD-TC-018842.step1.purchase.json, TD-TC-018842.step2.timeout-reversal.json<br>TC-018843 → TD-TC-018843.step1.purchase.json, TD-TC-018843.step2.timeout-reversal.json<br>TC-018844 → TD-TC-018844.step1.purchase.json, TD-TC-018844.step2.timeout-reversal.json, TD-TC-018844.step3.timeout-reversal.json, TD-TC-018844.step4.timeout-reversal.json<br>TC-018845 → TD-TC-018845.step1.purchase.json, TD-TC-018845.step2.reversal.json, TD-TC-018845.step3.totals.json<br>TC-018846 → TD-TC-018846.step1.purchase.json, TD-TC-018846.step2.totals.json<br>TC-018847 → TD-TC-018847.json<br>TC-018849 → TD-TC-018849.json<br>TC-018854 → TD-TC-018854.json<br>TC-018855 → TD-TC-018855.step1.purchase.json, TD-TC-018855.step2.reversal.json<br>TC-018856 → TD-TC-018856.step1.purchase.json, TD-TC-018856.step2.timeout-reversal.json<br>TC-018859 → TD-TC-018859.step1.purchase.json, TD-TC-018859.step2.timeout-reversal.json<br>TC-018860 → TD-TC-018860.step1.purchase.json, TD-TC-018860.step2.timeout-reversal.json<br>TC-018861 → TD-TC-018861.step1.purchase.json, TD-TC-018861.step2.timeout-reversal.json, TD-TC-018861.step3.timeout-reversal.json, TD-TC-018861.step4.timeout-reversal.json<br>TC-018862 → TD-TC-018862.step1.purchase.json, TD-TC-018862.step2.reversal.json, TD-TC-018862.step3.totals.json<br>TC-018863 → TD-TC-018863.step1.purchase.json, TD-TC-018863.step2.totals.json<br>TC-018864 → TD-TC-018864.json<br>TC-018866 → TD-TC-018866.step1.purchase.json, TD-TC-018866.step2.reversal.json<br>TC-018867 → TD-TC-018867.json<br>TC-018872 → TD-TC-018872.json<br>TC-018873 → TD-TC-018873.step1.purchase.json, TD-TC-018873.step2.reversal.json<br>TC-018874 → TD-TC-018874.step1.purchase.json, TD-TC-018874.step2.timeout-reversal.json<br>TC-018877 → TD-TC-018877.step1.purchase.json, TD-TC-018877.step2.timeout-reversal.json<br>TC-018878 → TD-TC-018878.step1.purchase.json, TD-TC-018878.step2.timeout-reversal.json<br>TC-018879 → TD-TC-018879.step1.purchase.json, TD-TC-018879.step2.timeout-reversal.json, TD-TC-018879.step3.timeout-reversal.json, TD-TC-018879.step4.timeout-reversal.json<br>TC-018880 → TD-TC-018880.step1.purchase.json, TD-TC-018880.step2.reversal.json, TD-TC-018880.step3.totals.json<br>TC-018881 → TD-TC-018881.step1.purchase.json, TD-TC-018881.step2.totals.json<br>TC-018883 → TD-TC-018883.json<br>TC-018888 → TD-TC-018888.json<br>TC-018889 → TD-TC-018889.step1.purchase.json, TD-TC-018889.step2.reversal.json<br>TC-018890 → TD-TC-018890.step1.purchase.json, TD-TC-018890.step2.timeout-reversal.json<br>TC-018893 → TD-TC-018893.step1.purchase.json, TD-TC-018893.step2.timeout-reversal.json<br>TC-018894 → TD-TC-018894.step1.purchase.json, TD-TC-018894.step2.timeout-reversal.json<br>TC-018895 → TD-TC-018895.step1.purchase.json, TD-TC-018895.step2.timeout-reversal.json, TD-TC-018895.step3.timeout-reversal.json, TD-TC-018895.step4.timeout-reversal.json<br>TC-018896 → TD-TC-018896.step1.purchase.json, TD-TC-018896.step2.reversal.json, TD-TC-018896.step3.totals.json<br>TC-018897 → TD-TC-018897.step1.purchase.json, TD-TC-018897.step2.totals.json<br>TC-018899 → TD-TC-018899.json<br>TC-018904 → TD-TC-018904.json<br>TC-018905 → TD-TC-018905.step1.purchase.json, TD-TC-018905.step2.reversal.json<br>TC-018906 → TD-TC-018906.step1.purchase.json, TD-TC-018906.step2.timeout-reversal.json<br>TC-018909 → TD-TC-018909.step1.purchase.json, TD-TC-018909.step2.timeout-reversal.json<br>TC-018910 → TD-TC-018910.step1.purchase.json, TD-TC-018910.step2.timeout-reversal.json<br>TC-018911 → TD-TC-018911.step1.purchase.json, TD-TC-018911.step2.timeout-reversal.json, TD-TC-018911.step3.timeout-reversal.json, TD-TC-018911.step4.timeout-reversal.json<br>TC-018912 → TD-TC-018912.step1.purchase.json, TD-TC-018912.step2.reversal.json, TD-TC-018912.step3.totals.json<br>TC-018913 → TD-TC-018913.step1.purchase.json, TD-TC-018913.step2.totals.json<br>TC-018915 → TD-TC-018915.json<br>TC-018920 → TD-TC-018920.json<br>TC-018921 → TD-TC-018921.step1.purchase.json, TD-TC-018921.step2.reversal.json<br>TC-018922 → TD-TC-018922.step1.purchase.json, TD-TC-018922.step2.timeout-reversal.json<br>TC-018925 → TD-TC-018925.step1.purchase.json, TD-TC-018925.step2.timeout-reversal.json<br>TC-018926 → TD-TC-018926.step1.purchase.json, TD-TC-018926.step2.timeout-reversal.json<br>TC-018927 → TD-TC-018927.step1.purchase.json, TD-TC-018927.step2.timeout-reversal.json, TD-TC-018927.step3.timeout-reversal.json, TD-TC-018927.step4.timeout-reversal.json<br>TC-018928 → TD-TC-018928.step1.purchase.json, TD-TC-018928.step2.reversal.json, TD-TC-018928.step3.totals.json<br>TC-018929 → TD-TC-018929.step1.purchase.json, TD-TC-018929.step2.totals.json<br>TC-018931 → TD-TC-018931.json<br>TC-018936 → TD-TC-018936.json<br>TC-018937 → TD-TC-018937.step1.purchase.json, TD-TC-018937.step2.reversal.json<br>TC-018938 → TD-TC-018938.step1.purchase.json, TD-TC-018938.step2.timeout-reversal.json<br>TC-018941 → TD-TC-018941.step1.purchase.json, TD-TC-018941.step2.timeout-reversal.json<br>TC-018942 → TD-TC-018942.step1.purchase.json, TD-TC-018942.step2.timeout-reversal.json<br>TC-018943 → TD-TC-018943.step1.purchase.json, TD-TC-018943.step2.timeout-reversal.json, TD-TC-018943.step3.timeout-reversal.json, TD-TC-018943.step4.timeout-reversal.json<br>TC-018944 → TD-TC-018944.step1.purchase.json, TD-TC-018944.step2.reversal.json, TD-TC-018944.step3.totals.json<br>TC-018945 → TD-TC-018945.step1.purchase.json, TD-TC-018945.step2.totals.json<br>TC-018947 → TD-TC-018947.json<br>TC-018952 → TD-TC-018952.json<br>TC-018953 → TD-TC-018953.step1.purchase.json, TD-TC-018953.step2.reversal.json<br>TC-018954 → TD-TC-018954.step1.purchase.json, TD-TC-018954.step2.timeout-reversal.json<br>TC-018957 → TD-TC-018957.step1.purchase.json, TD-TC-018957.step2.timeout-reversal.json<br>TC-018958 → TD-TC-018958.step1.purchase.json, TD-TC-018958.step2.timeout-reversal.json<br>TC-018959 → TD-TC-018959.step1.purchase.json, TD-TC-018959.step2.timeout-reversal.json, TD-TC-018959.step3.timeout-reversal.json, TD-TC-018959.step4.timeout-reversal.json<br>TC-018960 → TD-TC-018960.step1.purchase.json, TD-TC-018960.step2.reversal.json, TD-TC-018960.step3.totals.json<br>TC-018961 → TD-TC-018961.step1.purchase.json, TD-TC-018961.step2.totals.json<br>TC-018963 → TD-TC-018963.json<br>TC-018964 → TD-TC-018964.json<br>TC-018965 → TD-TC-018965.json<br>TC-018966 → TD-TC-018966.json<br>TC-018967 → TD-TC-018967.json<br>TC-018968 → TD-TC-018968.json<br>TC-018969 → TD-TC-018969.json<br>TC-018970 → TD-TC-018970.json<br>TC-018971 → TD-TC-018971.json<br>TC-018972 → TD-TC-018972.json<br>TC-018973 → TD-TC-018973.json<br>TC-018974 → TD-TC-018974.json<br>TC-018979 → TD-TC-018979.json<br>TC-018980 → TD-TC-018980.json<br>TC-018981 → TD-TC-018981.step1.auth-only.json, TD-TC-018981.step2.cancellation.json<br>TC-018982 → TD-TC-018982.step1.auth-only.json, TD-TC-018982.step2.completion.json<br>TC-018983 → TD-TC-018983.step1.auth-only.json, TD-TC-018983.step2.completion.json, TD-TC-018983.step3.reversal.json<br>TC-018984 → TD-TC-018984.step1.auth-only.json, TD-TC-018984.step2.completion.json, TD-TC-018984.step3.timeout-reversal.json<br>TC-018985 → TD-TC-018985.step1.auth-only.json, TD-TC-018985.step2.completion.json<br>TC-018986 → TD-TC-018986.step1.auth-only.json, TD-TC-018986.step2.completion.json<br>TC-018987 → TD-TC-018987.step1.auth-only.json, TD-TC-018987.step2.completion.json<br>TC-018988 → TD-TC-018988.step1.auth-only.json, TD-TC-018988.step2.completion.json<br>TC-018990 → TD-TC-018990.step1.auth-only.json, TD-TC-018990.step2.cancellation.json, TD-TC-018990.step3.totals.json<br>TC-018991 → TD-TC-018991.step1.auth-only.json, TD-TC-018991.step2.completion.json, TD-TC-018991.step3.totals.json<br>TC-018992 → TD-TC-018992.step1.auth-only.json, TD-TC-018992.step2.totals.json<br>TC-018993 → TD-TC-018993.json<br>TC-018994 → TD-TC-018994.json<br>TC-018995 → TD-TC-018995.json<br>TC-018996 → TD-TC-018996.json<br>TC-018998 → TD-TC-018998.json<br>TC-018999 → TD-TC-018999.json<br>TC-019001 → TD-TC-019001.json<br>TC-019002 → TD-TC-019002.json<br>TC-019003 → TD-TC-019003.json<br>TC-019004 → TD-TC-019004.json<br>TC-019005 → TD-TC-019005.json<br>TC-019006 → TD-TC-019006.json<br>TC-019007 → TD-TC-019007.json<br>TC-019008 → TD-TC-019008.json<br>TC-019009 → TD-TC-019009.json<br>TC-019010 → TD-TC-019010.json<br>TC-019011 → TD-TC-019011.json<br>TC-019012 → TD-TC-019012.json<br>TC-019013 → TD-TC-019013.json<br>TC-019018 → TD-TC-019018.json<br>TC-019019 → TD-TC-019019.json<br>TC-019020 → TD-TC-019020.json<br>TC-019021 → TD-TC-019021.step1.auth-only.json, TD-TC-019021.step2.cancellation.json<br>TC-019022 → TD-TC-019022.step1.auth-only.json, TD-TC-019022.step2.completion.json<br>TC-019023 → TD-TC-019023.step1.auth-only.json, TD-TC-019023.step2.completion.json, TD-TC-019023.step3.reversal.json<br>TC-019024 → TD-TC-019024.step1.auth-only.json, TD-TC-019024.step2.completion.json, TD-TC-019024.step3.timeout-reversal.json<br>TC-019025 → TD-TC-019025.step1.auth-only.json, TD-TC-019025.step2.completion.json<br>TC-019026 → TD-TC-019026.step1.auth-only.json, TD-TC-019026.step2.completion.json<br>TC-019027 → TD-TC-019027.step1.auth-only.json, TD-TC-019027.step2.completion.json<br>TC-019028 → TD-TC-019028.step1.auth-only.json, TD-TC-019028.step2.completion.json<br>TC-019030 → TD-TC-019030.step1.auth-only.json, TD-TC-019030.step2.cancellation.json, TD-TC-019030.step3.totals.json<br>TC-019031 → TD-TC-019031.step1.auth-only.json, TD-TC-019031.step2.completion.json, TD-TC-019031.step3.totals.json<br>TC-019032 → TD-TC-019032.step1.auth-only.json, TD-TC-019032.step2.totals.json<br>TC-019033 → TD-TC-019033.json<br>TC-019034 → TD-TC-019034.json<br>TC-019036 → TD-TC-019036.json<br>TC-019037 → TD-TC-019037.json<br>TC-019039 → TD-TC-019039.json<br>TC-019040 → TD-TC-019040.step1.auth-only.json, TD-TC-019040.step2.cancellation.json<br>TC-019041 → TD-TC-019041.step1.auth-only.json, TD-TC-019041.step2.completion.json<br>TC-019042 → TD-TC-019042.json<br>TC-019044 → TD-TC-019044.json<br>TC-019045 → TD-TC-019045.json<br>TC-019046 → TD-TC-019046.json<br>TC-019047 → TD-TC-019047.json<br>TC-019049 → TD-TC-019049.json<br>TC-019050 → TD-TC-019050.json<br>TC-019051 → TD-TC-019051.json<br>TC-019052 → TD-TC-019052.json<br>TC-019057 → TD-TC-019057.json<br>TC-019059 → TD-TC-019059.step1.auth-only.json, TD-TC-019059.step2.cancellation.json<br>TC-019060 → TD-TC-019060.step1.auth-only.json, TD-TC-019060.step2.completion.json<br>TC-019061 → TD-TC-019061.step1.auth-only.json, TD-TC-019061.step2.completion.json, TD-TC-019061.step3.reversal.json<br>TC-019062 → TD-TC-019062.step1.auth-only.json, TD-TC-019062.step2.completion.json, TD-TC-019062.step3.timeout-reversal.json<br>TC-019063 → TD-TC-019063.step1.auth-only.json, TD-TC-019063.step2.completion.json<br>TC-019064 → TD-TC-019064.step1.auth-only.json, TD-TC-019064.step2.completion.json<br>TC-019066 → TD-TC-019066.step1.auth-only.json, TD-TC-019066.step2.cancellation.json, TD-TC-019066.step3.totals.json<br>TC-019067 → TD-TC-019067.step1.auth-only.json, TD-TC-019067.step2.completion.json, TD-TC-019067.step3.totals.json<br>TC-019068 → TD-TC-019068.step1.auth-only.json, TD-TC-019068.step2.totals.json<br>TC-019069 → TD-TC-019069.json<br>TC-019071 → TD-TC-019071.json<br>TC-019072 → TD-TC-019072.json<br>TC-019075 → TD-TC-019075.json<br>TC-019076 → TD-TC-019076.json<br>TC-019079 → TD-TC-019079.json<br>TC-019080 → TD-TC-019080.json<br>TC-019082 → TD-TC-019082.json<br>TC-019083 → TD-TC-019083.json<br>TC-019084 → TD-TC-019084.json<br>TC-019085 → TD-TC-019085.json<br>TC-019087 → TD-TC-019087.json<br>TC-019088 → TD-TC-019088.json<br>TC-019089 → TD-TC-019089.json<br>TC-019090 → TD-TC-019090.json<br>TC-019095 → TD-TC-019095.json<br>TC-019097 → TD-TC-019097.step1.auth-only.json, TD-TC-019097.step2.cancellation.json<br>TC-019098 → TD-TC-019098.step1.auth-only.json, TD-TC-019098.step2.completion.json<br>TC-019099 → TD-TC-019099.step1.auth-only.json, TD-TC-019099.step2.completion.json, TD-TC-019099.step3.reversal.json<br>TC-019100 → TD-TC-019100.step1.auth-only.json, TD-TC-019100.step2.completion.json, TD-TC-019100.step3.timeout-reversal.json<br>TC-019101 → TD-TC-019101.step1.auth-only.json, TD-TC-019101.step2.completion.json<br>TC-019102 → TD-TC-019102.step1.auth-only.json, TD-TC-019102.step2.completion.json<br>TC-019104 → TD-TC-019104.step1.auth-only.json, TD-TC-019104.step2.cancellation.json, TD-TC-019104.step3.totals.json<br>TC-019105 → TD-TC-019105.step1.auth-only.json, TD-TC-019105.step2.completion.json, TD-TC-019105.step3.totals.json<br>TC-019106 → TD-TC-019106.step1.auth-only.json, TD-TC-019106.step2.totals.json<br>TC-019107 → TD-TC-019107.json<br>TC-019109 → TD-TC-019109.json<br>TC-019110 → TD-TC-019110.json<br>TC-019113 → TD-TC-019113.json<br>TC-019115 → TD-TC-019115.json<br>TC-019116 → TD-TC-019116.json<br>TC-019117 → TD-TC-019117.json<br>TC-019118 → TD-TC-019118.json<br>TC-019120 → TD-TC-019120.json<br>TC-019121 → TD-TC-019121.json<br>TC-019122 → TD-TC-019122.json<br>TC-019123 → TD-TC-019123.json<br>TC-019128 → TD-TC-019128.json<br>TC-019130 → TD-TC-019130.step1.auth-only.json, TD-TC-019130.step2.cancellation.json<br>TC-019131 → TD-TC-019131.step1.auth-only.json, TD-TC-019131.step2.completion.json<br>TC-019132 → TD-TC-019132.step1.auth-only.json, TD-TC-019132.step2.completion.json, TD-TC-019132.step3.reversal.json<br>TC-019133 → TD-TC-019133.step1.auth-only.json, TD-TC-019133.step2.completion.json, TD-TC-019133.step3.timeout-reversal.json<br>TC-019134 → TD-TC-019134.step1.auth-only.json, TD-TC-019134.step2.completion.json<br>TC-019135 → TD-TC-019135.step1.auth-only.json, TD-TC-019135.step2.completion.json<br>TC-019137 → TD-TC-019137.step1.auth-only.json, TD-TC-019137.step2.cancellation.json, TD-TC-019137.step3.totals.json<br>TC-019138 → TD-TC-019138.step1.auth-only.json, TD-TC-019138.step2.completion.json, TD-TC-019138.step3.totals.json<br>TC-019139 → TD-TC-019139.step1.auth-only.json, TD-TC-019139.step2.totals.json<br>TC-019140 → TD-TC-019140.json<br>TC-019142 → TD-TC-019142.json<br>TC-019143 → TD-TC-019143.json<br>TC-019146 → TD-TC-019146.json<br>TC-019148 → TD-TC-019148.json<br>TC-019149 → TD-TC-019149.json<br>TC-019150 → TD-TC-019150.json<br>TC-019151 → TD-TC-019151.json<br>TC-019153 → TD-TC-019153.json<br>TC-019154 → TD-TC-019154.json<br>TC-019155 → TD-TC-019155.json<br>TC-019156 → TD-TC-019156.json<br>TC-019161 → TD-TC-019161.json<br>TC-019163 → TD-TC-019163.step1.auth-only.json, TD-TC-019163.step2.cancellation.json<br>TC-019164 → TD-TC-019164.step1.auth-only.json, TD-TC-019164.step2.completion.json<br>TC-019165 → TD-TC-019165.step1.auth-only.json, TD-TC-019165.step2.completion.json, TD-TC-019165.step3.reversal.json<br>TC-019166 → TD-TC-019166.step1.auth-only.json, TD-TC-019166.step2.completion.json, TD-TC-019166.step3.timeout-reversal.json<br>TC-019167 → TD-TC-019167.step1.auth-only.json, TD-TC-019167.step2.completion.json<br>TC-019168 → TD-TC-019168.step1.auth-only.json, TD-TC-019168.step2.completion.json<br>TC-019170 → TD-TC-019170.step1.auth-only.json, TD-TC-019170.step2.cancellation.json, TD-TC-019170.step3.totals.json<br>TC-019171 → TD-TC-019171.step1.auth-only.json, TD-TC-019171.step2.completion.json, TD-TC-019171.step3.totals.json<br>TC-019172 → TD-TC-019172.step1.auth-only.json, TD-TC-019172.step2.totals.json<br>TC-019173 → TD-TC-019173.json<br>TC-019175 → TD-TC-019175.json<br>TC-019176 → TD-TC-019176.json<br>TC-019179 → TD-TC-019179.json<br>TC-019181 → TD-TC-019181.json<br>TC-019182 → TD-TC-019182.json<br>TC-019183 → TD-TC-019183.json<br>TC-019184 → TD-TC-019184.json<br>TC-019186 → TD-TC-019186.json<br>TC-019187 → TD-TC-019187.json<br>TC-019188 → TD-TC-019188.json<br>TC-019189 → TD-TC-019189.json<br>TC-019194 → TD-TC-019194.json<br>TC-019195 → TD-TC-019195.step1.auth-only.json, TD-TC-019195.step2.cancellation.json<br>TC-019196 → TD-TC-019196.step1.auth-only.json, TD-TC-019196.step2.completion.json<br>TC-019197 → TD-TC-019197.step1.auth-only.json, TD-TC-019197.step2.completion.json, TD-TC-019197.step3.reversal.json<br>TC-019198 → TD-TC-019198.step1.auth-only.json, TD-TC-019198.step2.completion.json, TD-TC-019198.step3.timeout-reversal.json<br>TC-019199 → TD-TC-019199.step1.auth-only.json, TD-TC-019199.step2.completion.json<br>TC-019200 → TD-TC-019200.step1.auth-only.json, TD-TC-019200.step2.completion.json<br>TC-019202 → TD-TC-019202.step1.auth-only.json, TD-TC-019202.step2.cancellation.json, TD-TC-019202.step3.totals.json<br>TC-019203 → TD-TC-019203.step1.auth-only.json, TD-TC-019203.step2.completion.json, TD-TC-019203.step3.totals.json<br>TC-019204 → TD-TC-019204.step1.auth-only.json, TD-TC-019204.step2.totals.json<br>TC-019206 → TD-TC-019206.json<br>TC-019207 → TD-TC-019207.json<br>TC-019211 → TD-TC-019211.json<br>TC-019212 → TD-TC-019212.json<br>TC-019214 → TD-TC-019214.json<br>TC-019215 → TD-TC-019215.json<br>TC-019216 → TD-TC-019216.json<br>TC-019217 → TD-TC-019217.json<br>TC-019219 → TD-TC-019219.json<br>TC-019220 → TD-TC-019220.json<br>TC-019221 → TD-TC-019221.json<br>TC-019222 → TD-TC-019222.json<br>TC-019227 → TD-TC-019227.json<br>TC-019229 → TD-TC-019229.step1.auth-only.json, TD-TC-019229.step2.cancellation.json<br>TC-019230 → TD-TC-019230.step1.auth-only.json, TD-TC-019230.step2.completion.json<br>TC-019231 → TD-TC-019231.step1.auth-only.json, TD-TC-019231.step2.completion.json, TD-TC-019231.step3.reversal.json<br>TC-019232 → TD-TC-019232.step1.auth-only.json, TD-TC-019232.step2.completion.json, TD-TC-019232.step3.timeout-reversal.json<br>TC-019233 → TD-TC-019233.step1.auth-only.json, TD-TC-019233.step2.completion.json<br>TC-019234 → TD-TC-019234.step1.auth-only.json, TD-TC-019234.step2.completion.json<br>TC-019236 → TD-TC-019236.step1.auth-only.json, TD-TC-019236.step2.cancellation.json, TD-TC-019236.step3.totals.json<br>TC-019237 → TD-TC-019237.step1.auth-only.json, TD-TC-019237.step2.completion.json, TD-TC-019237.step3.totals.json<br>TC-019238 → TD-TC-019238.step1.auth-only.json, TD-TC-019238.step2.totals.json<br>TC-019239 → TD-TC-019239.json<br>TC-019241 → TD-TC-019241.json<br>TC-019242 → TD-TC-019242.json<br>TC-019245 → TD-TC-019245.json<br>TC-019246 → TD-TC-019246.step1.return.json, TD-TC-019246.step2.totals.json<br>TC-019247 → TD-TC-019247.json<br>TC-019249 → TD-TC-019249.json<br>TC-019250 → TD-TC-019250.step1.return.json, TD-TC-019250.step2.totals.json<br>TC-019251 → TD-TC-019251.json<br>TC-019253 → TD-TC-019253.json<br>TC-019254 → TD-TC-019254.step1.return.json, TD-TC-019254.step2.totals.json<br>TC-019256 → TD-TC-019256.json<br>TC-019257 → TD-TC-019257.step1.return.json, TD-TC-019257.step2.totals.json<br>TC-019259 → TD-TC-019259.json<br>TC-019260 → TD-TC-019260.step1.return.json, TD-TC-019260.step2.totals.json<br>TC-019262 → TD-TC-019262.json<br>TC-019263 → TD-TC-019263.step1.return.json, TD-TC-019263.step2.totals.json<br>TC-019265 → TD-TC-019265.json<br>TC-019266 → TD-TC-019266.step1.return.json, TD-TC-019266.step2.totals.json<br>TC-019268 → TD-TC-019268.json<br>TC-019269 → TD-TC-019269.step1.return.json, TD-TC-019269.step2.totals.json<br>TC-019271 → TD-TC-019271.json<br>TC-019272 → TD-TC-019272.step1.balance-inquiry.json, TD-TC-019272.step2.totals.json<br>TC-019273 → TD-TC-019273.json<br>TC-019275 → TD-TC-019275.json<br>TC-019276 → TD-TC-019276.step1.balance-inquiry.json, TD-TC-019276.step2.totals.json<br>TC-019277 → TD-TC-019277.json<br>TC-019279 → TD-TC-019279.json<br>TC-019280 → TD-TC-019280.step1.balance-inquiry.json, TD-TC-019280.step2.totals.json<br>TC-019282 → TD-TC-019282.json<br>TC-019283 → TD-TC-019283.step1.balance-inquiry.json, TD-TC-019283.step2.totals.json<br>TC-019285 → TD-TC-019285.json<br>TC-019286 → TD-TC-019286.step1.balance-inquiry.json, TD-TC-019286.step2.totals.json<br>TC-019288 → TD-TC-019288.json<br>TC-019289 → TD-TC-019289.step1.balance-inquiry.json, TD-TC-019289.step2.totals.json<br>TC-019291 → TD-TC-019291.json<br>TC-019292 → TD-TC-019292.step1.balance-inquiry.json, TD-TC-019292.step2.totals.json<br>TC-019294 → TD-TC-019294.json<br>TC-019295 → TD-TC-019295.step1.balance-inquiry.json, TD-TC-019295.step2.totals.json<br>TC-019297 → TD-TC-019297.json<br>TC-019298 → TD-TC-019298.step1.sv-activation.json, TD-TC-019298.step2.totals.json<br>TC-019302 → TD-TC-019302.json<br>TC-019303 → TD-TC-019303.step1.sv-activation.json, TD-TC-019303.step2.totals.json<br>TC-019305 → TD-TC-019305.json<br>TC-019306 → TD-TC-019306.step1.sv-activation.json, TD-TC-019306.step2.totals.json<br>TC-019308 → TD-TC-019308.json<br>TC-019309 → TD-TC-019309.step1.sv-activation.json, TD-TC-019309.step2.totals.json<br>TC-019311 → TD-TC-019311.json<br>TC-019312 → TD-TC-019312.step1.sv-activation.json, TD-TC-019312.step2.totals.json<br>TC-019314 → TD-TC-019314.json<br>TC-019315 → TD-TC-019315.step1.sv-activation.json, TD-TC-019315.step2.totals.json<br>TC-019317 → TD-TC-019317.json<br>TC-019318 → TD-TC-019318.step1.sv-deactivation.json, TD-TC-019318.step2.totals.json<br>TC-019322 → TD-TC-019322.json<br>TC-019323 → TD-TC-019323.step1.sv-deactivation.json, TD-TC-019323.step2.totals.json<br>TC-019325 → TD-TC-019325.json<br>TC-019326 → TD-TC-019326.step1.sv-deactivation.json, TD-TC-019326.step2.totals.json<br>TC-019328 → TD-TC-019328.json<br>TC-019329 → TD-TC-019329.step1.sv-deactivation.json, TD-TC-019329.step2.totals.json<br>TC-019331 → TD-TC-019331.json<br>TC-019332 → TD-TC-019332.step1.sv-deactivation.json, TD-TC-019332.step2.totals.json<br>TC-019334 → TD-TC-019334.json<br>TC-019335 → TD-TC-019335.step1.sv-deactivation.json, TD-TC-019335.step2.totals.json<br>TC-019337 → TD-TC-019337.json<br>TC-019338 → TD-TC-019338.step1.sv-balance-merge.json, TD-TC-019338.step2.totals.json<br>TC-019342 → TD-TC-019342.json<br>TC-019343 → TD-TC-019343.step1.sv-balance-merge.json, TD-TC-019343.step2.totals.json<br>TC-019345 → TD-TC-019345.json<br>TC-019346 → TD-TC-019346.step1.sv-balance-merge.json, TD-TC-019346.step2.totals.json<br>TC-019348 → TD-TC-019348.json<br>TC-019349 → TD-TC-019349.step1.sv-balance-merge.json, TD-TC-019349.step2.totals.json<br>TC-019351 → TD-TC-019351.json<br>TC-019352 → TD-TC-019352.step1.sv-balance-merge.json, TD-TC-019352.step2.totals.json<br>TC-019354 → TD-TC-019354.json<br>TC-019355 → TD-TC-019355.step1.sv-balance-merge.json, TD-TC-019355.step2.totals.json<br>TC-019357 → TD-TC-019357.json<br>TC-019358 → TD-TC-019358.step1.sv-replace-card.json, TD-TC-019358.step2.totals.json<br>TC-019362 → TD-TC-019362.json<br>TC-019363 → TD-TC-019363.step1.sv-replace-card.json, TD-TC-019363.step2.totals.json<br>TC-019365 → TD-TC-019365.json<br>TC-019366 → TD-TC-019366.step1.sv-replace-card.json, TD-TC-019366.step2.totals.json<br>TC-019368 → TD-TC-019368.json<br>TC-019369 → TD-TC-019369.step1.sv-replace-card.json, TD-TC-019369.step2.totals.json<br>TC-019371 → TD-TC-019371.json<br>TC-019372 → TD-TC-019372.step1.sv-replace-card.json, TD-TC-019372.step2.totals.json<br>TC-019374 → TD-TC-019374.json<br>TC-019375 → TD-TC-019375.step1.sv-replace-card.json, TD-TC-019375.step2.totals.json<br>TC-019377 → TD-TC-019377.json<br>TC-019378 → TD-TC-019378.step1.sv-recharge.json, TD-TC-019378.step2.totals.json<br>TC-019382 → TD-TC-019382.json<br>TC-019383 → TD-TC-019383.step1.sv-recharge.json, TD-TC-019383.step2.totals.json<br>TC-019385 → TD-TC-019385.json<br>TC-019386 → TD-TC-019386.step1.sv-recharge.json, TD-TC-019386.step2.totals.json<br>TC-019388 → TD-TC-019388.json<br>TC-019389 → TD-TC-019389.step1.sv-recharge.json, TD-TC-019389.step2.totals.json<br>TC-019391 → TD-TC-019391.json<br>TC-019392 → TD-TC-019392.step1.sv-recharge.json, TD-TC-019392.step2.totals.json<br>TC-019394 → TD-TC-019394.json<br>TC-019395 → TD-TC-019395.step1.sv-recharge.json, TD-TC-019395.step2.totals.json<br>TC-019397 → TD-TC-019397.json<br>TC-019398 → TD-TC-019398.json<br>TC-019399 → TD-TC-019399.json<br>TC-019400 → TD-TC-019400.json<br>TC-019401 → TD-TC-019401.json<br>TC-019402 → TD-TC-019402.json<br>TC-019403 → TD-TC-019403.json<br>TC-019404 → TD-TC-019404.json<br>TC-019405 → TD-TC-019405.json<br>TC-019406 → TD-TC-019406.json<br>TC-019407 → TD-TC-019407.json<br>TC-019408 → TD-TC-019408.json<br>TC-019409 → TD-TC-019409.json<br>TC-019410 → TD-TC-019410.json<br>TC-019411 → TD-TC-019411.json<br>TC-019413 → TD-TC-019413.json<br>TC-019415 → TD-TC-019415.json<br>TC-019417 → TD-TC-019417.json<br>TC-019419 → TD-TC-019419.json<br>TC-019421 → TD-TC-019421.json<br>TC-019423 → TD-TC-019423.json<br>TC-019425 → TD-TC-019425.json<br>TC-019426 → TD-TC-019426.json<br>TC-019428 → TD-TC-019428.json<br>TC-019429 → TD-TC-019429.json<br>TC-019431 → TD-TC-019431.json<br>TC-019433 → TD-TC-019433.json<br>TC-019435 → TD-TC-019435.json<br>TC-019437 → TD-TC-019437.json<br>TC-019439 → TD-TC-019439.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-018832.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018837** (BR18_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-018837.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5533154423091024`**<br>• **Card Discretionary Block Data** = **`32072017784093151510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188371`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`2740`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-018837.json line 10](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018837.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-018931 → TD-TC-018931.json<br>TC-018936 → TD-TC-018936.json<br>TC-018937 → TD-TC-018937.step1.purchase.json, TD-TC-018937.step2.reversal.json<br>TC-018938 → TD-TC-018938.step1.purchase.json, TD-TC-018938.step2.timeout-reversal.json<br>TC-018941 → TD-TC-018941.step1.purchase.json, TD-TC-018941.step2.timeout-reversal.json<br>TC-018942 → TD-TC-018942.step1.purchase.json, TD-TC-018942.step2.timeout-reversal.json<br>TC-018943 → TD-TC-018943.step1.purchase.json, TD-TC-018943.step2.timeout-reversal.json, TD-TC-018943.step3.timeout-reversal.json, TD-TC-018943.step4.timeout-reversal.json<br>TC-018944 → TD-TC-018944.step1.purchase.json, TD-TC-018944.step2.reversal.json, TD-TC-018944.step3.totals.json<br>TC-018945 → TD-TC-018945.step1.purchase.json, TD-TC-018945.step2.totals.json<br>TC-019179 → TD-TC-019179.json<br>TC-019181 → TD-TC-019181.json<br>TC-019182 → TD-TC-019182.json<br>TC-019183 → TD-TC-019183.json<br>TC-019184 → TD-TC-019184.json<br>TC-019186 → TD-TC-019186.json<br>TC-019187 → TD-TC-019187.json<br>TC-019188 → TD-TC-019188.json<br>TC-019189 → TD-TC-019189.json<br>TC-019194 → TD-TC-019194.json<br>TC-019195 → TD-TC-019195.step1.auth-only.json, TD-TC-019195.step2.cancellation.json<br>TC-019196 → TD-TC-019196.step1.auth-only.json, TD-TC-019196.step2.completion.json<br>TC-019197 → TD-TC-019197.step1.auth-only.json, TD-TC-019197.step2.completion.json, TD-TC-019197.step3.reversal.json<br>TC-019198 → TD-TC-019198.step1.auth-only.json, TD-TC-019198.step2.completion.json, TD-TC-019198.step3.timeout-reversal.json<br>TC-019199 → TD-TC-019199.step1.auth-only.json, TD-TC-019199.step2.completion.json<br>TC-019200 → TD-TC-019200.step1.auth-only.json, TD-TC-019200.step2.completion.json<br>TC-019202 → TD-TC-019202.step1.auth-only.json, TD-TC-019202.step2.cancellation.json, TD-TC-019202.step3.totals.json<br>TC-019203 → TD-TC-019203.step1.auth-only.json, TD-TC-019203.step2.completion.json, TD-TC-019203.step3.totals.json<br>TC-019204 → TD-TC-019204.step1.auth-only.json, TD-TC-019204.step2.totals.json<br>TC-019206 → TD-TC-019206.json<br>TC-019207 → TD-TC-019207.json<br>TC-019211 → TD-TC-019211.json<br>TC-019265 → TD-TC-019265.json<br>TC-019266 → TD-TC-019266.step1.return.json, TD-TC-019266.step2.totals.json<br>TC-019291 → TD-TC-019291.json<br>TC-019292 → TD-TC-019292.step1.balance-inquiry.json, TD-TC-019292.step2.totals.json<br>TC-019311 → TD-TC-019311.json<br>TC-019312 → TD-TC-019312.step1.sv-activation.json, TD-TC-019312.step2.totals.json<br>TC-019331 → TD-TC-019331.json<br>TC-019332 → TD-TC-019332.step1.sv-deactivation.json, TD-TC-019332.step2.totals.json<br>TC-019351 → TD-TC-019351.json<br>TC-019352 → TD-TC-019352.step1.sv-balance-merge.json, TD-TC-019352.step2.totals.json<br>TC-019371 → TD-TC-019371.json<br>TC-019372 → TD-TC-019372.step1.sv-replace-card.json, TD-TC-019372.step2.totals.json<br>TC-019391 → TD-TC-019391.json<br>TC-019392 → TD-TC-019392.step1.sv-recharge.json, TD-TC-019392.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018931** (BR18_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018931.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561497442423230`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`189311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-018931.json line 27](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018931.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-018992 → TD-TC-018992.step1.auth-only.json, TD-TC-018992.step2.totals.json<br>TC-019032 → TD-TC-019032.step1.auth-only.json, TD-TC-019032.step2.totals.json<br>TC-019068 → TD-TC-019068.step1.auth-only.json, TD-TC-019068.step2.totals.json<br>TC-019106 → TD-TC-019106.step1.auth-only.json, TD-TC-019106.step2.totals.json<br>TC-019139 → TD-TC-019139.step1.auth-only.json, TD-TC-019139.step2.totals.json<br>TC-019172 → TD-TC-019172.step1.auth-only.json, TD-TC-019172.step2.totals.json<br>TC-019204 → TD-TC-019204.step1.auth-only.json, TD-TC-019204.step2.totals.json<br>TC-019238 → TD-TC-019238.step1.auth-only.json, TD-TC-019238.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018992** (BR18_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-018992.step1.auth-only.json`, `TD-TC-018992.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018992.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532382612088623`**<br>• **Card Discretionary Block Data** = **`29122018256053745610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`189921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018992.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`G7ESPUTV`**<br>• **Software Version** = **`4FWBEGIX`**<br>• **Firmware Version** = **`T7TMXXPC`**<br>• **Sequence Number** = **`189922`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-018992.step2.totals.json line 20](<../../../../30_11_11_full_run/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-018838 → TD-TC-018838.step1.purchase.json, TD-TC-018838.step2.reversal.json<br>TC-018839 → TD-TC-018839.step1.purchase.json, TD-TC-018839.step2.timeout-reversal.json<br>TC-018840 → TD-TC-018840.step1.purchase.json, TD-TC-018840.step2.timeout-reversal.json, TD-TC-018840.step3.timeout-reversal.json<br>TC-018842 → TD-TC-018842.step1.purchase.json, TD-TC-018842.step2.timeout-reversal.json<br>TC-018843 → TD-TC-018843.step1.purchase.json, TD-TC-018843.step2.timeout-reversal.json<br>TC-018844 → TD-TC-018844.step1.purchase.json, TD-TC-018844.step2.timeout-reversal.json, TD-TC-018844.step3.timeout-reversal.json, TD-TC-018844.step4.timeout-reversal.json<br>TC-018855 → TD-TC-018855.step1.purchase.json, TD-TC-018855.step2.reversal.json<br>TC-018856 → TD-TC-018856.step1.purchase.json, TD-TC-018856.step2.timeout-reversal.json<br>TC-018857 → TD-TC-018857.step1.purchase.json, TD-TC-018857.step2.timeout-reversal.json, TD-TC-018857.step3.timeout-reversal.json<br>TC-018859 → TD-TC-018859.step1.purchase.json, TD-TC-018859.step2.timeout-reversal.json<br>TC-018860 → TD-TC-018860.step1.purchase.json, TD-TC-018860.step2.timeout-reversal.json<br>TC-018861 → TD-TC-018861.step1.purchase.json, TD-TC-018861.step2.timeout-reversal.json, TD-TC-018861.step3.timeout-reversal.json, TD-TC-018861.step4.timeout-reversal.json<br>TC-018862 → TD-TC-018862.step1.purchase.json, TD-TC-018862.step2.reversal.json, TD-TC-018862.step3.totals.json<br>TC-018866 → TD-TC-018866.step1.purchase.json, TD-TC-018866.step2.reversal.json<br>TC-018873 → TD-TC-018873.step1.purchase.json, TD-TC-018873.step2.reversal.json<br>TC-018874 → TD-TC-018874.step1.purchase.json, TD-TC-018874.step2.timeout-reversal.json<br>TC-018875 → TD-TC-018875.step1.purchase.json, TD-TC-018875.step2.timeout-reversal.json, TD-TC-018875.step3.timeout-reversal.json<br>TC-018877 → TD-TC-018877.step1.purchase.json, TD-TC-018877.step2.timeout-reversal.json<br>TC-018878 → TD-TC-018878.step1.purchase.json, TD-TC-018878.step2.timeout-reversal.json<br>TC-018879 → TD-TC-018879.step1.purchase.json, TD-TC-018879.step2.timeout-reversal.json, TD-TC-018879.step3.timeout-reversal.json, TD-TC-018879.step4.timeout-reversal.json<br>TC-018880 → TD-TC-018880.step1.purchase.json, TD-TC-018880.step2.reversal.json, TD-TC-018880.step3.totals.json<br>TC-018889 → TD-TC-018889.step1.purchase.json, TD-TC-018889.step2.reversal.json<br>TC-018890 → TD-TC-018890.step1.purchase.json, TD-TC-018890.step2.timeout-reversal.json<br>TC-018891 → TD-TC-018891.step1.purchase.json, TD-TC-018891.step2.timeout-reversal.json, TD-TC-018891.step3.timeout-reversal.json<br>TC-018893 → TD-TC-018893.step1.purchase.json, TD-TC-018893.step2.timeout-reversal.json<br>TC-018894 → TD-TC-018894.step1.purchase.json, TD-TC-018894.step2.timeout-reversal.json<br>TC-018895 → TD-TC-018895.step1.purchase.json, TD-TC-018895.step2.timeout-reversal.json, TD-TC-018895.step3.timeout-reversal.json, TD-TC-018895.step4.timeout-reversal.json<br>TC-018896 → TD-TC-018896.step1.purchase.json, TD-TC-018896.step2.reversal.json, TD-TC-018896.step3.totals.json<br>TC-018905 → TD-TC-018905.step1.purchase.json, TD-TC-018905.step2.reversal.json<br>TC-018906 → TD-TC-018906.step1.purchase.json, TD-TC-018906.step2.timeout-reversal.json<br>TC-018907 → TD-TC-018907.step1.purchase.json, TD-TC-018907.step2.timeout-reversal.json, TD-TC-018907.step3.timeout-reversal.json<br>TC-018909 → TD-TC-018909.step1.purchase.json, TD-TC-018909.step2.timeout-reversal.json<br>TC-018910 → TD-TC-018910.step1.purchase.json, TD-TC-018910.step2.timeout-reversal.json<br>TC-018911 → TD-TC-018911.step1.purchase.json, TD-TC-018911.step2.timeout-reversal.json, TD-TC-018911.step3.timeout-reversal.json, TD-TC-018911.step4.timeout-reversal.json<br>TC-018912 → TD-TC-018912.step1.purchase.json, TD-TC-018912.step2.reversal.json, TD-TC-018912.step3.totals.json<br>TC-018921 → TD-TC-018921.step1.purchase.json, TD-TC-018921.step2.reversal.json<br>TC-018922 → TD-TC-018922.step1.purchase.json, TD-TC-018922.step2.timeout-reversal.json<br>TC-018923 → TD-TC-018923.step1.purchase.json, TD-TC-018923.step2.timeout-reversal.json, TD-TC-018923.step3.timeout-reversal.json<br>TC-018925 → TD-TC-018925.step1.purchase.json, TD-TC-018925.step2.timeout-reversal.json<br>TC-018926 → TD-TC-018926.step1.purchase.json, TD-TC-018926.step2.timeout-reversal.json<br>TC-018927 → TD-TC-018927.step1.purchase.json, TD-TC-018927.step2.timeout-reversal.json, TD-TC-018927.step3.timeout-reversal.json, TD-TC-018927.step4.timeout-reversal.json<br>TC-018928 → TD-TC-018928.step1.purchase.json, TD-TC-018928.step2.reversal.json, TD-TC-018928.step3.totals.json<br>TC-018937 → TD-TC-018937.step1.purchase.json, TD-TC-018937.step2.reversal.json<br>TC-018938 → TD-TC-018938.step1.purchase.json, TD-TC-018938.step2.timeout-reversal.json<br>TC-018939 → TD-TC-018939.step1.purchase.json, TD-TC-018939.step2.timeout-reversal.json, TD-TC-018939.step3.timeout-reversal.json<br>TC-018941 → TD-TC-018941.step1.purchase.json, TD-TC-018941.step2.timeout-reversal.json<br>TC-018942 → TD-TC-018942.step1.purchase.json, TD-TC-018942.step2.timeout-reversal.json<br>TC-018943 → TD-TC-018943.step1.purchase.json, TD-TC-018943.step2.timeout-reversal.json, TD-TC-018943.step3.timeout-reversal.json, TD-TC-018943.step4.timeout-reversal.json<br>TC-018944 → TD-TC-018944.step1.purchase.json, TD-TC-018944.step2.reversal.json, TD-TC-018944.step3.totals.json<br>TC-018953 → TD-TC-018953.step1.purchase.json, TD-TC-018953.step2.reversal.json<br>TC-018954 → TD-TC-018954.step1.purchase.json, TD-TC-018954.step2.timeout-reversal.json<br>TC-018955 → TD-TC-018955.step1.purchase.json, TD-TC-018955.step2.timeout-reversal.json, TD-TC-018955.step3.timeout-reversal.json<br>TC-018957 → TD-TC-018957.step1.purchase.json, TD-TC-018957.step2.timeout-reversal.json<br>TC-018958 → TD-TC-018958.step1.purchase.json, TD-TC-018958.step2.timeout-reversal.json<br>TC-018959 → TD-TC-018959.step1.purchase.json, TD-TC-018959.step2.timeout-reversal.json, TD-TC-018959.step3.timeout-reversal.json, TD-TC-018959.step4.timeout-reversal.json<br>TC-018960 → TD-TC-018960.step1.purchase.json, TD-TC-018960.step2.reversal.json, TD-TC-018960.step3.totals.json<br>TC-018981 → TD-TC-018981.step1.auth-only.json, TD-TC-018981.step2.cancellation.json<br>TC-018983 → TD-TC-018983.step1.auth-only.json, TD-TC-018983.step2.completion.json, TD-TC-018983.step3.reversal.json<br>TC-018984 → TD-TC-018984.step1.auth-only.json, TD-TC-018984.step2.completion.json, TD-TC-018984.step3.timeout-reversal.json<br>TC-018989 → TD-TC-018989.step1.auth-only.json, TD-TC-018989.step2.cancellation.json, TD-TC-018989.step3.cancellation.json<br>TC-018990 → TD-TC-018990.step1.auth-only.json, TD-TC-018990.step2.cancellation.json, TD-TC-018990.step3.totals.json<br>TC-019021 → TD-TC-019021.step1.auth-only.json, TD-TC-019021.step2.cancellation.json<br>TC-019023 → TD-TC-019023.step1.auth-only.json, TD-TC-019023.step2.completion.json, TD-TC-019023.step3.reversal.json<br>TC-019024 → TD-TC-019024.step1.auth-only.json, TD-TC-019024.step2.completion.json, TD-TC-019024.step3.timeout-reversal.json<br>TC-019029 → TD-TC-019029.step1.auth-only.json, TD-TC-019029.step2.cancellation.json, TD-TC-019029.step3.cancellation.json<br>TC-019030 → TD-TC-019030.step1.auth-only.json, TD-TC-019030.step2.cancellation.json, TD-TC-019030.step3.totals.json<br>TC-019040 → TD-TC-019040.step1.auth-only.json, TD-TC-019040.step2.cancellation.json<br>TC-019059 → TD-TC-019059.step1.auth-only.json, TD-TC-019059.step2.cancellation.json<br>TC-019061 → TD-TC-019061.step1.auth-only.json, TD-TC-019061.step2.completion.json, TD-TC-019061.step3.reversal.json<br>TC-019062 → TD-TC-019062.step1.auth-only.json, TD-TC-019062.step2.completion.json, TD-TC-019062.step3.timeout-reversal.json<br>TC-019065 → TD-TC-019065.step1.auth-only.json, TD-TC-019065.step2.cancellation.json, TD-TC-019065.step3.cancellation.json<br>TC-019066 → TD-TC-019066.step1.auth-only.json, TD-TC-019066.step2.cancellation.json, TD-TC-019066.step3.totals.json<br>TC-019079 → TD-TC-019079.json<br>TC-019097 → TD-TC-019097.step1.auth-only.json, TD-TC-019097.step2.cancellation.json<br>TC-019099 → TD-TC-019099.step1.auth-only.json, TD-TC-019099.step2.completion.json, TD-TC-019099.step3.reversal.json<br>TC-019100 → TD-TC-019100.step1.auth-only.json, TD-TC-019100.step2.completion.json, TD-TC-019100.step3.timeout-reversal.json<br>TC-019103 → TD-TC-019103.step1.auth-only.json, TD-TC-019103.step2.cancellation.json, TD-TC-019103.step3.cancellation.json<br>TC-019104 → TD-TC-019104.step1.auth-only.json, TD-TC-019104.step2.cancellation.json, TD-TC-019104.step3.totals.json<br>TC-019130 → TD-TC-019130.step1.auth-only.json, TD-TC-019130.step2.cancellation.json<br>TC-019132 → TD-TC-019132.step1.auth-only.json, TD-TC-019132.step2.completion.json, TD-TC-019132.step3.reversal.json<br>TC-019133 → TD-TC-019133.step1.auth-only.json, TD-TC-019133.step2.completion.json, TD-TC-019133.step3.timeout-reversal.json<br>TC-019136 → TD-TC-019136.step1.auth-only.json, TD-TC-019136.step2.cancellation.json, TD-TC-019136.step3.cancellation.json<br>TC-019137 → TD-TC-019137.step1.auth-only.json, TD-TC-019137.step2.cancellation.json, TD-TC-019137.step3.totals.json<br>TC-019163 → TD-TC-019163.step1.auth-only.json, TD-TC-019163.step2.cancellation.json<br>TC-019165 → TD-TC-019165.step1.auth-only.json, TD-TC-019165.step2.completion.json, TD-TC-019165.step3.reversal.json<br>TC-019166 → TD-TC-019166.step1.auth-only.json, TD-TC-019166.step2.completion.json, TD-TC-019166.step3.timeout-reversal.json<br>TC-019169 → TD-TC-019169.step1.auth-only.json, TD-TC-019169.step2.cancellation.json, TD-TC-019169.step3.cancellation.json<br>TC-019170 → TD-TC-019170.step1.auth-only.json, TD-TC-019170.step2.cancellation.json, TD-TC-019170.step3.totals.json<br>TC-019195 → TD-TC-019195.step1.auth-only.json, TD-TC-019195.step2.cancellation.json<br>TC-019197 → TD-TC-019197.step1.auth-only.json, TD-TC-019197.step2.completion.json, TD-TC-019197.step3.reversal.json<br>TC-019198 → TD-TC-019198.step1.auth-only.json, TD-TC-019198.step2.completion.json, TD-TC-019198.step3.timeout-reversal.json<br>TC-019201 → TD-TC-019201.step1.auth-only.json, TD-TC-019201.step2.cancellation.json, TD-TC-019201.step3.cancellation.json<br>TC-019202 → TD-TC-019202.step1.auth-only.json, TD-TC-019202.step2.cancellation.json, TD-TC-019202.step3.totals.json<br>TC-019229 → TD-TC-019229.step1.auth-only.json, TD-TC-019229.step2.cancellation.json<br>TC-019231 → TD-TC-019231.step1.auth-only.json, TD-TC-019231.step2.completion.json, TD-TC-019231.step3.reversal.json<br>TC-019232 → TD-TC-019232.step1.auth-only.json, TD-TC-019232.step2.completion.json, TD-TC-019232.step3.timeout-reversal.json<br>TC-019235 → TD-TC-019235.step1.auth-only.json, TD-TC-019235.step2.cancellation.json, TD-TC-019235.step3.cancellation.json<br>TC-019236 → TD-TC-019236.step1.auth-only.json, TD-TC-019236.step2.cancellation.json, TD-TC-019236.step3.totals.json<br>TC-019245 → TD-TC-019245.json<br>TC-019246 → TD-TC-019246.step1.return.json, TD-TC-019246.step2.totals.json<br>TC-019247 → TD-TC-019247.json<br>TC-019249 → TD-TC-019249.json<br>TC-019250 → TD-TC-019250.step1.return.json, TD-TC-019250.step2.totals.json<br>TC-019251 → TD-TC-019251.json<br>TC-019253 → TD-TC-019253.json<br>TC-019254 → TD-TC-019254.step1.return.json, TD-TC-019254.step2.totals.json<br>TC-019256 → TD-TC-019256.json<br>TC-019257 → TD-TC-019257.step1.return.json, TD-TC-019257.step2.totals.json<br>TC-019259 → TD-TC-019259.json<br>TC-019260 → TD-TC-019260.step1.return.json, TD-TC-019260.step2.totals.json<br>TC-019262 → TD-TC-019262.json<br>TC-019263 → TD-TC-019263.step1.return.json, TD-TC-019263.step2.totals.json<br>TC-019265 → TD-TC-019265.json<br>TC-019266 → TD-TC-019266.step1.return.json, TD-TC-019266.step2.totals.json<br>TC-019268 → TD-TC-019268.json<br>TC-019269 → TD-TC-019269.step1.return.json, TD-TC-019269.step2.totals.json<br>TC-019271 → TD-TC-019271.json<br>TC-019272 → TD-TC-019272.step1.balance-inquiry.json, TD-TC-019272.step2.totals.json<br>TC-019273 → TD-TC-019273.json<br>TC-019275 → TD-TC-019275.json<br>TC-019276 → TD-TC-019276.step1.balance-inquiry.json, TD-TC-019276.step2.totals.json<br>TC-019277 → TD-TC-019277.json<br>TC-019279 → TD-TC-019279.json<br>TC-019280 → TD-TC-019280.step1.balance-inquiry.json, TD-TC-019280.step2.totals.json<br>TC-019282 → TD-TC-019282.json<br>TC-019283 → TD-TC-019283.step1.balance-inquiry.json, TD-TC-019283.step2.totals.json<br>TC-019285 → TD-TC-019285.json<br>TC-019286 → TD-TC-019286.step1.balance-inquiry.json, TD-TC-019286.step2.totals.json<br>TC-019288 → TD-TC-019288.json<br>TC-019289 → TD-TC-019289.step1.balance-inquiry.json, TD-TC-019289.step2.totals.json<br>TC-019291 → TD-TC-019291.json<br>TC-019292 → TD-TC-019292.step1.balance-inquiry.json, TD-TC-019292.step2.totals.json<br>TC-019294 → TD-TC-019294.json<br>TC-019295 → TD-TC-019295.step1.balance-inquiry.json, TD-TC-019295.step2.totals.json<br>TC-019297 → TD-TC-019297.json<br>TC-019298 → TD-TC-019298.step1.sv-activation.json, TD-TC-019298.step2.totals.json<br>TC-019302 → TD-TC-019302.json<br>TC-019303 → TD-TC-019303.step1.sv-activation.json, TD-TC-019303.step2.totals.json<br>TC-019305 → TD-TC-019305.json<br>TC-019306 → TD-TC-019306.step1.sv-activation.json, TD-TC-019306.step2.totals.json<br>TC-019308 → TD-TC-019308.json<br>TC-019309 → TD-TC-019309.step1.sv-activation.json, TD-TC-019309.step2.totals.json<br>TC-019311 → TD-TC-019311.json<br>TC-019312 → TD-TC-019312.step1.sv-activation.json, TD-TC-019312.step2.totals.json<br>TC-019314 → TD-TC-019314.json<br>TC-019315 → TD-TC-019315.step1.sv-activation.json, TD-TC-019315.step2.totals.json<br>TC-019317 → TD-TC-019317.json<br>TC-019318 → TD-TC-019318.step1.sv-deactivation.json, TD-TC-019318.step2.totals.json<br>TC-019322 → TD-TC-019322.json<br>TC-019323 → TD-TC-019323.step1.sv-deactivation.json, TD-TC-019323.step2.totals.json<br>TC-019325 → TD-TC-019325.json<br>TC-019326 → TD-TC-019326.step1.sv-deactivation.json, TD-TC-019326.step2.totals.json<br>TC-019328 → TD-TC-019328.json<br>TC-019329 → TD-TC-019329.step1.sv-deactivation.json, TD-TC-019329.step2.totals.json<br>TC-019331 → TD-TC-019331.json<br>TC-019332 → TD-TC-019332.step1.sv-deactivation.json, TD-TC-019332.step2.totals.json<br>TC-019334 → TD-TC-019334.json<br>TC-019335 → TD-TC-019335.step1.sv-deactivation.json, TD-TC-019335.step2.totals.json<br>TC-019337 → TD-TC-019337.json<br>TC-019338 → TD-TC-019338.step1.sv-balance-merge.json, TD-TC-019338.step2.totals.json<br>TC-019342 → TD-TC-019342.json<br>TC-019343 → TD-TC-019343.step1.sv-balance-merge.json, TD-TC-019343.step2.totals.json<br>TC-019345 → TD-TC-019345.json<br>TC-019346 → TD-TC-019346.step1.sv-balance-merge.json, TD-TC-019346.step2.totals.json<br>TC-019348 → TD-TC-019348.json<br>TC-019349 → TD-TC-019349.step1.sv-balance-merge.json, TD-TC-019349.step2.totals.json<br>TC-019351 → TD-TC-019351.json<br>TC-019352 → TD-TC-019352.step1.sv-balance-merge.json, TD-TC-019352.step2.totals.json<br>TC-019354 → TD-TC-019354.json<br>TC-019355 → TD-TC-019355.step1.sv-balance-merge.json, TD-TC-019355.step2.totals.json<br>TC-019357 → TD-TC-019357.json<br>TC-019358 → TD-TC-019358.step1.sv-replace-card.json, TD-TC-019358.step2.totals.json<br>TC-019362 → TD-TC-019362.json<br>TC-019363 → TD-TC-019363.step1.sv-replace-card.json, TD-TC-019363.step2.totals.json<br>TC-019365 → TD-TC-019365.json<br>TC-019366 → TD-TC-019366.step1.sv-replace-card.json, TD-TC-019366.step2.totals.json<br>TC-019368 → TD-TC-019368.json<br>TC-019369 → TD-TC-019369.step1.sv-replace-card.json, TD-TC-019369.step2.totals.json<br>TC-019371 → TD-TC-019371.json<br>TC-019372 → TD-TC-019372.step1.sv-replace-card.json, TD-TC-019372.step2.totals.json<br>TC-019374 → TD-TC-019374.json<br>TC-019375 → TD-TC-019375.step1.sv-replace-card.json, TD-TC-019375.step2.totals.json<br>TC-019377 → TD-TC-019377.json<br>TC-019378 → TD-TC-019378.step1.sv-recharge.json, TD-TC-019378.step2.totals.json<br>TC-019382 → TD-TC-019382.json<br>TC-019383 → TD-TC-019383.step1.sv-recharge.json, TD-TC-019383.step2.totals.json<br>TC-019385 → TD-TC-019385.json<br>TC-019386 → TD-TC-019386.step1.sv-recharge.json, TD-TC-019386.step2.totals.json<br>TC-019388 → TD-TC-019388.json<br>TC-019389 → TD-TC-019389.step1.sv-recharge.json, TD-TC-019389.step2.totals.json<br>TC-019391 → TD-TC-019391.json<br>TC-019392 → TD-TC-019392.step1.sv-recharge.json, TD-TC-019392.step2.totals.json<br>TC-019394 → TD-TC-019394.json<br>TC-019395 → TD-TC-019395.step1.sv-recharge.json, TD-TC-019395.step2.totals.json<br>TC-019412 → TD-TC-019412.step1.purchase.json, TD-TC-019412.step2.reversal.json, TD-TC-019412.step3.reversal.json<br>TC-019414 → TD-TC-019414.step1.purchase.json, TD-TC-019414.step2.reversal.json, TD-TC-019414.step3.reversal.json<br>TC-019416 → TD-TC-019416.step1.purchase.json, TD-TC-019416.step2.reversal.json, TD-TC-019416.step3.reversal.json<br>TC-019418 → TD-TC-019418.step1.purchase.json, TD-TC-019418.step2.reversal.json, TD-TC-019418.step3.reversal.json<br>TC-019420 → TD-TC-019420.step1.purchase.json, TD-TC-019420.step2.reversal.json, TD-TC-019420.step3.reversal.json<br>TC-019422 → TD-TC-019422.step1.purchase.json, TD-TC-019422.step2.reversal.json, TD-TC-019422.step3.reversal.json<br>TC-019424 → TD-TC-019424.step1.purchase.json, TD-TC-019424.step2.reversal.json, TD-TC-019424.step3.reversal.json<br>TC-019441 → TD-TC-019441.json<br>TC-019442 → TD-TC-019442.json<br>TC-019443 → TD-TC-019443.json<br>TC-019444 → TD-TC-019444.json<br>TC-019445 → TD-TC-019445.json<br>TC-019446 → TD-TC-019446.json<br>TC-019447 → TD-TC-019447.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-018845.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018838** (BR18_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-018838.step1.purchase.json`, `TD-TC-018838.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018838.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533103822087893`**<br>• **Card Discretionary Block Data** = **`29062010192966362410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018838.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5533103822087893`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188381`**<br>• **Approval Number** = **`KPVEAW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/safeway_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-018964 → TD-TC-018964.json<br>TC-018970 → TD-TC-018970.json<br>TC-018971 → TD-TC-018971.json<br>TC-018979 → TD-TC-018979.json<br>TC-019003 → TD-TC-019003.json<br>TC-019009 → TD-TC-019009.json<br>TC-019010 → TD-TC-019010.json<br>TC-019018 → TD-TC-019018.json<br>TC-019042 → TD-TC-019042.json<br>TC-019049 → TD-TC-019049.json<br>TC-019057 → TD-TC-019057.json<br>TC-019080 → TD-TC-019080.json<br>TC-019087 → TD-TC-019087.json<br>TC-019095 → TD-TC-019095.json<br>TC-019113 → TD-TC-019113.json<br>TC-019120 → TD-TC-019120.json<br>TC-019128 → TD-TC-019128.json<br>TC-019146 → TD-TC-019146.json<br>TC-019153 → TD-TC-019153.json<br>TC-019161 → TD-TC-019161.json<br>TC-019179 → TD-TC-019179.json<br>TC-019186 → TD-TC-019186.json<br>TC-019194 → TD-TC-019194.json<br>TC-019212 → TD-TC-019212.json<br>TC-019219 → TD-TC-019219.json<br>TC-019227 → TD-TC-019227.json<br>TC-019455 → TD-TC-019455.json<br>TC-019456 → TD-TC-019456.json<br>TC-019457 → TD-TC-019457.json<br>TC-019458 → TD-TC-019458.json<br>TC-019459 → TD-TC-019459.json<br>TC-019460 → TD-TC-019460.json<br>TC-019462 → TD-TC-019462.json<br>TC-019463 → TD-TC-019463.json<br>TC-019466 → TD-TC-019466.json<br>TC-019467 → TD-TC-019467.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018964** (BR18_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-018964.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532919856477911`**<br>• **Card Discretionary Block Data** = **`28092017944861098410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`189641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/safeway_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-019465 → TD-TC-019465.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019465** (BR18_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-019465.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567036081086926`**<br>• **Card Discretionary Block Data** = **`30112013699417648810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194651`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/safeway_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-018931`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A3 (30-11): opened TD-TC-018931, TD-TC-018932, TD-TC-018933 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6847a7d2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018931** (BR18_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018931.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-018931/932/933 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): opened TD-TC-018931, TD-TC-018932, TD-TC-018933 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-018931`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A4 (30-11): opened TD-TC-018931, TD-TC-018932, TD-TC-018933 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e5f23be4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018931** (BR18_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018931.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-018931/932/933 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-018931, TD-TC-018932, TD-TC-018933 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-018833`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-018833 steps 1-2 and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether Safeway Stored Value is card type 078 (Phone) or 079 is not stated by the test data or rules<br><br>**Action:** validator expects card type 020 Credit<br><br>**Recorded review:** `de711dab`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018833** (BR18_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018833.step1.purchase.json`, `TD-TC-018833.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-018833 steps 1-2 and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether Safeway Stored Value is card type 078 (Phone) or 079 is not stated by the test data or rules ⚠️<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-018832`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-018832.json and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether Safeway Stored Value is 078 or 079 is not decided by the test data or rules<br><br>**Action:** validator expects card type 020 Credit<br><br>**Recorded review:** `b38aad18`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018832** (BR18_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018832.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-018832.json and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether Safeway Stored Value is 078 or 079 is not decided by the test data or rules ⚠️<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-018845`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-018845 (test_cases.jsonl line 14) and its three legs: the reversal step has no stated Response Code; choosing one needs a host setup or reference run (precedent C-04)<br><br>**Action:** one expected Response Code per step<br><br>**Recorded review:** `ed123cbc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018845** (BR18_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018845.step1.purchase.json`, `TD-TC-018845.step2.reversal.json`, `TD-TC-018845.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response step 2`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG); TC-level acceptable codes 5, 6, B, D, N, W for the totals` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-018845 (test_cases.jsonl line 14) and its three legs: the reversal step has no stated Response Code; choosing one needs a host setup or reference run (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-018931`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-018931.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `093c1462`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018931** (BR18_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018931.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1027` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-018931.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-018977`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TD-TC-018977 steps 1-2: step 1 EMV Auth Only (TT 3, Table 005 = 051), step 2 completion has no Segment 130; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `3642fd38`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018977** (BR18_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018977.step1.auth-only.json`, `TD-TC-018977.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-018977 steps 1-2: step 1 EMV Auth Only (TT 3, Table 005 = 051), step 2 completion has no Segment 130; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-018991`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-018991 steps 1-3; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `2dbb426b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018991** (BR18_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-018991.step1.auth-only.json`, `TD-TC-018991.step2.completion.json`, `TD-TC-018991.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only CC bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-018991 steps 1-3; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-019246`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-019246 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `2e9b95aa`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019246** (BR18_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-019246.step1.return.json`, `TD-TC-019246.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-019246 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-018834 → TD-TC-018834.step1.purchase.json, TD-TC-018834.step2.reversal.json<br>TC-018836 → TD-TC-018836.step1.purchase.json, TD-TC-018836.step2.timeout-reversal.json<br>TC-018851 → TD-TC-018851.step1.purchase.json, TD-TC-018851.step2.reversal.json<br>TC-018853 → TD-TC-018853.step1.purchase.json, TD-TC-018853.step2.timeout-reversal.json<br>TC-018869 → TD-TC-018869.step1.purchase.json, TD-TC-018869.step2.reversal.json<br>TC-018871 → TD-TC-018871.step1.purchase.json, TD-TC-018871.step2.timeout-reversal.json<br>TC-018885 → TD-TC-018885.step1.purchase.json, TD-TC-018885.step2.reversal.json<br>TC-018887 → TD-TC-018887.step1.purchase.json, TD-TC-018887.step2.timeout-reversal.json<br>TC-018901 → TD-TC-018901.step1.purchase.json, TD-TC-018901.step2.reversal.json<br>TC-018903 → TD-TC-018903.step1.purchase.json, TD-TC-018903.step2.timeout-reversal.json<br>TC-018917 → TD-TC-018917.step1.purchase.json, TD-TC-018917.step2.reversal.json<br>TC-018919 → TD-TC-018919.step1.purchase.json, TD-TC-018919.step2.timeout-reversal.json<br>TC-018933 → TD-TC-018933.step1.purchase.json, TD-TC-018933.step2.reversal.json<br>TC-018935 → TD-TC-018935.step1.purchase.json, TD-TC-018935.step2.timeout-reversal.json<br>TC-018949 → TD-TC-018949.step1.purchase.json, TD-TC-018949.step2.reversal.json<br>TC-018951 → TD-TC-018951.step1.purchase.json, TD-TC-018951.step2.timeout-reversal.json<br>TC-018976 → TD-TC-018976.step1.auth-only.json, TD-TC-018976.step2.cancellation.json<br>TC-018978 → TD-TC-018978.step1.auth-only.json, TD-TC-018978.step2.completion.json<br>TC-019015 → TD-TC-019015.step1.auth-only.json, TD-TC-019015.step2.cancellation.json<br>TC-019017 → TD-TC-019017.step1.auth-only.json, TD-TC-019017.step2.completion.json<br>TC-019054 → TD-TC-019054.step1.auth-only.json, TD-TC-019054.step2.cancellation.json<br>TC-019056 → TD-TC-019056.step1.auth-only.json, TD-TC-019056.step2.completion.json<br>TC-019092 → TD-TC-019092.step1.auth-only.json, TD-TC-019092.step2.cancellation.json<br>TC-019094 → TD-TC-019094.step1.auth-only.json, TD-TC-019094.step2.completion.json<br>TC-019125 → TD-TC-019125.step1.auth-only.json, TD-TC-019125.step2.cancellation.json<br>TC-019127 → TD-TC-019127.step1.auth-only.json, TD-TC-019127.step2.completion.json<br>TC-019158 → TD-TC-019158.step1.auth-only.json, TD-TC-019158.step2.cancellation.json<br>TC-019160 → TD-TC-019160.step1.auth-only.json, TD-TC-019160.step2.completion.json<br>TC-019191 → TD-TC-019191.step1.auth-only.json, TD-TC-019191.step2.cancellation.json<br>TC-019193 → TD-TC-019193.step1.auth-only.json, TD-TC-019193.step2.completion.json<br>TC-019224 → TD-TC-019224.step1.auth-only.json, TD-TC-019224.step2.cancellation.json<br>TC-019226 → TD-TC-019226.step1.auth-only.json, TD-TC-019226.step2.completion.json<br>TC-019458 → TD-TC-019458.json<br>TC-019464 → TD-TC-019464.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018834** (BR18_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018834.step1.purchase.json`, `TD-TC-018834.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-018834.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-019078`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-019078.json and spec p.126 (10.7.3): the SVC supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator: premise not in ATL105<br><br>**Recorded review:** `a1896403`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019078** (BR18_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-019078.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C078 (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Safeway Stored Value card type 078, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-019078.json and spec p.126 (10.7.3): the SVC supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: premise not in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-019457`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-019457.json: the negative test (N-C1, violated Terminal Identifier) deliberately omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is Terminal Identifier omission<br><br>**Recorded review:** `51004304`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/safeway_stored_value/Safeway_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019457** (BR18_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-019457.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-019457.json: the negative test (N-C1, violated Terminal Identifier) deliberately omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is Terminal Identifier omission

</td>
</tr>
</tbody>
</table>
