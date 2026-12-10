# Run Set 30-11-2026: Defect Sheet (Nevada EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/nevada_ebt/test_cases/test_cases.jsonl>) (372 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/nevada_ebt/test_data>) (593 files)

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

**Main:** `atl105-full-generated-bcd07554b4`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `nevada_ebt:main:20261130-222457-1e27a5` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 369 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Nevada_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md>) · easy-read: [Nevada_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md>)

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

1-7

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

8-11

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

12-23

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

24-27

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

§ Main: all 11 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-11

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

12-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

24-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `nevada_ebt@20261130-222457-1e27a5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**32 TCs** (Main)<br>TC-044813 → TD-TC-044813.step1.purchase.json, TD-TC-044813.step2.reversal.json<br>TC-044814 → TD-TC-044814.step1.purchase.json, TD-TC-044814.step2.reversal.json<br>TC-044818 → TD-TC-044818.step1.purchase.json, TD-TC-044818.step2.reversal.json<br>TC-044819 → TD-TC-044819.step1.purchase.json, TD-TC-044819.step2.reversal.json, TD-TC-044819.step3.totals.json<br>TC-044837 → TD-TC-044837.step1.purchase.json, TD-TC-044837.step2.reversal.json<br>TC-044838 → TD-TC-044838.step1.purchase.json, TD-TC-044838.step2.reversal.json<br>TC-044842 → TD-TC-044842.step1.purchase.json, TD-TC-044842.step2.reversal.json<br>TC-044843 → TD-TC-044843.step1.purchase.json, TD-TC-044843.step2.reversal.json, TD-TC-044843.step3.totals.json<br>TC-044861 → TD-TC-044861.step1.purchase.json, TD-TC-044861.step2.reversal.json<br>TC-044862 → TD-TC-044862.step1.purchase.json, TD-TC-044862.step2.reversal.json<br>TC-044865 → TD-TC-044865.step1.purchase.json, TD-TC-044865.step2.reversal.json<br>TC-044866 → TD-TC-044866.step1.purchase.json, TD-TC-044866.step2.reversal.json, TD-TC-044866.step3.totals.json<br>TC-044971 → TD-TC-044971.step1.auth-only.json, TD-TC-044971.step2.cancellation.json<br>TC-044972 → TD-TC-044972.step1.auth-only.json, TD-TC-044972.step2.cancellation.json<br>TC-044975 → TD-TC-044975.step1.auth-only.json, TD-TC-044975.step2.cancellation.json<br>TC-044977 → TD-TC-044977.step1.auth-only.json, TD-TC-044977.step2.completion.json, TD-TC-044977.step3.reversal.json<br>TC-044980 → TD-TC-044980.step1.auth-only.json, TD-TC-044980.step2.cancellation.json, TD-TC-044980.step3.cancellation.json<br>TC-044981 → TD-TC-044981.step1.auth-only.json, TD-TC-044981.step2.cancellation.json, TD-TC-044981.step3.totals.json<br>TC-044987 → TD-TC-044987.step1.auth-only.json, TD-TC-044987.step2.cancellation.json<br>TC-044988 → TD-TC-044988.step1.auth-only.json, TD-TC-044988.step2.cancellation.json<br>TC-044991 → TD-TC-044991.step1.auth-only.json, TD-TC-044991.step2.cancellation.json<br>TC-044993 → TD-TC-044993.step1.auth-only.json, TD-TC-044993.step2.completion.json, TD-TC-044993.step3.reversal.json<br>TC-044996 → TD-TC-044996.step1.auth-only.json, TD-TC-044996.step2.cancellation.json, TD-TC-044996.step3.cancellation.json<br>TC-044997 → TD-TC-044997.step1.auth-only.json, TD-TC-044997.step2.cancellation.json, TD-TC-044997.step3.totals.json<br>TC-045003 → TD-TC-045003.step1.auth-only.json, TD-TC-045003.step2.cancellation.json<br>TC-045004 → TD-TC-045004.step1.auth-only.json, TD-TC-045004.step2.cancellation.json<br>TC-045007 → TD-TC-045007.step1.auth-only.json, TD-TC-045007.step2.cancellation.json<br>TC-045009 → TD-TC-045009.step1.auth-only.json, TD-TC-045009.step2.completion.json, TD-TC-045009.step3.reversal.json<br>TC-045012 → TD-TC-045012.step1.auth-only.json, TD-TC-045012.step2.cancellation.json, TD-TC-045012.step3.cancellation.json<br>TC-045013 → TD-TC-045013.step1.auth-only.json, TD-TC-045013.step2.cancellation.json, TD-TC-045013.step3.totals.json<br>TC-045085 → TD-TC-045085.step1.purchase.json, TD-TC-045085.step2.reversal.json, TD-TC-045085.step3.reversal.json<br>TC-045087 → TD-TC-045087.step1.purchase.json, TD-TC-045087.step2.reversal.json, TD-TC-045087.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-044813.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3010 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044813** (BR80_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044813.step1.purchase.json`, `TD-TC-044813.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044813.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533458793203808`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Encrypted PIN Block Data** = **`CBD3C99E88C7D59C7D1561A82C6EDCF88473`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`448131`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044813.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533458793203808`**<br>• **Card Discretionary Block Data** = **`1030`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`F5GH7A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-044813.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `1030` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3010` - the expiry as YYMM (the original's MMYY `1030` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3010 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-044813.step2.reversal.json line 15](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044813.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-044912 → TD-TC-044912.step1.auth-only.json, TD-TC-044912.step2.completion.json, TD-TC-044912.step3.totals.json<br>TC-044913 → TD-TC-044913.step1.auth-only.json, TD-TC-044913.step2.totals.json<br>TC-044931 → TD-TC-044931.step1.auth-only.json, TD-TC-044931.step2.completion.json, TD-TC-044931.step3.totals.json<br>TC-044932 → TD-TC-044932.step1.auth-only.json, TD-TC-044932.step2.totals.json<br>TC-044950 → TD-TC-044950.step1.auth-only.json, TD-TC-044950.step2.completion.json, TD-TC-044950.step3.totals.json<br>TC-044951 → TD-TC-044951.step1.auth-only.json, TD-TC-044951.step2.totals.json<br>TC-044966 → TD-TC-044966.step1.auth-only.json, TD-TC-044966.step2.completion.json, TD-TC-044966.step3.totals.json<br>TC-044967 → TD-TC-044967.step1.auth-only.json, TD-TC-044967.step2.totals.json<br>TC-044982 → TD-TC-044982.step1.auth-only.json, TD-TC-044982.step2.completion.json, TD-TC-044982.step3.totals.json<br>TC-044983 → TD-TC-044983.step1.auth-only.json, TD-TC-044983.step2.totals.json<br>TC-044998 → TD-TC-044998.step1.auth-only.json, TD-TC-044998.step2.completion.json, TD-TC-044998.step3.totals.json<br>TC-044999 → TD-TC-044999.step1.auth-only.json, TD-TC-044999.step2.totals.json<br>TC-045014 → TD-TC-045014.step1.auth-only.json, TD-TC-045014.step2.completion.json, TD-TC-045014.step3.totals.json<br>TC-045015 → TD-TC-045015.step1.auth-only.json, TD-TC-045015.step2.totals.json<br>TC-045030 → TD-TC-045030.step1.auth-only.json, TD-TC-045030.step2.completion.json, TD-TC-045030.step3.totals.json<br>TC-045031 → TD-TC-045031.step1.auth-only.json, TD-TC-045031.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** EF count 00001 with amount 00001500 for the 1500 Purchase/Capture<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044912** (BR80_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044912.step1.auth-only.json`, `TD-TC-044912.step2.completion.json`, `TD-TC-044912.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044912.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `073`<br>• **Account Number** = **`5568304889145966`**<br>• **Card Discretionary Block Data** = **`30102012509282303910`**<br>• **Encrypted PIN Block Data** = **`24A0335C07EE48046FF78B329AF2C1839AF6`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`449121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-044912.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568304889145966`**<br>• **Card Discretionary Block Data** = **`3010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`449121`**<br>• **Approval Number** = **`0DT2JK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-044912.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`S1GGI7MI`**<br>• **Software Version** = **`9KY87T0D`**<br>• **Firmware Version** = **`WPK364A2`**<br>• **Sequence Number** = **`449122`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** EF count 00001 with amount 00001500 for the 1500 Purchase/Capture<br><br>**Check by hand:** step 3, [TD-TC-044912.step3.totals.json line 5](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044912.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**81 TCs** (Main)<br>TC-044704 → TD-TC-044704.step1.purchase.json, TD-TC-044704.step2.reversal.json<br>TC-044731 → TD-TC-044731.step1.purchase.json, TD-TC-044731.step2.reversal.json<br>TC-044732 → TD-TC-044732.step1.purchase.json, TD-TC-044732.step2.reversal.json<br>TC-044758 → TD-TC-044758.step1.purchase.json, TD-TC-044758.step2.reversal.json<br>TC-044759 → TD-TC-044759.step1.purchase.json, TD-TC-044759.step2.reversal.json<br>TC-044774 → TD-TC-044774.json<br>TC-044775 → TD-TC-044775.json<br>TC-044789 → TD-TC-044789.step1.purchase.json, TD-TC-044789.step2.reversal.json<br>TC-044790 → TD-TC-044790.step1.purchase.json, TD-TC-044790.step2.reversal.json<br>TC-044813 → TD-TC-044813.step1.purchase.json, TD-TC-044813.step2.reversal.json<br>TC-044814 → TD-TC-044814.step1.purchase.json, TD-TC-044814.step2.reversal.json<br>TC-044837 → TD-TC-044837.step1.purchase.json, TD-TC-044837.step2.reversal.json<br>TC-044838 → TD-TC-044838.step1.purchase.json, TD-TC-044838.step2.reversal.json<br>TC-044861 → TD-TC-044861.step1.purchase.json, TD-TC-044861.step2.reversal.json<br>TC-044862 → TD-TC-044862.step1.purchase.json, TD-TC-044862.step2.reversal.json<br>TC-044885 → TD-TC-044885.step1.purchase.json, TD-TC-044885.step2.reversal.json<br>TC-044886 → TD-TC-044886.step1.purchase.json, TD-TC-044886.step2.reversal.json<br>TC-044899 → TD-TC-044899.step1.auth-only.json, TD-TC-044899.step2.cancellation.json<br>TC-044900 → TD-TC-044900.step1.auth-only.json, TD-TC-044900.step2.cancellation.json<br>TC-044901 → TD-TC-044901.step1.auth-only.json, TD-TC-044901.step2.completion.json<br>TC-044902 → TD-TC-044902.step1.auth-only.json, TD-TC-044902.step2.completion.json<br>TC-044910 → TD-TC-044910.step1.auth-only.json, TD-TC-044910.step2.cancellation.json, TD-TC-044910.step3.cancellation.json<br>TC-044915 → TD-TC-044915.step1.auth-only.json, TD-TC-044915.step2.completion.json<br>TC-044918 → TD-TC-044918.step1.auth-only.json, TD-TC-044918.step2.cancellation.json<br>TC-044919 → TD-TC-044919.step1.auth-only.json, TD-TC-044919.step2.cancellation.json<br>TC-044920 → TD-TC-044920.step1.auth-only.json, TD-TC-044920.step2.completion.json<br>TC-044921 → TD-TC-044921.step1.auth-only.json, TD-TC-044921.step2.completion.json<br>TC-044929 → TD-TC-044929.step1.auth-only.json, TD-TC-044929.step2.cancellation.json, TD-TC-044929.step3.cancellation.json<br>TC-044934 → TD-TC-044934.step1.auth-only.json, TD-TC-044934.step2.completion.json<br>TC-044939 → TD-TC-044939.step1.auth-only.json, TD-TC-044939.step2.cancellation.json<br>TC-044940 → TD-TC-044940.step1.auth-only.json, TD-TC-044940.step2.cancellation.json<br>TC-044941 → TD-TC-044941.step1.auth-only.json, TD-TC-044941.step2.completion.json<br>TC-044942 → TD-TC-044942.step1.auth-only.json, TD-TC-044942.step2.completion.json<br>TC-044948 → TD-TC-044948.step1.auth-only.json, TD-TC-044948.step2.cancellation.json, TD-TC-044948.step3.cancellation.json<br>TC-044952 → TD-TC-044952.step1.auth-only.json, TD-TC-044952.step2.completion.json<br>TC-044955 → TD-TC-044955.step1.auth-only.json, TD-TC-044955.step2.cancellation.json<br>TC-044956 → TD-TC-044956.step1.auth-only.json, TD-TC-044956.step2.cancellation.json<br>TC-044957 → TD-TC-044957.step1.auth-only.json, TD-TC-044957.step2.completion.json<br>TC-044958 → TD-TC-044958.step1.auth-only.json, TD-TC-044958.step2.completion.json<br>TC-044964 → TD-TC-044964.step1.auth-only.json, TD-TC-044964.step2.cancellation.json, TD-TC-044964.step3.cancellation.json<br>TC-044968 → TD-TC-044968.step1.auth-only.json, TD-TC-044968.step2.completion.json<br>TC-044971 → TD-TC-044971.step1.auth-only.json, TD-TC-044971.step2.cancellation.json<br>TC-044972 → TD-TC-044972.step1.auth-only.json, TD-TC-044972.step2.cancellation.json<br>TC-044973 → TD-TC-044973.step1.auth-only.json, TD-TC-044973.step2.completion.json<br>TC-044974 → TD-TC-044974.step1.auth-only.json, TD-TC-044974.step2.completion.json<br>TC-044980 → TD-TC-044980.step1.auth-only.json, TD-TC-044980.step2.cancellation.json, TD-TC-044980.step3.cancellation.json<br>TC-044984 → TD-TC-044984.step1.auth-only.json, TD-TC-044984.step2.completion.json<br>TC-044987 → TD-TC-044987.step1.auth-only.json, TD-TC-044987.step2.cancellation.json<br>TC-044988 → TD-TC-044988.step1.auth-only.json, TD-TC-044988.step2.cancellation.json<br>TC-044989 → TD-TC-044989.step1.auth-only.json, TD-TC-044989.step2.completion.json<br>TC-044990 → TD-TC-044990.step1.auth-only.json, TD-TC-044990.step2.completion.json<br>TC-044996 → TD-TC-044996.step1.auth-only.json, TD-TC-044996.step2.cancellation.json, TD-TC-044996.step3.cancellation.json<br>TC-045000 → TD-TC-045000.step1.auth-only.json, TD-TC-045000.step2.completion.json<br>TC-045003 → TD-TC-045003.step1.auth-only.json, TD-TC-045003.step2.cancellation.json<br>TC-045004 → TD-TC-045004.step1.auth-only.json, TD-TC-045004.step2.cancellation.json<br>TC-045005 → TD-TC-045005.step1.auth-only.json, TD-TC-045005.step2.completion.json<br>TC-045006 → TD-TC-045006.step1.auth-only.json, TD-TC-045006.step2.completion.json<br>TC-045012 → TD-TC-045012.step1.auth-only.json, TD-TC-045012.step2.cancellation.json, TD-TC-045012.step3.cancellation.json<br>TC-045016 → TD-TC-045016.step1.auth-only.json, TD-TC-045016.step2.completion.json<br>TC-045019 → TD-TC-045019.step1.auth-only.json, TD-TC-045019.step2.cancellation.json<br>TC-045020 → TD-TC-045020.step1.auth-only.json, TD-TC-045020.step2.cancellation.json<br>TC-045021 → TD-TC-045021.step1.auth-only.json, TD-TC-045021.step2.completion.json<br>TC-045022 → TD-TC-045022.step1.auth-only.json, TD-TC-045022.step2.completion.json<br>TC-045028 → TD-TC-045028.step1.auth-only.json, TD-TC-045028.step2.cancellation.json, TD-TC-045028.step3.cancellation.json<br>TC-045032 → TD-TC-045032.step1.auth-only.json, TD-TC-045032.step2.completion.json<br>TC-045075 → TD-TC-045075.step1.purchase.json, TD-TC-045075.step2.reversal.json, TD-TC-045075.step3.reversal.json<br>TC-045078 → TD-TC-045078.step1.purchase.json, TD-TC-045078.step2.reversal.json, TD-TC-045078.step3.reversal.json<br>TC-045081 → TD-TC-045081.step1.purchase.json, TD-TC-045081.step2.reversal.json, TD-TC-045081.step3.reversal.json<br>TC-045083 → TD-TC-045083.step1.purchase.json, TD-TC-045083.step2.reversal.json, TD-TC-045083.step3.reversal.json<br>TC-045085 → TD-TC-045085.step1.purchase.json, TD-TC-045085.step2.reversal.json, TD-TC-045085.step3.reversal.json<br>TC-045087 → TD-TC-045087.step1.purchase.json, TD-TC-045087.step2.reversal.json, TD-TC-045087.step3.reversal.json<br>TC-045089 → TD-TC-045089.step1.purchase.json, TD-TC-045089.step2.reversal.json, TD-TC-045089.step3.reversal.json<br>TC-045111 → TD-TC-045111.json<br>TC-045112 → TD-TC-045112.json<br>TC-045113 → TD-TC-045113.json<br>TC-045114 → TD-TC-045114.json<br>TC-045115 → TD-TC-045115.json<br>TC-045116 → TD-TC-045116.json<br>TC-045117 → TD-TC-045117.json<br>TC-045122 → TD-TC-045122.json<br>TC-045124 → TD-TC-045124.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-044703.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044704** (BR80_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-044704.step1.purchase.json`, `TD-TC-044704.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044704.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5565957297944339`**<br>• **Card Discretionary Block Data** = **`29112011862751744910`**<br>• **Encrypted PIN Block Data** = **`619A5DEB6848EF9D39DCE767915B4B1E2CAD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`447041`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-044704.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565957297944339`**<br>• **Card Discretionary Block Data** = **`2911`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`447041`**<br>• **Approval Number** = **`QZASXD`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-044704.step1.purchase.json line 10](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044704.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-044861 → TD-TC-044861.step1.purchase.json, TD-TC-044861.step2.reversal.json<br>TC-044862 → TD-TC-044862.step1.purchase.json, TD-TC-044862.step2.reversal.json<br>TC-045003 → TD-TC-045003.step1.auth-only.json, TD-TC-045003.step2.cancellation.json<br>TC-045004 → TD-TC-045004.step1.auth-only.json, TD-TC-045004.step2.cancellation.json<br>TC-045005 → TD-TC-045005.step1.auth-only.json, TD-TC-045005.step2.completion.json<br>TC-045006 → TD-TC-045006.step1.auth-only.json, TD-TC-045006.step2.completion.json<br>TC-045012 → TD-TC-045012.step1.auth-only.json, TD-TC-045012.step2.cancellation.json, TD-TC-045012.step3.cancellation.json<br>TC-045016 → TD-TC-045016.step1.auth-only.json, TD-TC-045016.step2.completion.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044861** (BR80_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044861.step1.purchase.json`, `TD-TC-044861.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044861.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532864503114642`**<br>• **Card Discretionary Block Data** = **`0831`**<br>• **Encrypted PIN Block Data** = **`1971B05B5013E196CD6354DC9C638EE50DBE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`448611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-044861.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532864503114642`**<br>• **Card Discretionary Block Data** = **`0831`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`0W4NNJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-044861.step1.purchase.json line 27](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044861.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**286 TCs** (Main)<br>TC-044692 → TD-TC-044692.json<br>TC-044693 → TD-TC-044693.json<br>TC-044694 → TD-TC-044694.json<br>TC-044695 → TD-TC-044695.json<br>TC-044696 → TD-TC-044696.json<br>TC-044697 → TD-TC-044697.json<br>TC-044698 → TD-TC-044698.json<br>TC-044699 → TD-TC-044699.json<br>TC-044700 → TD-TC-044700.json<br>TC-044701 → TD-TC-044701.json<br>TC-044702 → TD-TC-044702.json<br>TC-044705 → TD-TC-044705.json<br>TC-044706 → TD-TC-044706.json<br>TC-044707 → TD-TC-044707.json<br>TC-044708 → TD-TC-044708.step1.purchase.json, TD-TC-044708.step2.reversal.json<br>TC-044709 → TD-TC-044709.step1.purchase.json, TD-TC-044709.step2.reversal.json, TD-TC-044709.step3.totals.json<br>TC-044710 → TD-TC-044710.step1.purchase.json, TD-TC-044710.step2.totals.json<br>TC-044711 → TD-TC-044711.json<br>TC-044712 → TD-TC-044712.json<br>TC-044713 → TD-TC-044713.json<br>TC-044714 → TD-TC-044714.json<br>TC-044715 → TD-TC-044715.json<br>TC-044716 → TD-TC-044716.json<br>TC-044718 → TD-TC-044718.json<br>TC-044719 → TD-TC-044719.json<br>TC-044720 → TD-TC-044720.json<br>TC-044721 → TD-TC-044721.json<br>TC-044722 → TD-TC-044722.json<br>TC-044723 → TD-TC-044723.json<br>TC-044724 → TD-TC-044724.json<br>TC-044725 → TD-TC-044725.json<br>TC-044726 → TD-TC-044726.json<br>TC-044727 → TD-TC-044727.json<br>TC-044728 → TD-TC-044728.json<br>TC-044729 → TD-TC-044729.json<br>TC-044730 → TD-TC-044730.json<br>TC-044733 → TD-TC-044733.json<br>TC-044734 → TD-TC-044734.json<br>TC-044735 → TD-TC-044735.json<br>TC-044736 → TD-TC-044736.json<br>TC-044737 → TD-TC-044737.step1.purchase.json, TD-TC-044737.step2.reversal.json<br>TC-044738 → TD-TC-044738.step1.purchase.json, TD-TC-044738.step2.reversal.json, TD-TC-044738.step3.totals.json<br>TC-044739 → TD-TC-044739.step1.purchase.json, TD-TC-044739.step2.totals.json<br>TC-044740 → TD-TC-044740.json<br>TC-044741 → TD-TC-044741.json<br>TC-044742 → TD-TC-044742.json<br>TC-044743 → TD-TC-044743.json<br>TC-044745 → TD-TC-044745.json<br>TC-044746 → TD-TC-044746.step1.purchase.json, TD-TC-044746.step2.reversal.json<br>TC-044747 → TD-TC-044747.json<br>TC-044749 → TD-TC-044749.json<br>TC-044750 → TD-TC-044750.json<br>TC-044751 → TD-TC-044751.json<br>TC-044752 → TD-TC-044752.json<br>TC-044754 → TD-TC-044754.json<br>TC-044755 → TD-TC-044755.json<br>TC-044756 → TD-TC-044756.json<br>TC-044757 → TD-TC-044757.json<br>TC-044760 → TD-TC-044760.json<br>TC-044762 → TD-TC-044762.json<br>TC-044763 → TD-TC-044763.step1.purchase.json, TD-TC-044763.step2.reversal.json<br>TC-044764 → TD-TC-044764.step1.purchase.json, TD-TC-044764.step2.reversal.json, TD-TC-044764.step3.totals.json<br>TC-044765 → TD-TC-044765.step1.purchase.json, TD-TC-044765.step2.totals.json<br>TC-044767 → TD-TC-044767.json<br>TC-044768 → TD-TC-044768.json<br>TC-044771 → TD-TC-044771.json<br>TC-044772 → TD-TC-044772.json<br>TC-044773 → TD-TC-044773.json<br>TC-044776 → TD-TC-044776.json<br>TC-044777 → TD-TC-044777.json<br>TC-044778 → TD-TC-044778.json<br>TC-044780 → TD-TC-044780.json<br>TC-044781 → TD-TC-044781.json<br>TC-044782 → TD-TC-044782.json<br>TC-044783 → TD-TC-044783.json<br>TC-044785 → TD-TC-044785.json<br>TC-044786 → TD-TC-044786.json<br>TC-044787 → TD-TC-044787.json<br>TC-044788 → TD-TC-044788.json<br>TC-044791 → TD-TC-044791.json<br>TC-044793 → TD-TC-044793.json<br>TC-044794 → TD-TC-044794.step1.purchase.json, TD-TC-044794.step2.reversal.json<br>TC-044795 → TD-TC-044795.step1.purchase.json, TD-TC-044795.step2.reversal.json, TD-TC-044795.step3.totals.json<br>TC-044796 → TD-TC-044796.step1.purchase.json, TD-TC-044796.step2.totals.json<br>TC-044798 → TD-TC-044798.json<br>TC-044799 → TD-TC-044799.json<br>TC-044802 → TD-TC-044802.json<br>TC-044804 → TD-TC-044804.json<br>TC-044805 → TD-TC-044805.json<br>TC-044806 → TD-TC-044806.json<br>TC-044807 → TD-TC-044807.json<br>TC-044809 → TD-TC-044809.json<br>TC-044810 → TD-TC-044810.json<br>TC-044811 → TD-TC-044811.json<br>TC-044812 → TD-TC-044812.json<br>TC-044815 → TD-TC-044815.json<br>TC-044817 → TD-TC-044817.json<br>TC-044818 → TD-TC-044818.step1.purchase.json, TD-TC-044818.step2.reversal.json<br>TC-044819 → TD-TC-044819.step1.purchase.json, TD-TC-044819.step2.reversal.json, TD-TC-044819.step3.totals.json<br>TC-044820 → TD-TC-044820.step1.purchase.json, TD-TC-044820.step2.totals.json<br>TC-044822 → TD-TC-044822.json<br>TC-044823 → TD-TC-044823.json<br>TC-044826 → TD-TC-044826.json<br>TC-044828 → TD-TC-044828.json<br>TC-044829 → TD-TC-044829.json<br>TC-044830 → TD-TC-044830.json<br>TC-044831 → TD-TC-044831.json<br>TC-044833 → TD-TC-044833.json<br>TC-044834 → TD-TC-044834.json<br>TC-044835 → TD-TC-044835.json<br>TC-044836 → TD-TC-044836.json<br>TC-044839 → TD-TC-044839.json<br>TC-044841 → TD-TC-044841.json<br>TC-044842 → TD-TC-044842.step1.purchase.json, TD-TC-044842.step2.reversal.json<br>TC-044843 → TD-TC-044843.step1.purchase.json, TD-TC-044843.step2.reversal.json, TD-TC-044843.step3.totals.json<br>TC-044844 → TD-TC-044844.step1.purchase.json, TD-TC-044844.step2.totals.json<br>TC-044846 → TD-TC-044846.json<br>TC-044847 → TD-TC-044847.json<br>TC-044850 → TD-TC-044850.json<br>TC-044852 → TD-TC-044852.json<br>TC-044853 → TD-TC-044853.json<br>TC-044854 → TD-TC-044854.json<br>TC-044855 → TD-TC-044855.json<br>TC-044857 → TD-TC-044857.json<br>TC-044858 → TD-TC-044858.json<br>TC-044859 → TD-TC-044859.json<br>TC-044860 → TD-TC-044860.json<br>TC-044863 → TD-TC-044863.json<br>TC-044864 → TD-TC-044864.json<br>TC-044865 → TD-TC-044865.step1.purchase.json, TD-TC-044865.step2.reversal.json<br>TC-044866 → TD-TC-044866.step1.purchase.json, TD-TC-044866.step2.reversal.json, TD-TC-044866.step3.totals.json<br>TC-044867 → TD-TC-044867.step1.purchase.json, TD-TC-044867.step2.totals.json<br>TC-044868 → TD-TC-044868.json<br>TC-044869 → TD-TC-044869.json<br>TC-044873 → TD-TC-044873.json<br>TC-044874 → TD-TC-044874.json<br>TC-044876 → TD-TC-044876.json<br>TC-044877 → TD-TC-044877.json<br>TC-044878 → TD-TC-044878.json<br>TC-044879 → TD-TC-044879.json<br>TC-044881 → TD-TC-044881.json<br>TC-044882 → TD-TC-044882.json<br>TC-044883 → TD-TC-044883.json<br>TC-044884 → TD-TC-044884.json<br>TC-044887 → TD-TC-044887.json<br>TC-044889 → TD-TC-044889.json<br>TC-044890 → TD-TC-044890.step1.purchase.json, TD-TC-044890.step2.reversal.json<br>TC-044891 → TD-TC-044891.step1.purchase.json, TD-TC-044891.step2.reversal.json, TD-TC-044891.step3.totals.json<br>TC-044892 → TD-TC-044892.step1.purchase.json, TD-TC-044892.step2.totals.json<br>TC-044894 → TD-TC-044894.json<br>TC-044895 → TD-TC-044895.json<br>TC-044898 → TD-TC-044898.json<br>TC-044903 → TD-TC-044903.step1.auth-only.json, TD-TC-044903.step2.cancellation.json<br>TC-044904 → TD-TC-044904.step1.auth-only.json, TD-TC-044904.step2.completion.json<br>TC-044905 → TD-TC-044905.step1.auth-only.json, TD-TC-044905.step2.completion.json, TD-TC-044905.step3.reversal.json<br>TC-044906 → TD-TC-044906.step1.auth-only.json, TD-TC-044906.step2.completion.json<br>TC-044907 → TD-TC-044907.step1.auth-only.json, TD-TC-044907.step2.completion.json<br>TC-044908 → TD-TC-044908.step1.auth-only.json, TD-TC-044908.step2.completion.json<br>TC-044909 → TD-TC-044909.step1.auth-only.json, TD-TC-044909.step2.completion.json<br>TC-044911 → TD-TC-044911.step1.auth-only.json, TD-TC-044911.step2.cancellation.json, TD-TC-044911.step3.totals.json<br>TC-044912 → TD-TC-044912.step1.auth-only.json, TD-TC-044912.step2.completion.json, TD-TC-044912.step3.totals.json<br>TC-044913 → TD-TC-044913.step1.auth-only.json, TD-TC-044913.step2.totals.json<br>TC-044914 → TD-TC-044914.json<br>TC-044917 → TD-TC-044917.json<br>TC-044922 → TD-TC-044922.step1.auth-only.json, TD-TC-044922.step2.cancellation.json<br>TC-044923 → TD-TC-044923.step1.auth-only.json, TD-TC-044923.step2.completion.json<br>TC-044924 → TD-TC-044924.step1.auth-only.json, TD-TC-044924.step2.completion.json, TD-TC-044924.step3.reversal.json<br>TC-044925 → TD-TC-044925.step1.auth-only.json, TD-TC-044925.step2.completion.json<br>TC-044926 → TD-TC-044926.step1.auth-only.json, TD-TC-044926.step2.completion.json<br>TC-044927 → TD-TC-044927.step1.auth-only.json, TD-TC-044927.step2.completion.json<br>TC-044928 → TD-TC-044928.step1.auth-only.json, TD-TC-044928.step2.completion.json<br>TC-044930 → TD-TC-044930.step1.auth-only.json, TD-TC-044930.step2.cancellation.json, TD-TC-044930.step3.totals.json<br>TC-044931 → TD-TC-044931.step1.auth-only.json, TD-TC-044931.step2.completion.json, TD-TC-044931.step3.totals.json<br>TC-044932 → TD-TC-044932.step1.auth-only.json, TD-TC-044932.step2.totals.json<br>TC-044933 → TD-TC-044933.json<br>TC-044936 → TD-TC-044936.step1.auth-only.json, TD-TC-044936.step2.cancellation.json<br>TC-044937 → TD-TC-044937.step1.auth-only.json, TD-TC-044937.step2.completion.json<br>TC-044938 → TD-TC-044938.json<br>TC-044943 → TD-TC-044943.step1.auth-only.json, TD-TC-044943.step2.cancellation.json<br>TC-044944 → TD-TC-044944.step1.auth-only.json, TD-TC-044944.step2.completion.json<br>TC-044945 → TD-TC-044945.step1.auth-only.json, TD-TC-044945.step2.completion.json, TD-TC-044945.step3.reversal.json<br>TC-044946 → TD-TC-044946.step1.auth-only.json, TD-TC-044946.step2.completion.json<br>TC-044947 → TD-TC-044947.step1.auth-only.json, TD-TC-044947.step2.completion.json<br>TC-044949 → TD-TC-044949.step1.auth-only.json, TD-TC-044949.step2.cancellation.json, TD-TC-044949.step3.totals.json<br>TC-044950 → TD-TC-044950.step1.auth-only.json, TD-TC-044950.step2.completion.json, TD-TC-044950.step3.totals.json<br>TC-044951 → TD-TC-044951.step1.auth-only.json, TD-TC-044951.step2.totals.json<br>TC-044954 → TD-TC-044954.json<br>TC-044959 → TD-TC-044959.step1.auth-only.json, TD-TC-044959.step2.cancellation.json<br>TC-044960 → TD-TC-044960.step1.auth-only.json, TD-TC-044960.step2.completion.json<br>TC-044961 → TD-TC-044961.step1.auth-only.json, TD-TC-044961.step2.completion.json, TD-TC-044961.step3.reversal.json<br>TC-044962 → TD-TC-044962.step1.auth-only.json, TD-TC-044962.step2.completion.json<br>TC-044963 → TD-TC-044963.step1.auth-only.json, TD-TC-044963.step2.completion.json<br>TC-044965 → TD-TC-044965.step1.auth-only.json, TD-TC-044965.step2.cancellation.json, TD-TC-044965.step3.totals.json<br>TC-044966 → TD-TC-044966.step1.auth-only.json, TD-TC-044966.step2.completion.json, TD-TC-044966.step3.totals.json<br>TC-044967 → TD-TC-044967.step1.auth-only.json, TD-TC-044967.step2.totals.json<br>TC-044970 → TD-TC-044970.json<br>TC-044975 → TD-TC-044975.step1.auth-only.json, TD-TC-044975.step2.cancellation.json<br>TC-044976 → TD-TC-044976.step1.auth-only.json, TD-TC-044976.step2.completion.json<br>TC-044977 → TD-TC-044977.step1.auth-only.json, TD-TC-044977.step2.completion.json, TD-TC-044977.step3.reversal.json<br>TC-044978 → TD-TC-044978.step1.auth-only.json, TD-TC-044978.step2.completion.json<br>TC-044979 → TD-TC-044979.step1.auth-only.json, TD-TC-044979.step2.completion.json<br>TC-044981 → TD-TC-044981.step1.auth-only.json, TD-TC-044981.step2.cancellation.json, TD-TC-044981.step3.totals.json<br>TC-044982 → TD-TC-044982.step1.auth-only.json, TD-TC-044982.step2.completion.json, TD-TC-044982.step3.totals.json<br>TC-044983 → TD-TC-044983.step1.auth-only.json, TD-TC-044983.step2.totals.json<br>TC-044986 → TD-TC-044986.json<br>TC-044991 → TD-TC-044991.step1.auth-only.json, TD-TC-044991.step2.cancellation.json<br>TC-044992 → TD-TC-044992.step1.auth-only.json, TD-TC-044992.step2.completion.json<br>TC-044993 → TD-TC-044993.step1.auth-only.json, TD-TC-044993.step2.completion.json, TD-TC-044993.step3.reversal.json<br>TC-044994 → TD-TC-044994.step1.auth-only.json, TD-TC-044994.step2.completion.json<br>TC-044995 → TD-TC-044995.step1.auth-only.json, TD-TC-044995.step2.completion.json<br>TC-044997 → TD-TC-044997.step1.auth-only.json, TD-TC-044997.step2.cancellation.json, TD-TC-044997.step3.totals.json<br>TC-044998 → TD-TC-044998.step1.auth-only.json, TD-TC-044998.step2.completion.json, TD-TC-044998.step3.totals.json<br>TC-044999 → TD-TC-044999.step1.auth-only.json, TD-TC-044999.step2.totals.json<br>TC-045002 → TD-TC-045002.json<br>TC-045007 → TD-TC-045007.step1.auth-only.json, TD-TC-045007.step2.cancellation.json<br>TC-045008 → TD-TC-045008.step1.auth-only.json, TD-TC-045008.step2.completion.json<br>TC-045009 → TD-TC-045009.step1.auth-only.json, TD-TC-045009.step2.completion.json, TD-TC-045009.step3.reversal.json<br>TC-045010 → TD-TC-045010.step1.auth-only.json, TD-TC-045010.step2.completion.json<br>TC-045011 → TD-TC-045011.step1.auth-only.json, TD-TC-045011.step2.completion.json<br>TC-045013 → TD-TC-045013.step1.auth-only.json, TD-TC-045013.step2.cancellation.json, TD-TC-045013.step3.totals.json<br>TC-045014 → TD-TC-045014.step1.auth-only.json, TD-TC-045014.step2.completion.json, TD-TC-045014.step3.totals.json<br>TC-045015 → TD-TC-045015.step1.auth-only.json, TD-TC-045015.step2.totals.json<br>TC-045018 → TD-TC-045018.json<br>TC-045023 → TD-TC-045023.step1.auth-only.json, TD-TC-045023.step2.cancellation.json<br>TC-045024 → TD-TC-045024.step1.auth-only.json, TD-TC-045024.step2.completion.json<br>TC-045025 → TD-TC-045025.step1.auth-only.json, TD-TC-045025.step2.completion.json, TD-TC-045025.step3.reversal.json<br>TC-045026 → TD-TC-045026.step1.auth-only.json, TD-TC-045026.step2.completion.json<br>TC-045027 → TD-TC-045027.step1.auth-only.json, TD-TC-045027.step2.completion.json<br>TC-045029 → TD-TC-045029.step1.auth-only.json, TD-TC-045029.step2.cancellation.json, TD-TC-045029.step3.totals.json<br>TC-045030 → TD-TC-045030.step1.auth-only.json, TD-TC-045030.step2.completion.json, TD-TC-045030.step3.totals.json<br>TC-045031 → TD-TC-045031.step1.auth-only.json, TD-TC-045031.step2.totals.json<br>TC-045034 → TD-TC-045034.json<br>TC-045035 → TD-TC-045035.step1.balance-inquiry.json, TD-TC-045035.step2.totals.json<br>TC-045036 → TD-TC-045036.json<br>TC-045038 → TD-TC-045038.json<br>TC-045039 → TD-TC-045039.step1.balance-inquiry.json, TD-TC-045039.step2.totals.json<br>TC-045040 → TD-TC-045040.json<br>TC-045042 → TD-TC-045042.json<br>TC-045043 → TD-TC-045043.step1.balance-inquiry.json, TD-TC-045043.step2.totals.json<br>TC-045045 → TD-TC-045045.json<br>TC-045046 → TD-TC-045046.step1.balance-inquiry.json, TD-TC-045046.step2.totals.json<br>TC-045048 → TD-TC-045048.json<br>TC-045049 → TD-TC-045049.step1.balance-inquiry.json, TD-TC-045049.step2.totals.json<br>TC-045051 → TD-TC-045051.json<br>TC-045052 → TD-TC-045052.step1.balance-inquiry.json, TD-TC-045052.step2.totals.json<br>TC-045054 → TD-TC-045054.json<br>TC-045055 → TD-TC-045055.step1.balance-inquiry.json, TD-TC-045055.step2.totals.json<br>TC-045057 → TD-TC-045057.json<br>TC-045058 → TD-TC-045058.step1.balance-inquiry.json, TD-TC-045058.step2.totals.json<br>TC-045060 → TD-TC-045060.json<br>TC-045061 → TD-TC-045061.json<br>TC-045062 → TD-TC-045062.json<br>TC-045063 → TD-TC-045063.json<br>TC-045064 → TD-TC-045064.json<br>TC-045065 → TD-TC-045065.json<br>TC-045066 → TD-TC-045066.json<br>TC-045067 → TD-TC-045067.json<br>TC-045068 → TD-TC-045068.json<br>TC-045069 → TD-TC-045069.json<br>TC-045070 → TD-TC-045070.json<br>TC-045071 → TD-TC-045071.json<br>TC-045072 → TD-TC-045072.json<br>TC-045073 → TD-TC-045073.json<br>TC-045074 → TD-TC-045074.json<br>TC-045076 → TD-TC-045076.json<br>TC-045077 → TD-TC-045077.json<br>TC-045079 → TD-TC-045079.json<br>TC-045080 → TD-TC-045080.json<br>TC-045082 → TD-TC-045082.json<br>TC-045084 → TD-TC-045084.json<br>TC-045086 → TD-TC-045086.json<br>TC-045088 → TD-TC-045088.json<br>TC-045090 → TD-TC-045090.json<br>TC-045092 → TD-TC-045092.json<br>TC-045094 → TD-TC-045094.json<br>TC-045096 → TD-TC-045096.json<br>TC-045098 → TD-TC-045098.json<br>TC-045100 → TD-TC-045100.json<br>TC-045102 → TD-TC-045102.json<br>TC-045104 → TD-TC-045104.json<br>TC-045105 → TD-TC-045105.json<br>TC-045106 → TD-TC-045106.json<br>TC-045107 → TD-TC-045107.json<br>TC-045108 → TD-TC-045108.json<br>TC-045109 → TD-TC-045109.json<br>TC-045110 → TD-TC-045110.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-044691.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044692** (BR80_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044692.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5569688566792804`**<br>• **Card Discretionary Block Data** = **`29012019625516405610`**<br>• **Encrypted PIN Block Data** = **`2B62F14C66B21A3A0B558877A53BBE19C556`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`446921`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-044692.json line 10](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044692.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-044710 → TD-TC-044710.step1.purchase.json, TD-TC-044710.step2.totals.json<br>TC-044739 → TD-TC-044739.step1.purchase.json, TD-TC-044739.step2.totals.json<br>TC-044765 → TD-TC-044765.step1.purchase.json, TD-TC-044765.step2.totals.json<br>TC-044796 → TD-TC-044796.step1.purchase.json, TD-TC-044796.step2.totals.json<br>TC-044820 → TD-TC-044820.step1.purchase.json, TD-TC-044820.step2.totals.json<br>TC-044844 → TD-TC-044844.step1.purchase.json, TD-TC-044844.step2.totals.json<br>TC-044867 → TD-TC-044867.step1.purchase.json, TD-TC-044867.step2.totals.json<br>TC-044892 → TD-TC-044892.step1.purchase.json, TD-TC-044892.step2.totals.json<br>TC-044912 → TD-TC-044912.step1.auth-only.json, TD-TC-044912.step2.completion.json, TD-TC-044912.step3.totals.json<br>TC-044913 → TD-TC-044913.step1.auth-only.json, TD-TC-044913.step2.totals.json<br>TC-044931 → TD-TC-044931.step1.auth-only.json, TD-TC-044931.step2.completion.json, TD-TC-044931.step3.totals.json<br>TC-044932 → TD-TC-044932.step1.auth-only.json, TD-TC-044932.step2.totals.json<br>TC-044950 → TD-TC-044950.step1.auth-only.json, TD-TC-044950.step2.completion.json, TD-TC-044950.step3.totals.json<br>TC-044951 → TD-TC-044951.step1.auth-only.json, TD-TC-044951.step2.totals.json<br>TC-044966 → TD-TC-044966.step1.auth-only.json, TD-TC-044966.step2.completion.json, TD-TC-044966.step3.totals.json<br>TC-044967 → TD-TC-044967.step1.auth-only.json, TD-TC-044967.step2.totals.json<br>TC-044982 → TD-TC-044982.step1.auth-only.json, TD-TC-044982.step2.completion.json, TD-TC-044982.step3.totals.json<br>TC-044983 → TD-TC-044983.step1.auth-only.json, TD-TC-044983.step2.totals.json<br>TC-044998 → TD-TC-044998.step1.auth-only.json, TD-TC-044998.step2.completion.json, TD-TC-044998.step3.totals.json<br>TC-044999 → TD-TC-044999.step1.auth-only.json, TD-TC-044999.step2.totals.json<br>TC-045014 → TD-TC-045014.step1.auth-only.json, TD-TC-045014.step2.completion.json, TD-TC-045014.step3.totals.json<br>TC-045015 → TD-TC-045015.step1.auth-only.json, TD-TC-045015.step2.totals.json<br>TC-045030 → TD-TC-045030.step1.auth-only.json, TD-TC-045030.step2.completion.json, TD-TC-045030.step3.totals.json<br>TC-045031 → TD-TC-045031.step1.auth-only.json, TD-TC-045031.step2.totals.json<br>TC-045035 → TD-TC-045035.step1.balance-inquiry.json, TD-TC-045035.step2.totals.json<br>TC-045039 → TD-TC-045039.step1.balance-inquiry.json, TD-TC-045039.step2.totals.json<br>TC-045043 → TD-TC-045043.step1.balance-inquiry.json, TD-TC-045043.step2.totals.json<br>TC-045046 → TD-TC-045046.step1.balance-inquiry.json, TD-TC-045046.step2.totals.json<br>TC-045049 → TD-TC-045049.step1.balance-inquiry.json, TD-TC-045049.step2.totals.json<br>TC-045052 → TD-TC-045052.step1.balance-inquiry.json, TD-TC-045052.step2.totals.json<br>TC-045055 → TD-TC-045055.step1.balance-inquiry.json, TD-TC-045055.step2.totals.json<br>TC-045058 → TD-TC-045058.step1.balance-inquiry.json, TD-TC-045058.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044710** (BR80_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-044710.step1.purchase.json`, `TD-TC-044710.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044710.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560896883624571`**<br>• **Card Discretionary Block Data** = **`32102019164535319210`**<br>• **Encrypted PIN Block Data** = **`40494752B6AD14638115DD13C31048544AD2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`447101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-044710.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`6EPB16VI`**<br>• **Software Version** = **`NHXFIF4M`**<br>• **Firmware Version** = **`4INIR1G9`**<br>• **Sequence Number** = **`447102`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-044710.step2.totals.json line 20](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044710.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-044850 → TD-TC-044850.json<br>TC-044852 → TD-TC-044852.json<br>TC-044853 → TD-TC-044853.json<br>TC-044854 → TD-TC-044854.json<br>TC-044855 → TD-TC-044855.json<br>TC-044857 → TD-TC-044857.json<br>TC-044858 → TD-TC-044858.json<br>TC-044859 → TD-TC-044859.json<br>TC-044860 → TD-TC-044860.json<br>TC-044863 → TD-TC-044863.json<br>TC-044864 → TD-TC-044864.json<br>TC-044865 → TD-TC-044865.step1.purchase.json, TD-TC-044865.step2.reversal.json<br>TC-044866 → TD-TC-044866.step1.purchase.json, TD-TC-044866.step2.reversal.json, TD-TC-044866.step3.totals.json<br>TC-044867 → TD-TC-044867.step1.purchase.json, TD-TC-044867.step2.totals.json<br>TC-044868 → TD-TC-044868.json<br>TC-044869 → TD-TC-044869.json<br>TC-044873 → TD-TC-044873.json<br>TC-045002 → TD-TC-045002.json<br>TC-045007 → TD-TC-045007.step1.auth-only.json, TD-TC-045007.step2.cancellation.json<br>TC-045008 → TD-TC-045008.step1.auth-only.json, TD-TC-045008.step2.completion.json<br>TC-045009 → TD-TC-045009.step1.auth-only.json, TD-TC-045009.step2.completion.json, TD-TC-045009.step3.reversal.json<br>TC-045010 → TD-TC-045010.step1.auth-only.json, TD-TC-045010.step2.completion.json<br>TC-045011 → TD-TC-045011.step1.auth-only.json, TD-TC-045011.step2.completion.json<br>TC-045013 → TD-TC-045013.step1.auth-only.json, TD-TC-045013.step2.cancellation.json, TD-TC-045013.step3.totals.json<br>TC-045014 → TD-TC-045014.step1.auth-only.json, TD-TC-045014.step2.completion.json, TD-TC-045014.step3.totals.json<br>TC-045015 → TD-TC-045015.step1.auth-only.json, TD-TC-045015.step2.totals.json<br>TC-045054 → TD-TC-045054.json<br>TC-045055 → TD-TC-045055.step1.balance-inquiry.json, TD-TC-045055.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560852204238013`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Encrypted PIN Block Data** = **`C90ACD7A19B47F3A601D76125A9EB621C2C1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`448501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-044850.json line 27](<../../../../30_11_11_full_run/nevada_ebt/test_data/TD-TC-044850.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045113 → TD-TC-045113.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-044775.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045113** (BR80_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-045113.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533798409006883`**<br>• **Card Discretionary Block Data** = **`29022010903713045810`**<br>• **Encrypted PIN Block Data** = **`B16B6B51EC1FC319D36085A2020E200DEDE4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451131`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 363](<../../../../30_11_11_full_run/nevada_ebt/test_cases/test_cases.jsonl#L363>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**77 TCs** (Main)<br>TC-044709 → TD-TC-044709.step1.purchase.json, TD-TC-044709.step2.reversal.json, TD-TC-044709.step3.totals.json<br>TC-044737 → TD-TC-044737.step1.purchase.json, TD-TC-044737.step2.reversal.json<br>TC-044738 → TD-TC-044738.step1.purchase.json, TD-TC-044738.step2.reversal.json, TD-TC-044738.step3.totals.json<br>TC-044746 → TD-TC-044746.step1.purchase.json, TD-TC-044746.step2.reversal.json<br>TC-044763 → TD-TC-044763.step1.purchase.json, TD-TC-044763.step2.reversal.json<br>TC-044764 → TD-TC-044764.step1.purchase.json, TD-TC-044764.step2.reversal.json, TD-TC-044764.step3.totals.json<br>TC-044773 → TD-TC-044773.json<br>TC-044776 → TD-TC-044776.json<br>TC-044777 → TD-TC-044777.json<br>TC-044794 → TD-TC-044794.step1.purchase.json, TD-TC-044794.step2.reversal.json<br>TC-044795 → TD-TC-044795.step1.purchase.json, TD-TC-044795.step2.reversal.json, TD-TC-044795.step3.totals.json<br>TC-044818 → TD-TC-044818.step1.purchase.json, TD-TC-044818.step2.reversal.json<br>TC-044819 → TD-TC-044819.step1.purchase.json, TD-TC-044819.step2.reversal.json, TD-TC-044819.step3.totals.json<br>TC-044842 → TD-TC-044842.step1.purchase.json, TD-TC-044842.step2.reversal.json<br>TC-044843 → TD-TC-044843.step1.purchase.json, TD-TC-044843.step2.reversal.json, TD-TC-044843.step3.totals.json<br>TC-044865 → TD-TC-044865.step1.purchase.json, TD-TC-044865.step2.reversal.json<br>TC-044866 → TD-TC-044866.step1.purchase.json, TD-TC-044866.step2.reversal.json, TD-TC-044866.step3.totals.json<br>TC-044890 → TD-TC-044890.step1.purchase.json, TD-TC-044890.step2.reversal.json<br>TC-044891 → TD-TC-044891.step1.purchase.json, TD-TC-044891.step2.reversal.json, TD-TC-044891.step3.totals.json<br>TC-044903 → TD-TC-044903.step1.auth-only.json, TD-TC-044903.step2.cancellation.json<br>TC-044905 → TD-TC-044905.step1.auth-only.json, TD-TC-044905.step2.completion.json, TD-TC-044905.step3.reversal.json<br>TC-044910 → TD-TC-044910.step1.auth-only.json, TD-TC-044910.step2.cancellation.json, TD-TC-044910.step3.cancellation.json<br>TC-044911 → TD-TC-044911.step1.auth-only.json, TD-TC-044911.step2.cancellation.json, TD-TC-044911.step3.totals.json<br>TC-044922 → TD-TC-044922.step1.auth-only.json, TD-TC-044922.step2.cancellation.json<br>TC-044924 → TD-TC-044924.step1.auth-only.json, TD-TC-044924.step2.completion.json, TD-TC-044924.step3.reversal.json<br>TC-044929 → TD-TC-044929.step1.auth-only.json, TD-TC-044929.step2.cancellation.json, TD-TC-044929.step3.cancellation.json<br>TC-044930 → TD-TC-044930.step1.auth-only.json, TD-TC-044930.step2.cancellation.json, TD-TC-044930.step3.totals.json<br>TC-044936 → TD-TC-044936.step1.auth-only.json, TD-TC-044936.step2.cancellation.json<br>TC-044943 → TD-TC-044943.step1.auth-only.json, TD-TC-044943.step2.cancellation.json<br>TC-044945 → TD-TC-044945.step1.auth-only.json, TD-TC-044945.step2.completion.json, TD-TC-044945.step3.reversal.json<br>TC-044948 → TD-TC-044948.step1.auth-only.json, TD-TC-044948.step2.cancellation.json, TD-TC-044948.step3.cancellation.json<br>TC-044949 → TD-TC-044949.step1.auth-only.json, TD-TC-044949.step2.cancellation.json, TD-TC-044949.step3.totals.json<br>TC-044959 → TD-TC-044959.step1.auth-only.json, TD-TC-044959.step2.cancellation.json<br>TC-044961 → TD-TC-044961.step1.auth-only.json, TD-TC-044961.step2.completion.json, TD-TC-044961.step3.reversal.json<br>TC-044964 → TD-TC-044964.step1.auth-only.json, TD-TC-044964.step2.cancellation.json, TD-TC-044964.step3.cancellation.json<br>TC-044965 → TD-TC-044965.step1.auth-only.json, TD-TC-044965.step2.cancellation.json, TD-TC-044965.step3.totals.json<br>TC-044975 → TD-TC-044975.step1.auth-only.json, TD-TC-044975.step2.cancellation.json<br>TC-044977 → TD-TC-044977.step1.auth-only.json, TD-TC-044977.step2.completion.json, TD-TC-044977.step3.reversal.json<br>TC-044980 → TD-TC-044980.step1.auth-only.json, TD-TC-044980.step2.cancellation.json, TD-TC-044980.step3.cancellation.json<br>TC-044981 → TD-TC-044981.step1.auth-only.json, TD-TC-044981.step2.cancellation.json, TD-TC-044981.step3.totals.json<br>TC-044991 → TD-TC-044991.step1.auth-only.json, TD-TC-044991.step2.cancellation.json<br>TC-044993 → TD-TC-044993.step1.auth-only.json, TD-TC-044993.step2.completion.json, TD-TC-044993.step3.reversal.json<br>TC-044996 → TD-TC-044996.step1.auth-only.json, TD-TC-044996.step2.cancellation.json, TD-TC-044996.step3.cancellation.json<br>TC-044997 → TD-TC-044997.step1.auth-only.json, TD-TC-044997.step2.cancellation.json, TD-TC-044997.step3.totals.json<br>TC-045007 → TD-TC-045007.step1.auth-only.json, TD-TC-045007.step2.cancellation.json<br>TC-045009 → TD-TC-045009.step1.auth-only.json, TD-TC-045009.step2.completion.json, TD-TC-045009.step3.reversal.json<br>TC-045012 → TD-TC-045012.step1.auth-only.json, TD-TC-045012.step2.cancellation.json, TD-TC-045012.step3.cancellation.json<br>TC-045013 → TD-TC-045013.step1.auth-only.json, TD-TC-045013.step2.cancellation.json, TD-TC-045013.step3.totals.json<br>TC-045023 → TD-TC-045023.step1.auth-only.json, TD-TC-045023.step2.cancellation.json<br>TC-045025 → TD-TC-045025.step1.auth-only.json, TD-TC-045025.step2.completion.json, TD-TC-045025.step3.reversal.json<br>TC-045028 → TD-TC-045028.step1.auth-only.json, TD-TC-045028.step2.cancellation.json, TD-TC-045028.step3.cancellation.json<br>TC-045029 → TD-TC-045029.step1.auth-only.json, TD-TC-045029.step2.cancellation.json, TD-TC-045029.step3.totals.json<br>TC-045034 → TD-TC-045034.json<br>TC-045035 → TD-TC-045035.step1.balance-inquiry.json, TD-TC-045035.step2.totals.json<br>TC-045036 → TD-TC-045036.json<br>TC-045038 → TD-TC-045038.json<br>TC-045039 → TD-TC-045039.step1.balance-inquiry.json, TD-TC-045039.step2.totals.json<br>TC-045040 → TD-TC-045040.json<br>TC-045042 → TD-TC-045042.json<br>TC-045043 → TD-TC-045043.step1.balance-inquiry.json, TD-TC-045043.step2.totals.json<br>TC-045045 → TD-TC-045045.json<br>TC-045046 → TD-TC-045046.step1.balance-inquiry.json, TD-TC-045046.step2.totals.json<br>TC-045048 → TD-TC-045048.json<br>TC-045049 → TD-TC-045049.step1.balance-inquiry.json, TD-TC-045049.step2.totals.json<br>TC-045051 → TD-TC-045051.json<br>TC-045052 → TD-TC-045052.step1.balance-inquiry.json, TD-TC-045052.step2.totals.json<br>TC-045054 → TD-TC-045054.json<br>TC-045055 → TD-TC-045055.step1.balance-inquiry.json, TD-TC-045055.step2.totals.json<br>TC-045057 → TD-TC-045057.json<br>TC-045058 → TD-TC-045058.step1.balance-inquiry.json, TD-TC-045058.step2.totals.json<br>TC-045075 → TD-TC-045075.step1.purchase.json, TD-TC-045075.step2.reversal.json, TD-TC-045075.step3.reversal.json<br>TC-045078 → TD-TC-045078.step1.purchase.json, TD-TC-045078.step2.reversal.json, TD-TC-045078.step3.reversal.json<br>TC-045081 → TD-TC-045081.step1.purchase.json, TD-TC-045081.step2.reversal.json, TD-TC-045081.step3.reversal.json<br>TC-045083 → TD-TC-045083.step1.purchase.json, TD-TC-045083.step2.reversal.json, TD-TC-045083.step3.reversal.json<br>TC-045085 → TD-TC-045085.step1.purchase.json, TD-TC-045085.step2.reversal.json, TD-TC-045085.step3.reversal.json<br>TC-045087 → TD-TC-045087.step1.purchase.json, TD-TC-045087.step2.reversal.json, TD-TC-045087.step3.reversal.json<br>TC-045089 → TD-TC-045089.step1.purchase.json, TD-TC-045089.step2.reversal.json, TD-TC-045089.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-044708.<br><br>**Fix:** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044709** (BR80_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-044709.step1.purchase.json`, `TD-TC-044709.step2.reversal.json`, `TD-TC-044709.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044709.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569023602421459`**<br>• **Card Discretionary Block Data** = **`29102018305632979510`**<br>• **Encrypted PIN Block Data** = **`AA78A910BC6165C406133447C44E50199223`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`447091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-044709.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5569023602421459`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`447091`**<br>• **Approval Number** = **`L4AUV5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-044709.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`IBI4DLCT`**<br>• **Software Version** = **`ZSNBOF6A`**<br>• **Firmware Version** = **`4KX1R5D1`**<br>• **Sequence Number** = **`447092`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ⚠️<br>• **Actual** = `step 2 expected_response` = `null` ⚠️<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 19](<../../../../30_11_11_full_run/nevada_ebt/test_cases/test_cases.jsonl#L19>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-044692 → TD-TC-044692.json<br>TC-044698 → TD-TC-044698.json<br>TC-044699 → TD-TC-044699.json<br>TC-044705 → TD-TC-044705.json<br>TC-044720 → TD-TC-044720.json<br>TC-044726 → TD-TC-044726.json<br>TC-044727 → TD-TC-044727.json<br>TC-044733 → TD-TC-044733.json<br>TC-044747 → TD-TC-044747.json<br>TC-044754 → TD-TC-044754.json<br>TC-044760 → TD-TC-044760.json<br>TC-044778 → TD-TC-044778.json<br>TC-044785 → TD-TC-044785.json<br>TC-044791 → TD-TC-044791.json<br>TC-044802 → TD-TC-044802.json<br>TC-044809 → TD-TC-044809.json<br>TC-044815 → TD-TC-044815.json<br>TC-044826 → TD-TC-044826.json<br>TC-044833 → TD-TC-044833.json<br>TC-044839 → TD-TC-044839.json<br>TC-044850 → TD-TC-044850.json<br>TC-044857 → TD-TC-044857.json<br>TC-044863 → TD-TC-044863.json<br>TC-044874 → TD-TC-044874.json<br>TC-044881 → TD-TC-044881.json<br>TC-044887 → TD-TC-044887.json<br>TC-045111 → TD-TC-045111.json<br>TC-045112 → TD-TC-045112.json<br>TC-045114 → TD-TC-045114.json<br>TC-045115 → TD-TC-045115.json<br>TC-045116 → TD-TC-045116.json<br>TC-045117 → TD-TC-045117.json<br>TC-045119 → TD-TC-045119.json<br>TC-045120 → TD-TC-045120.json<br>TC-045122 → TD-TC-045122.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044692** (BR80_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044692.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569688566792804`**<br>• **Card Discretionary Block Data** = **`29012019625516405610`**<br>• **Encrypted PIN Block Data** = **`2B62F14C66B21A3A0B558877A53BBE19C556`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`446921`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/nevada_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045124 → TD-TC-045124.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045124** (BR80_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-045124.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533153772405355`**<br>• **Card Discretionary Block Data** = **`32082015242884081810`**<br>• **Encrypted PIN Block Data** = **`9F11FB9B6D36421AE55F4BCD30951D3F3F70`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 372](<../../../../30_11_11_full_run/nevada_ebt/test_cases/test_cases.jsonl#L372>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A4 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-034 against its request gate<br><br>**Recorded review:** `8ff330f2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A5 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-038 against its request gate<br><br>**Recorded review:** `9fae194c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A6 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-039 against its request gate<br><br>**Recorded review:** `e6060bd1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; response K-044.**<br><br>Worklist main A7 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-044 against its request gate<br><br>**Recorded review:** `ee502223`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 25 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-044 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A8 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-045 against its request gate<br><br>**Recorded review:** `81ce40b3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; response K-046.**<br><br>Worklist main A9 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-046 against its request gate<br><br>**Recorded review:** `66c814ee`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 28 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-046 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; response K-047.**<br><br>Worklist main A10 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-047 against its request gate<br><br>**Recorded review:** `be6afc32`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 30 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-044850.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-047 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-044708`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and its request: the Purchase → Purchase Reversal valid flow states response_code value null (tier INFER), accepting 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `3ef94cca`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044708** (BR80_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-044708.step1.purchase.json`, `TD-TC-044708.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and its request: the Purchase → Purchase Reversal valid flow states response_code value null (tier INFER), accepting 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-044850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-044850.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout.<br><br>**Action:** Clarify expiry format for stored credentials<br><br>**Recorded review:** `e02bbb1e`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044850** (BR80_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044850.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0132; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-044850.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-044912`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): Opened the EMV Authorization Only (Segment 130 present) and the completion: the completion carries the Approval Number and no Segment 130; no rule in the worklist decides this point.<br><br>**Action:** BUYPASS-confirmed chip-data requirement for this EMV completion<br><br>**Recorded review:** `9d0d1131`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044912** (BR80_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044912.step1.auth-only.json`, `TD-TC-044912.step2.completion.json`, `TD-TC-044912.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the EMV Authorization Only (Segment 130 present) and the completion: the completion carries the Approval Number and no Segment 130; no rule in the worklist decides this point. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirement for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-044912`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): Opened the three legs: the totals send only a EF bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** Clarify AO bucket treatment after the completion<br><br>**Recorded review:** `85171d5c`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044912** (BR80_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044912.step1.auth-only.json`, `TD-TC-044912.step2.completion.json`, `TD-TC-044912.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only the EF bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened the three legs: the totals send only a EF bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-044732 → TD-TC-044732.step1.purchase.json, TD-TC-044732.step2.reversal.json<br>TC-044759 → TD-TC-044759.step1.purchase.json, TD-TC-044759.step2.reversal.json<br>TC-044790 → TD-TC-044790.step1.purchase.json, TD-TC-044790.step2.reversal.json<br>TC-044814 → TD-TC-044814.step1.purchase.json, TD-TC-044814.step2.reversal.json<br>TC-044838 → TD-TC-044838.step1.purchase.json, TD-TC-044838.step2.reversal.json<br>TC-044862 → TD-TC-044862.step1.purchase.json, TD-TC-044862.step2.reversal.json<br>TC-044886 → TD-TC-044886.step1.purchase.json, TD-TC-044886.step2.reversal.json<br>TC-044900 → TD-TC-044900.step1.auth-only.json, TD-TC-044900.step2.cancellation.json<br>TC-044902 → TD-TC-044902.step1.auth-only.json, TD-TC-044902.step2.completion.json<br>TC-044919 → TD-TC-044919.step1.auth-only.json, TD-TC-044919.step2.cancellation.json<br>TC-044921 → TD-TC-044921.step1.auth-only.json, TD-TC-044921.step2.completion.json<br>TC-044940 → TD-TC-044940.step1.auth-only.json, TD-TC-044940.step2.cancellation.json<br>TC-044942 → TD-TC-044942.step1.auth-only.json, TD-TC-044942.step2.completion.json<br>TC-044956 → TD-TC-044956.step1.auth-only.json, TD-TC-044956.step2.cancellation.json<br>TC-044958 → TD-TC-044958.step1.auth-only.json, TD-TC-044958.step2.completion.json<br>TC-044972 → TD-TC-044972.step1.auth-only.json, TD-TC-044972.step2.cancellation.json<br>TC-044974 → TD-TC-044974.step1.auth-only.json, TD-TC-044974.step2.completion.json<br>TC-044988 → TD-TC-044988.step1.auth-only.json, TD-TC-044988.step2.cancellation.json<br>TC-044990 → TD-TC-044990.step1.auth-only.json, TD-TC-044990.step2.completion.json<br>TC-045004 → TD-TC-045004.step1.auth-only.json, TD-TC-045004.step2.cancellation.json<br>TC-045006 → TD-TC-045006.step1.auth-only.json, TD-TC-045006.step2.completion.json<br>TC-045020 → TD-TC-045020.step1.auth-only.json, TD-TC-045020.step2.cancellation.json<br>TC-045022 → TD-TC-045022.step1.auth-only.json, TD-TC-045022.step2.completion.json<br>TC-045123 → TD-TC-045123.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044732** (BR80_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-044732.step1.purchase.json`, `TD-TC-044732.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-044732.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-044703`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `4babb02b`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044703** (BR80_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044703.step1.purchase.json`, `TD-TC-044703.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-044775`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and TD-TC-044775.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.5.3 (EBT, PDF p.112) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `c1d1c8a6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044775** (BR80_TS3_TC24)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Nevada EBT card (transaction not supported) → declined<br>**File:** `TD-TC-044775.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and TD-TC-044775.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.5.3 (EBT, PDF p.112) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-044691`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `42806332`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044691** (BR80_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-044691.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the request: Prompt Code 0073 = Transaction Type 0 + Card Type 073. 'code E-2b 073' gives 'EBT food stamps' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 073 (EBT food stamps) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-044704`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both legs of TC-044704: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** Environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `d6825129`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nevada_ebt/Nevada_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044704** (BR80_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-044704.step1.purchase.json`, `TD-TC-044704.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs of TC-044704: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
