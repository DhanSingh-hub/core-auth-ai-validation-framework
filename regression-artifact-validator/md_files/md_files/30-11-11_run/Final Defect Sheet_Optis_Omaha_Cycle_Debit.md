# Run Set 30-11-2026: Defect Sheet (Optis (Omaha) Cycle Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-c4ddb69199`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `optis_omaha_cycle_debit:main:20261130-222523-a780bc` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 253

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md>) · easy-read: [Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md>)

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

1-5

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

6-7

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

8-12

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

13-16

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

§ Main: all 7 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-7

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (4 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

8-12

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

13-16

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `optis_omaha_cycle_debit@20261130-222523-a780bc`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-048897 → TD-TC-048897.step1.auth-only.json, TD-TC-048897.step2.completion.json, TD-TC-048897.step3.totals.json<br>TC-048898 → TD-TC-048898.step1.auth-only.json, TD-TC-048898.step2.totals.json<br>TC-048936 → TD-TC-048936.step1.auth-only.json, TD-TC-048936.step2.completion.json, TD-TC-048936.step3.totals.json<br>TC-048937 → TD-TC-048937.step1.auth-only.json, TD-TC-048937.step2.totals.json<br>TC-048971 → TD-TC-048971.step1.auth-only.json, TD-TC-048971.step2.completion.json, TD-TC-048971.step3.totals.json<br>TC-048972 → TD-TC-048972.step1.auth-only.json, TD-TC-048972.step2.totals.json<br>TC-049006 → TD-TC-049006.step1.auth-only.json, TD-TC-049006.step2.completion.json, TD-TC-049006.step3.totals.json<br>TC-049007 → TD-TC-049007.step1.auth-only.json, TD-TC-049007.step2.totals.json<br>TC-049019 → TD-TC-049019.step1.return.json, TD-TC-049019.step2.void-return.json, TD-TC-049019.step3.totals.json<br>TC-049028 → TD-TC-049028.step1.return.json, TD-TC-049028.step2.void-return.json, TD-TC-049028.step3.totals.json<br>TC-049037 → TD-TC-049037.step1.return.json, TD-TC-049037.step2.void-return.json, TD-TC-049037.step3.totals.json<br>TC-049046 → TD-TC-049046.step1.return.json, TD-TC-049046.step2.void-return.json, TD-TC-049046.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048897** (BR90_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048897.step1.auth-only.json`, `TD-TC-048897.step2.completion.json`, `TD-TC-048897.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048897.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567656913702240`**<br>• **Card Discretionary Block Data** = **`29101013010285667110`**<br>• **Encrypted PIN Block Data** = **`6FAE4C1C6103CB31B8D2ADD9D3D312FA2819`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048897.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567656913702240`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488971`**<br>• **Approval Number** = **`NCBV1A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-048897.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`PD80YO5M`**<br>• **Software Version** = **`GKG87QWH`**<br>• **Firmware Version** = **`UZ2CSEPT`**<br>• **Sequence Number** = **`488972`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture<br><br>**Check by hand:** step 3, [TD-TC-048897.step3.totals.json line 5](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data/TD-TC-048897.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-048797 → TD-TC-048797.step1.purchase.json, TD-TC-048797.step2.reversal.json<br>TC-048798 → TD-TC-048798.step1.purchase.json, TD-TC-048798.step2.timeout-reversal.json<br>TC-048799 → TD-TC-048799.step1.purchase.json, TD-TC-048799.step2.timeout-reversal.json<br>TC-048800 → TD-TC-048800.step1.purchase.json, TD-TC-048800.step2.timeout-reversal.json<br>TC-048804 → TD-TC-048804.step1.purchase.json, TD-TC-048804.step2.timeout-reversal.json, TD-TC-048804.step3.timeout-reversal.json<br>TC-048805 → TD-TC-048805.step1.purchase.json, TD-TC-048805.step2.timeout-reversal.json<br>TC-048814 → TD-TC-048814.step1.purchase.json, TD-TC-048814.step2.reversal.json<br>TC-048815 → TD-TC-048815.step1.purchase.json, TD-TC-048815.step2.reversal.json<br>TC-048816 → TD-TC-048816.step1.purchase.json, TD-TC-048816.step2.timeout-reversal.json<br>TC-048817 → TD-TC-048817.step1.purchase.json, TD-TC-048817.step2.timeout-reversal.json<br>TC-048818 → TD-TC-048818.step1.purchase.json, TD-TC-048818.step2.timeout-reversal.json<br>TC-048822 → TD-TC-048822.step1.purchase.json, TD-TC-048822.step2.timeout-reversal.json, TD-TC-048822.step3.timeout-reversal.json<br>TC-048823 → TD-TC-048823.step1.purchase.json, TD-TC-048823.step2.timeout-reversal.json<br>TC-048832 → TD-TC-048832.step1.purchase.json, TD-TC-048832.step2.reversal.json<br>TC-048833 → TD-TC-048833.step1.purchase.json, TD-TC-048833.step2.reversal.json<br>TC-048834 → TD-TC-048834.step1.purchase.json, TD-TC-048834.step2.timeout-reversal.json<br>TC-048835 → TD-TC-048835.step1.purchase.json, TD-TC-048835.step2.timeout-reversal.json<br>TC-048836 → TD-TC-048836.step1.purchase.json, TD-TC-048836.step2.timeout-reversal.json<br>TC-048840 → TD-TC-048840.step1.purchase.json, TD-TC-048840.step2.timeout-reversal.json, TD-TC-048840.step3.timeout-reversal.json<br>TC-048841 → TD-TC-048841.step1.purchase.json, TD-TC-048841.step2.timeout-reversal.json<br>TC-048850 → TD-TC-048850.step1.purchase.json, TD-TC-048850.step2.reversal.json<br>TC-048851 → TD-TC-048851.step1.purchase.json, TD-TC-048851.step2.reversal.json<br>TC-048852 → TD-TC-048852.step1.purchase.json, TD-TC-048852.step2.timeout-reversal.json<br>TC-048853 → TD-TC-048853.step1.purchase.json, TD-TC-048853.step2.timeout-reversal.json<br>TC-048854 → TD-TC-048854.step1.purchase.json, TD-TC-048854.step2.timeout-reversal.json<br>TC-048858 → TD-TC-048858.step1.purchase.json, TD-TC-048858.step2.timeout-reversal.json, TD-TC-048858.step3.timeout-reversal.json<br>TC-048859 → TD-TC-048859.step1.purchase.json, TD-TC-048859.step2.timeout-reversal.json<br>TC-048883 → TD-TC-048883.step1.auth-only.json, TD-TC-048883.step2.cancellation.json<br>TC-048884 → TD-TC-048884.step1.auth-only.json, TD-TC-048884.step2.cancellation.json<br>TC-048885 → TD-TC-048885.step1.auth-only.json, TD-TC-048885.step2.completion.json<br>TC-048886 → TD-TC-048886.step1.auth-only.json, TD-TC-048886.step2.completion.json<br>TC-048895 → TD-TC-048895.step1.auth-only.json, TD-TC-048895.step2.cancellation.json, TD-TC-048895.step3.cancellation.json<br>TC-048899 → TD-TC-048899.step1.auth-only.json, TD-TC-048899.step2.completion.json<br>TC-048906 → TD-TC-048906.json<br>TC-048922 → TD-TC-048922.step1.auth-only.json, TD-TC-048922.step2.cancellation.json<br>TC-048923 → TD-TC-048923.step1.auth-only.json, TD-TC-048923.step2.cancellation.json<br>TC-048924 → TD-TC-048924.step1.auth-only.json, TD-TC-048924.step2.completion.json<br>TC-048925 → TD-TC-048925.step1.auth-only.json, TD-TC-048925.step2.completion.json<br>TC-048934 → TD-TC-048934.step1.auth-only.json, TD-TC-048934.step2.cancellation.json, TD-TC-048934.step3.cancellation.json<br>TC-048938 → TD-TC-048938.step1.auth-only.json, TD-TC-048938.step2.completion.json<br>TC-048957 → TD-TC-048957.step1.auth-only.json, TD-TC-048957.step2.cancellation.json<br>TC-048958 → TD-TC-048958.step1.auth-only.json, TD-TC-048958.step2.cancellation.json<br>TC-048959 → TD-TC-048959.step1.auth-only.json, TD-TC-048959.step2.completion.json<br>TC-048960 → TD-TC-048960.step1.auth-only.json, TD-TC-048960.step2.completion.json<br>TC-048969 → TD-TC-048969.step1.auth-only.json, TD-TC-048969.step2.cancellation.json, TD-TC-048969.step3.cancellation.json<br>TC-048973 → TD-TC-048973.step1.auth-only.json, TD-TC-048973.step2.completion.json<br>TC-048992 → TD-TC-048992.step1.auth-only.json, TD-TC-048992.step2.cancellation.json<br>TC-048993 → TD-TC-048993.step1.auth-only.json, TD-TC-048993.step2.cancellation.json<br>TC-048994 → TD-TC-048994.step1.auth-only.json, TD-TC-048994.step2.completion.json<br>TC-048995 → TD-TC-048995.step1.auth-only.json, TD-TC-048995.step2.completion.json<br>TC-049004 → TD-TC-049004.step1.auth-only.json, TD-TC-049004.step2.cancellation.json, TD-TC-049004.step3.cancellation.json<br>TC-049008 → TD-TC-049008.step1.auth-only.json, TD-TC-049008.step2.completion.json<br>TC-049015 → TD-TC-049015.step1.return.json, TD-TC-049015.step2.void-return.json<br>TC-049016 → TD-TC-049016.step1.return.json, TD-TC-049016.step2.void-return.json<br>TC-049018 → TD-TC-049018.step1.return.json, TD-TC-049018.step2.void-return.json, TD-TC-049018.step3.void-return.json<br>TC-049024 → TD-TC-049024.step1.return.json, TD-TC-049024.step2.void-return.json<br>TC-049025 → TD-TC-049025.step1.return.json, TD-TC-049025.step2.void-return.json<br>TC-049027 → TD-TC-049027.step1.return.json, TD-TC-049027.step2.void-return.json, TD-TC-049027.step3.void-return.json<br>TC-049033 → TD-TC-049033.step1.return.json, TD-TC-049033.step2.void-return.json<br>TC-049034 → TD-TC-049034.step1.return.json, TD-TC-049034.step2.void-return.json<br>TC-049036 → TD-TC-049036.step1.return.json, TD-TC-049036.step2.void-return.json, TD-TC-049036.step3.void-return.json<br>TC-049042 → TD-TC-049042.step1.return.json, TD-TC-049042.step2.void-return.json<br>TC-049043 → TD-TC-049043.step1.return.json, TD-TC-049043.step2.void-return.json<br>TC-049045 → TD-TC-049045.step1.return.json, TD-TC-049045.step2.void-return.json, TD-TC-049045.step3.void-return.json<br>TC-049075 → TD-TC-049075.step1.purchase.json, TD-TC-049075.step2.reversal.json, TD-TC-049075.step3.reversal.json<br>TC-049077 → TD-TC-049077.step1.purchase.json, TD-TC-049077.step2.reversal.json, TD-TC-049077.step3.reversal.json<br>TC-049079 → TD-TC-049079.step1.purchase.json, TD-TC-049079.step2.reversal.json, TD-TC-049079.step3.reversal.json<br>TC-049081 → TD-TC-049081.step1.purchase.json, TD-TC-049081.step2.reversal.json, TD-TC-049081.step3.reversal.json<br>TC-049100 → TD-TC-049100.json<br>TC-049101 → TD-TC-049101.json<br>TC-049102 → TD-TC-049102.json<br>TC-049104 → TD-TC-049104.json<br>TC-049106 → TD-TC-049106.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-048796.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048797** (BR90_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048797.step1.purchase.json`, `TD-TC-048797.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048797.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560914056547279`**<br>• **Card Discretionary Block Data** = **`30101014324480035010`**<br>• **Encrypted PIN Block Data** = **`66F60FFC8F5FDA3BF785630ACAF1D5EBDBB0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`487971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048797.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560914056547279`**<br>• **Card Discretionary Block Data** = **`3010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`487971`**<br>• **Approval Number** = **`J0DRBU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-048797.step1.purchase.json line 10](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data/TD-TC-048797.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-049101 → TD-TC-049101.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049101** (BR90_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-049101.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5562626565512713`**<br>• **Card Discretionary Block Data** = **`28061011569206095810`**<br>• **Encrypted PIN Block Data** = **`430EB1339D6A00D88CD9E51D2C307BA024A0`**<br>• **Sequence Number** = **`491011`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-049101.json line 27](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data/TD-TC-049101.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-048795 → TD-TC-048795.json<br>TC-048801 → TD-TC-048801.json<br>TC-048802 → TD-TC-048802.step1.purchase.json, TD-TC-048802.step2.reversal.json<br>TC-048803 → TD-TC-048803.step1.purchase.json, TD-TC-048803.step2.timeout-reversal.json<br>TC-048806 → TD-TC-048806.step1.purchase.json, TD-TC-048806.step2.timeout-reversal.json<br>TC-048807 → TD-TC-048807.step1.purchase.json, TD-TC-048807.step2.timeout-reversal.json<br>TC-048808 → TD-TC-048808.step1.purchase.json, TD-TC-048808.step2.timeout-reversal.json, TD-TC-048808.step3.timeout-reversal.json, TD-TC-048808.step4.timeout-reversal.json<br>TC-048809 → TD-TC-048809.step1.purchase.json, TD-TC-048809.step2.reversal.json, TD-TC-048809.step3.totals.json<br>TC-048810 → TD-TC-048810.step1.purchase.json, TD-TC-048810.step2.totals.json<br>TC-048813 → TD-TC-048813.json<br>TC-048819 → TD-TC-048819.json<br>TC-048820 → TD-TC-048820.step1.purchase.json, TD-TC-048820.step2.reversal.json<br>TC-048821 → TD-TC-048821.step1.purchase.json, TD-TC-048821.step2.timeout-reversal.json<br>TC-048824 → TD-TC-048824.step1.purchase.json, TD-TC-048824.step2.timeout-reversal.json<br>TC-048825 → TD-TC-048825.step1.purchase.json, TD-TC-048825.step2.timeout-reversal.json<br>TC-048826 → TD-TC-048826.step1.purchase.json, TD-TC-048826.step2.timeout-reversal.json, TD-TC-048826.step3.timeout-reversal.json, TD-TC-048826.step4.timeout-reversal.json<br>TC-048827 → TD-TC-048827.step1.purchase.json, TD-TC-048827.step2.reversal.json, TD-TC-048827.step3.totals.json<br>TC-048828 → TD-TC-048828.step1.purchase.json, TD-TC-048828.step2.totals.json<br>TC-048831 → TD-TC-048831.json<br>TC-048837 → TD-TC-048837.json<br>TC-048838 → TD-TC-048838.step1.purchase.json, TD-TC-048838.step2.reversal.json<br>TC-048839 → TD-TC-048839.step1.purchase.json, TD-TC-048839.step2.timeout-reversal.json<br>TC-048842 → TD-TC-048842.step1.purchase.json, TD-TC-048842.step2.timeout-reversal.json<br>TC-048843 → TD-TC-048843.step1.purchase.json, TD-TC-048843.step2.timeout-reversal.json<br>TC-048844 → TD-TC-048844.step1.purchase.json, TD-TC-048844.step2.timeout-reversal.json, TD-TC-048844.step3.timeout-reversal.json, TD-TC-048844.step4.timeout-reversal.json<br>TC-048845 → TD-TC-048845.step1.purchase.json, TD-TC-048845.step2.reversal.json, TD-TC-048845.step3.totals.json<br>TC-048846 → TD-TC-048846.step1.purchase.json, TD-TC-048846.step2.totals.json<br>TC-048849 → TD-TC-048849.json<br>TC-048855 → TD-TC-048855.json<br>TC-048856 → TD-TC-048856.step1.purchase.json, TD-TC-048856.step2.reversal.json<br>TC-048857 → TD-TC-048857.step1.purchase.json, TD-TC-048857.step2.timeout-reversal.json<br>TC-048860 → TD-TC-048860.step1.purchase.json, TD-TC-048860.step2.timeout-reversal.json<br>TC-048861 → TD-TC-048861.step1.purchase.json, TD-TC-048861.step2.timeout-reversal.json<br>TC-048862 → TD-TC-048862.step1.purchase.json, TD-TC-048862.step2.timeout-reversal.json, TD-TC-048862.step3.timeout-reversal.json, TD-TC-048862.step4.timeout-reversal.json<br>TC-048863 → TD-TC-048863.step1.purchase.json, TD-TC-048863.step2.reversal.json, TD-TC-048863.step3.totals.json<br>TC-048864 → TD-TC-048864.step1.purchase.json, TD-TC-048864.step2.totals.json<br>TC-048867 → TD-TC-048867.step1.auth-only.json, TD-TC-048867.step2.cancellation.json<br>TC-048868 → TD-TC-048868.step1.auth-only.json, TD-TC-048868.step2.completion.json<br>TC-048869 → TD-TC-048869.json<br>TC-048871 → TD-TC-048871.json<br>TC-048872 → TD-TC-048872.json<br>TC-048873 → TD-TC-048873.json<br>TC-048874 → TD-TC-048874.json<br>TC-048875 → TD-TC-048875.json<br>TC-048877 → TD-TC-048877.json<br>TC-048878 → TD-TC-048878.json<br>TC-048879 → TD-TC-048879.json<br>TC-048880 → TD-TC-048880.json<br>TC-048887 → TD-TC-048887.json<br>TC-048889 → TD-TC-048889.step1.auth-only.json, TD-TC-048889.step2.cancellation.json<br>TC-048890 → TD-TC-048890.step1.auth-only.json, TD-TC-048890.step2.completion.json<br>TC-048891 → TD-TC-048891.step1.auth-only.json, TD-TC-048891.step2.completion.json, TD-TC-048891.step3.reversal.json<br>TC-048892 → TD-TC-048892.step1.auth-only.json, TD-TC-048892.step2.completion.json, TD-TC-048892.step3.timeout-reversal.json<br>TC-048893 → TD-TC-048893.step1.auth-only.json, TD-TC-048893.step2.completion.json<br>TC-048894 → TD-TC-048894.step1.auth-only.json, TD-TC-048894.step2.completion.json<br>TC-048896 → TD-TC-048896.step1.auth-only.json, TD-TC-048896.step2.cancellation.json, TD-TC-048896.step3.totals.json<br>TC-048897 → TD-TC-048897.step1.auth-only.json, TD-TC-048897.step2.completion.json, TD-TC-048897.step3.totals.json<br>TC-048898 → TD-TC-048898.step1.auth-only.json, TD-TC-048898.step2.totals.json<br>TC-048900 → TD-TC-048900.json<br>TC-048901 → TD-TC-048901.json<br>TC-048904 → TD-TC-048904.json<br>TC-048905 → TD-TC-048905.json<br>TC-048907 → TD-TC-048907.json<br>TC-048908 → TD-TC-048908.json<br>TC-048910 → TD-TC-048910.json<br>TC-048911 → TD-TC-048911.json<br>TC-048912 → TD-TC-048912.json<br>TC-048913 → TD-TC-048913.json<br>TC-048914 → TD-TC-048914.json<br>TC-048916 → TD-TC-048916.json<br>TC-048917 → TD-TC-048917.json<br>TC-048918 → TD-TC-048918.json<br>TC-048919 → TD-TC-048919.json<br>TC-048926 → TD-TC-048926.json<br>TC-048928 → TD-TC-048928.step1.auth-only.json, TD-TC-048928.step2.cancellation.json<br>TC-048929 → TD-TC-048929.step1.auth-only.json, TD-TC-048929.step2.completion.json<br>TC-048930 → TD-TC-048930.step1.auth-only.json, TD-TC-048930.step2.completion.json, TD-TC-048930.step3.reversal.json<br>TC-048931 → TD-TC-048931.step1.auth-only.json, TD-TC-048931.step2.completion.json, TD-TC-048931.step3.timeout-reversal.json<br>TC-048932 → TD-TC-048932.step1.auth-only.json, TD-TC-048932.step2.completion.json<br>TC-048933 → TD-TC-048933.step1.auth-only.json, TD-TC-048933.step2.completion.json<br>TC-048935 → TD-TC-048935.step1.auth-only.json, TD-TC-048935.step2.cancellation.json, TD-TC-048935.step3.totals.json<br>TC-048936 → TD-TC-048936.step1.auth-only.json, TD-TC-048936.step2.completion.json, TD-TC-048936.step3.totals.json<br>TC-048937 → TD-TC-048937.step1.auth-only.json, TD-TC-048937.step2.totals.json<br>TC-048939 → TD-TC-048939.json<br>TC-048940 → TD-TC-048940.json<br>TC-048943 → TD-TC-048943.json<br>TC-048945 → TD-TC-048945.json<br>TC-048946 → TD-TC-048946.json<br>TC-048947 → TD-TC-048947.json<br>TC-048948 → TD-TC-048948.json<br>TC-048949 → TD-TC-048949.json<br>TC-048951 → TD-TC-048951.json<br>TC-048952 → TD-TC-048952.json<br>TC-048953 → TD-TC-048953.json<br>TC-048954 → TD-TC-048954.json<br>TC-048961 → TD-TC-048961.json<br>TC-048963 → TD-TC-048963.step1.auth-only.json, TD-TC-048963.step2.cancellation.json<br>TC-048964 → TD-TC-048964.step1.auth-only.json, TD-TC-048964.step2.completion.json<br>TC-048965 → TD-TC-048965.step1.auth-only.json, TD-TC-048965.step2.completion.json, TD-TC-048965.step3.reversal.json<br>TC-048966 → TD-TC-048966.step1.auth-only.json, TD-TC-048966.step2.completion.json, TD-TC-048966.step3.timeout-reversal.json<br>TC-048967 → TD-TC-048967.step1.auth-only.json, TD-TC-048967.step2.completion.json<br>TC-048968 → TD-TC-048968.step1.auth-only.json, TD-TC-048968.step2.completion.json<br>TC-048970 → TD-TC-048970.step1.auth-only.json, TD-TC-048970.step2.cancellation.json, TD-TC-048970.step3.totals.json<br>TC-048971 → TD-TC-048971.step1.auth-only.json, TD-TC-048971.step2.completion.json, TD-TC-048971.step3.totals.json<br>TC-048972 → TD-TC-048972.step1.auth-only.json, TD-TC-048972.step2.totals.json<br>TC-048974 → TD-TC-048974.json<br>TC-048975 → TD-TC-048975.json<br>TC-048978 → TD-TC-048978.json<br>TC-048980 → TD-TC-048980.json<br>TC-048981 → TD-TC-048981.json<br>TC-048982 → TD-TC-048982.json<br>TC-048983 → TD-TC-048983.json<br>TC-048984 → TD-TC-048984.json<br>TC-048986 → TD-TC-048986.json<br>TC-048987 → TD-TC-048987.json<br>TC-048988 → TD-TC-048988.json<br>TC-048989 → TD-TC-048989.json<br>TC-048996 → TD-TC-048996.json<br>TC-048998 → TD-TC-048998.step1.auth-only.json, TD-TC-048998.step2.cancellation.json<br>TC-048999 → TD-TC-048999.step1.auth-only.json, TD-TC-048999.step2.completion.json<br>TC-049000 → TD-TC-049000.step1.auth-only.json, TD-TC-049000.step2.completion.json, TD-TC-049000.step3.reversal.json<br>TC-049001 → TD-TC-049001.step1.auth-only.json, TD-TC-049001.step2.completion.json, TD-TC-049001.step3.timeout-reversal.json<br>TC-049002 → TD-TC-049002.step1.auth-only.json, TD-TC-049002.step2.completion.json<br>TC-049003 → TD-TC-049003.step1.auth-only.json, TD-TC-049003.step2.completion.json<br>TC-049005 → TD-TC-049005.step1.auth-only.json, TD-TC-049005.step2.cancellation.json, TD-TC-049005.step3.totals.json<br>TC-049006 → TD-TC-049006.step1.auth-only.json, TD-TC-049006.step2.completion.json, TD-TC-049006.step3.totals.json<br>TC-049007 → TD-TC-049007.step1.auth-only.json, TD-TC-049007.step2.totals.json<br>TC-049009 → TD-TC-049009.json<br>TC-049010 → TD-TC-049010.json<br>TC-049013 → TD-TC-049013.step1.return.json, TD-TC-049013.step2.void-return.json<br>TC-049014 → TD-TC-049014.json<br>TC-049017 → TD-TC-049017.step1.return.json, TD-TC-049017.step2.void-return.json<br>TC-049019 → TD-TC-049019.step1.return.json, TD-TC-049019.step2.void-return.json, TD-TC-049019.step3.totals.json<br>TC-049020 → TD-TC-049020.step1.return.json, TD-TC-049020.step2.totals.json<br>TC-049023 → TD-TC-049023.json<br>TC-049026 → TD-TC-049026.step1.return.json, TD-TC-049026.step2.void-return.json<br>TC-049028 → TD-TC-049028.step1.return.json, TD-TC-049028.step2.void-return.json, TD-TC-049028.step3.totals.json<br>TC-049029 → TD-TC-049029.step1.return.json, TD-TC-049029.step2.totals.json<br>TC-049032 → TD-TC-049032.json<br>TC-049035 → TD-TC-049035.step1.return.json, TD-TC-049035.step2.void-return.json<br>TC-049037 → TD-TC-049037.step1.return.json, TD-TC-049037.step2.void-return.json, TD-TC-049037.step3.totals.json<br>TC-049038 → TD-TC-049038.step1.return.json, TD-TC-049038.step2.totals.json<br>TC-049041 → TD-TC-049041.json<br>TC-049044 → TD-TC-049044.step1.return.json, TD-TC-049044.step2.void-return.json<br>TC-049046 → TD-TC-049046.step1.return.json, TD-TC-049046.step2.void-return.json, TD-TC-049046.step3.totals.json<br>TC-049047 → TD-TC-049047.step1.return.json, TD-TC-049047.step2.totals.json<br>TC-049050 → TD-TC-049050.json<br>TC-049051 → TD-TC-049051.step1.balance-inquiry.json, TD-TC-049051.step2.totals.json<br>TC-049054 → TD-TC-049054.json<br>TC-049055 → TD-TC-049055.step1.balance-inquiry.json, TD-TC-049055.step2.totals.json<br>TC-049058 → TD-TC-049058.json<br>TC-049059 → TD-TC-049059.step1.balance-inquiry.json, TD-TC-049059.step2.totals.json<br>TC-049062 → TD-TC-049062.json<br>TC-049063 → TD-TC-049063.step1.balance-inquiry.json, TD-TC-049063.step2.totals.json<br>TC-049066 → TD-TC-049066.json<br>TC-049067 → TD-TC-049067.json<br>TC-049068 → TD-TC-049068.json<br>TC-049069 → TD-TC-049069.json<br>TC-049070 → TD-TC-049070.json<br>TC-049071 → TD-TC-049071.json<br>TC-049072 → TD-TC-049072.json<br>TC-049073 → TD-TC-049073.json<br>TC-049074 → TD-TC-049074.json<br>TC-049076 → TD-TC-049076.json<br>TC-049078 → TD-TC-049078.json<br>TC-049080 → TD-TC-049080.json<br>TC-049082 → TD-TC-049082.json<br>TC-049084 → TD-TC-049084.json<br>TC-049086 → TD-TC-049086.json<br>TC-049088 → TD-TC-049088.json<br>TC-049090 → TD-TC-049090.json<br>TC-049091 → TD-TC-049091.json<br>TC-049092 → TD-TC-049092.json<br>TC-049093 → TD-TC-049093.json<br>TC-049094 → TD-TC-049094.json<br>TC-049095 → TD-TC-049095.json<br>TC-049096 → TD-TC-049096.json<br>TC-049097 → TD-TC-049097.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-048794.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048795** (BR90_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-048795.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533106210325296`**<br>• **Card Discretionary Block Data** = **`27061018137350662610`**<br>• **Encrypted PIN Block Data** = **`34D8F3D3F3A857BCB9154BCBE2D37CE77B77`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`487951`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-048795.json line 10](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data/TD-TC-048795.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-048810 → TD-TC-048810.step1.purchase.json, TD-TC-048810.step2.totals.json<br>TC-048828 → TD-TC-048828.step1.purchase.json, TD-TC-048828.step2.totals.json<br>TC-048846 → TD-TC-048846.step1.purchase.json, TD-TC-048846.step2.totals.json<br>TC-048864 → TD-TC-048864.step1.purchase.json, TD-TC-048864.step2.totals.json<br>TC-048897 → TD-TC-048897.step1.auth-only.json, TD-TC-048897.step2.completion.json, TD-TC-048897.step3.totals.json<br>TC-048898 → TD-TC-048898.step1.auth-only.json, TD-TC-048898.step2.totals.json<br>TC-048936 → TD-TC-048936.step1.auth-only.json, TD-TC-048936.step2.completion.json, TD-TC-048936.step3.totals.json<br>TC-048937 → TD-TC-048937.step1.auth-only.json, TD-TC-048937.step2.totals.json<br>TC-048971 → TD-TC-048971.step1.auth-only.json, TD-TC-048971.step2.completion.json, TD-TC-048971.step3.totals.json<br>TC-048972 → TD-TC-048972.step1.auth-only.json, TD-TC-048972.step2.totals.json<br>TC-049006 → TD-TC-049006.step1.auth-only.json, TD-TC-049006.step2.completion.json, TD-TC-049006.step3.totals.json<br>TC-049007 → TD-TC-049007.step1.auth-only.json, TD-TC-049007.step2.totals.json<br>TC-049019 → TD-TC-049019.step1.return.json, TD-TC-049019.step2.void-return.json, TD-TC-049019.step3.totals.json<br>TC-049020 → TD-TC-049020.step1.return.json, TD-TC-049020.step2.totals.json<br>TC-049028 → TD-TC-049028.step1.return.json, TD-TC-049028.step2.void-return.json, TD-TC-049028.step3.totals.json<br>TC-049029 → TD-TC-049029.step1.return.json, TD-TC-049029.step2.totals.json<br>TC-049037 → TD-TC-049037.step1.return.json, TD-TC-049037.step2.void-return.json, TD-TC-049037.step3.totals.json<br>TC-049038 → TD-TC-049038.step1.return.json, TD-TC-049038.step2.totals.json<br>TC-049046 → TD-TC-049046.step1.return.json, TD-TC-049046.step2.void-return.json, TD-TC-049046.step3.totals.json<br>TC-049047 → TD-TC-049047.step1.return.json, TD-TC-049047.step2.totals.json<br>TC-049051 → TD-TC-049051.step1.balance-inquiry.json, TD-TC-049051.step2.totals.json<br>TC-049055 → TD-TC-049055.step1.balance-inquiry.json, TD-TC-049055.step2.totals.json<br>TC-049059 → TD-TC-049059.step1.balance-inquiry.json, TD-TC-049059.step2.totals.json<br>TC-049063 → TD-TC-049063.step1.balance-inquiry.json, TD-TC-049063.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'DB  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048810** (BR90_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-048810.step1.purchase.json`, `TD-TC-048810.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048810.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5564162234550668`**<br>• **Card Discretionary Block Data** = **`27111019234400424510`**<br>• **Encrypted PIN Block Data** = **`A359B16617C71B4A2720F98D69C99DBDC97E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048810.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`0Z9L69D5`**<br>• **Software Version** = **`UVR9VSXK`**<br>• **Firmware Version** = **`V4EC3SK5`**<br>• **Sequence Number** = **`488102`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-048810.step2.totals.json line 20](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_data/TD-TC-048810.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-048802 → TD-TC-048802.step1.purchase.json, TD-TC-048802.step2.reversal.json<br>TC-048803 → TD-TC-048803.step1.purchase.json, TD-TC-048803.step2.timeout-reversal.json<br>TC-048804 → TD-TC-048804.step1.purchase.json, TD-TC-048804.step2.timeout-reversal.json, TD-TC-048804.step3.timeout-reversal.json<br>TC-048806 → TD-TC-048806.step1.purchase.json, TD-TC-048806.step2.timeout-reversal.json<br>TC-048807 → TD-TC-048807.step1.purchase.json, TD-TC-048807.step2.timeout-reversal.json<br>TC-048808 → TD-TC-048808.step1.purchase.json, TD-TC-048808.step2.timeout-reversal.json, TD-TC-048808.step3.timeout-reversal.json, TD-TC-048808.step4.timeout-reversal.json<br>TC-048809 → TD-TC-048809.step1.purchase.json, TD-TC-048809.step2.reversal.json, TD-TC-048809.step3.totals.json<br>TC-048820 → TD-TC-048820.step1.purchase.json, TD-TC-048820.step2.reversal.json<br>TC-048821 → TD-TC-048821.step1.purchase.json, TD-TC-048821.step2.timeout-reversal.json<br>TC-048822 → TD-TC-048822.step1.purchase.json, TD-TC-048822.step2.timeout-reversal.json, TD-TC-048822.step3.timeout-reversal.json<br>TC-048824 → TD-TC-048824.step1.purchase.json, TD-TC-048824.step2.timeout-reversal.json<br>TC-048825 → TD-TC-048825.step1.purchase.json, TD-TC-048825.step2.timeout-reversal.json<br>TC-048826 → TD-TC-048826.step1.purchase.json, TD-TC-048826.step2.timeout-reversal.json, TD-TC-048826.step3.timeout-reversal.json, TD-TC-048826.step4.timeout-reversal.json<br>TC-048827 → TD-TC-048827.step1.purchase.json, TD-TC-048827.step2.reversal.json, TD-TC-048827.step3.totals.json<br>TC-048838 → TD-TC-048838.step1.purchase.json, TD-TC-048838.step2.reversal.json<br>TC-048839 → TD-TC-048839.step1.purchase.json, TD-TC-048839.step2.timeout-reversal.json<br>TC-048840 → TD-TC-048840.step1.purchase.json, TD-TC-048840.step2.timeout-reversal.json, TD-TC-048840.step3.timeout-reversal.json<br>TC-048842 → TD-TC-048842.step1.purchase.json, TD-TC-048842.step2.timeout-reversal.json<br>TC-048843 → TD-TC-048843.step1.purchase.json, TD-TC-048843.step2.timeout-reversal.json<br>TC-048844 → TD-TC-048844.step1.purchase.json, TD-TC-048844.step2.timeout-reversal.json, TD-TC-048844.step3.timeout-reversal.json, TD-TC-048844.step4.timeout-reversal.json<br>TC-048845 → TD-TC-048845.step1.purchase.json, TD-TC-048845.step2.reversal.json, TD-TC-048845.step3.totals.json<br>TC-048856 → TD-TC-048856.step1.purchase.json, TD-TC-048856.step2.reversal.json<br>TC-048857 → TD-TC-048857.step1.purchase.json, TD-TC-048857.step2.timeout-reversal.json<br>TC-048858 → TD-TC-048858.step1.purchase.json, TD-TC-048858.step2.timeout-reversal.json, TD-TC-048858.step3.timeout-reversal.json<br>TC-048860 → TD-TC-048860.step1.purchase.json, TD-TC-048860.step2.timeout-reversal.json<br>TC-048861 → TD-TC-048861.step1.purchase.json, TD-TC-048861.step2.timeout-reversal.json<br>TC-048862 → TD-TC-048862.step1.purchase.json, TD-TC-048862.step2.timeout-reversal.json, TD-TC-048862.step3.timeout-reversal.json, TD-TC-048862.step4.timeout-reversal.json<br>TC-048863 → TD-TC-048863.step1.purchase.json, TD-TC-048863.step2.reversal.json, TD-TC-048863.step3.totals.json<br>TC-048867 → TD-TC-048867.step1.auth-only.json, TD-TC-048867.step2.cancellation.json<br>TC-048889 → TD-TC-048889.step1.auth-only.json, TD-TC-048889.step2.cancellation.json<br>TC-048891 → TD-TC-048891.step1.auth-only.json, TD-TC-048891.step2.completion.json, TD-TC-048891.step3.reversal.json<br>TC-048892 → TD-TC-048892.step1.auth-only.json, TD-TC-048892.step2.completion.json, TD-TC-048892.step3.timeout-reversal.json<br>TC-048895 → TD-TC-048895.step1.auth-only.json, TD-TC-048895.step2.cancellation.json, TD-TC-048895.step3.cancellation.json<br>TC-048896 → TD-TC-048896.step1.auth-only.json, TD-TC-048896.step2.cancellation.json, TD-TC-048896.step3.totals.json<br>TC-048907 → TD-TC-048907.json<br>TC-048928 → TD-TC-048928.step1.auth-only.json, TD-TC-048928.step2.cancellation.json<br>TC-048930 → TD-TC-048930.step1.auth-only.json, TD-TC-048930.step2.completion.json, TD-TC-048930.step3.reversal.json<br>TC-048931 → TD-TC-048931.step1.auth-only.json, TD-TC-048931.step2.completion.json, TD-TC-048931.step3.timeout-reversal.json<br>TC-048934 → TD-TC-048934.step1.auth-only.json, TD-TC-048934.step2.cancellation.json, TD-TC-048934.step3.cancellation.json<br>TC-048935 → TD-TC-048935.step1.auth-only.json, TD-TC-048935.step2.cancellation.json, TD-TC-048935.step3.totals.json<br>TC-048963 → TD-TC-048963.step1.auth-only.json, TD-TC-048963.step2.cancellation.json<br>TC-048965 → TD-TC-048965.step1.auth-only.json, TD-TC-048965.step2.completion.json, TD-TC-048965.step3.reversal.json<br>TC-048966 → TD-TC-048966.step1.auth-only.json, TD-TC-048966.step2.completion.json, TD-TC-048966.step3.timeout-reversal.json<br>TC-048969 → TD-TC-048969.step1.auth-only.json, TD-TC-048969.step2.cancellation.json, TD-TC-048969.step3.cancellation.json<br>TC-048970 → TD-TC-048970.step1.auth-only.json, TD-TC-048970.step2.cancellation.json, TD-TC-048970.step3.totals.json<br>TC-048998 → TD-TC-048998.step1.auth-only.json, TD-TC-048998.step2.cancellation.json<br>TC-049000 → TD-TC-049000.step1.auth-only.json, TD-TC-049000.step2.completion.json, TD-TC-049000.step3.reversal.json<br>TC-049001 → TD-TC-049001.step1.auth-only.json, TD-TC-049001.step2.completion.json, TD-TC-049001.step3.timeout-reversal.json<br>TC-049004 → TD-TC-049004.step1.auth-only.json, TD-TC-049004.step2.cancellation.json, TD-TC-049004.step3.cancellation.json<br>TC-049005 → TD-TC-049005.step1.auth-only.json, TD-TC-049005.step2.cancellation.json, TD-TC-049005.step3.totals.json<br>TC-049013 → TD-TC-049013.step1.return.json, TD-TC-049013.step2.void-return.json<br>TC-049014 → TD-TC-049014.json<br>TC-049015 → TD-TC-049015.step1.return.json, TD-TC-049015.step2.void-return.json<br>TC-049016 → TD-TC-049016.step1.return.json, TD-TC-049016.step2.void-return.json<br>TC-049017 → TD-TC-049017.step1.return.json, TD-TC-049017.step2.void-return.json<br>TC-049018 → TD-TC-049018.step1.return.json, TD-TC-049018.step2.void-return.json, TD-TC-049018.step3.void-return.json<br>TC-049019 → TD-TC-049019.step1.return.json, TD-TC-049019.step2.void-return.json, TD-TC-049019.step3.totals.json<br>TC-049020 → TD-TC-049020.step1.return.json, TD-TC-049020.step2.totals.json<br>TC-049023 → TD-TC-049023.json<br>TC-049024 → TD-TC-049024.step1.return.json, TD-TC-049024.step2.void-return.json<br>TC-049025 → TD-TC-049025.step1.return.json, TD-TC-049025.step2.void-return.json<br>TC-049026 → TD-TC-049026.step1.return.json, TD-TC-049026.step2.void-return.json<br>TC-049027 → TD-TC-049027.step1.return.json, TD-TC-049027.step2.void-return.json, TD-TC-049027.step3.void-return.json<br>TC-049028 → TD-TC-049028.step1.return.json, TD-TC-049028.step2.void-return.json, TD-TC-049028.step3.totals.json<br>TC-049029 → TD-TC-049029.step1.return.json, TD-TC-049029.step2.totals.json<br>TC-049032 → TD-TC-049032.json<br>TC-049033 → TD-TC-049033.step1.return.json, TD-TC-049033.step2.void-return.json<br>TC-049034 → TD-TC-049034.step1.return.json, TD-TC-049034.step2.void-return.json<br>TC-049035 → TD-TC-049035.step1.return.json, TD-TC-049035.step2.void-return.json<br>TC-049036 → TD-TC-049036.step1.return.json, TD-TC-049036.step2.void-return.json, TD-TC-049036.step3.void-return.json<br>TC-049037 → TD-TC-049037.step1.return.json, TD-TC-049037.step2.void-return.json, TD-TC-049037.step3.totals.json<br>TC-049038 → TD-TC-049038.step1.return.json, TD-TC-049038.step2.totals.json<br>TC-049041 → TD-TC-049041.json<br>TC-049042 → TD-TC-049042.step1.return.json, TD-TC-049042.step2.void-return.json<br>TC-049043 → TD-TC-049043.step1.return.json, TD-TC-049043.step2.void-return.json<br>TC-049044 → TD-TC-049044.step1.return.json, TD-TC-049044.step2.void-return.json<br>TC-049045 → TD-TC-049045.step1.return.json, TD-TC-049045.step2.void-return.json, TD-TC-049045.step3.void-return.json<br>TC-049046 → TD-TC-049046.step1.return.json, TD-TC-049046.step2.void-return.json, TD-TC-049046.step3.totals.json<br>TC-049047 → TD-TC-049047.step1.return.json, TD-TC-049047.step2.totals.json<br>TC-049050 → TD-TC-049050.json<br>TC-049051 → TD-TC-049051.step1.balance-inquiry.json, TD-TC-049051.step2.totals.json<br>TC-049054 → TD-TC-049054.json<br>TC-049055 → TD-TC-049055.step1.balance-inquiry.json, TD-TC-049055.step2.totals.json<br>TC-049058 → TD-TC-049058.json<br>TC-049059 → TD-TC-049059.step1.balance-inquiry.json, TD-TC-049059.step2.totals.json<br>TC-049062 → TD-TC-049062.json<br>TC-049063 → TD-TC-049063.step1.balance-inquiry.json, TD-TC-049063.step2.totals.json<br>TC-049075 → TD-TC-049075.step1.purchase.json, TD-TC-049075.step2.reversal.json, TD-TC-049075.step3.reversal.json<br>TC-049077 → TD-TC-049077.step1.purchase.json, TD-TC-049077.step2.reversal.json, TD-TC-049077.step3.reversal.json<br>TC-049079 → TD-TC-049079.step1.purchase.json, TD-TC-049079.step2.reversal.json, TD-TC-049079.step3.reversal.json<br>TC-049081 → TD-TC-049081.step1.purchase.json, TD-TC-049081.step2.reversal.json, TD-TC-049081.step3.reversal.json<br>TC-049090 → TD-TC-049090.json<br>TC-049091 → TD-TC-049091.json<br>TC-049092 → TD-TC-049092.json<br>TC-049093 → TD-TC-049093.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-048794.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048802** (BR90_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-048802.step1.purchase.json`, `TD-TC-048802.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048802.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5563496274998440`**<br>• **Card Discretionary Block Data** = **`29081018636498106910`**<br>• **Encrypted PIN Block Data** = **`78AA59ADFC9D2C07F3D6411199A3421C10AD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048802.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5563496274998440`**<br>• **Card Discretionary Block Data** = **`2908`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488021`**<br>• **Approval Number** = **`09CKDS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-048869 → TD-TC-048869.json<br>TC-048877 → TD-TC-048877.json<br>TC-048887 → TD-TC-048887.json<br>TC-048908 → TD-TC-048908.json<br>TC-048916 → TD-TC-048916.json<br>TC-048926 → TD-TC-048926.json<br>TC-048943 → TD-TC-048943.json<br>TC-048951 → TD-TC-048951.json<br>TC-048961 → TD-TC-048961.json<br>TC-048978 → TD-TC-048978.json<br>TC-048986 → TD-TC-048986.json<br>TC-048996 → TD-TC-048996.json<br>TC-049100 → TD-TC-049100.json<br>TC-049101 → TD-TC-049101.json<br>TC-049102 → TD-TC-049102.json<br>TC-049104 → TD-TC-049104.json<br>TC-049106 → TD-TC-049106.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048869** (BR90_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-048869.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560911019950590`**<br>• **Card Discretionary Block Data** = **`32011014641729429510`**<br>• **Encrypted PIN Block Data** = **`30030922C1E592BB4AC2DE6B216A0F265B55`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`488691`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/optis_omaha_cycle_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-048801`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-048801.json: Table 082 = 1942 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request.<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `b4c6d7c8`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048801** (BR90_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-048801.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `1942 on a single original request` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-048801.json: Table 082 = 1942 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-048794`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened the test case and its request: the reversal step states response_code value null and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `07cfa267`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048794** (BR90_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-048794.step1.purchase.json`, `TD-TC-048794.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened the test case and its request: the reversal step states response_code value null and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-048897`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): Opened the three legs: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** Clarify AO bucket treatment after the completion<br><br>**Recorded review:** `e58faffc`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048897** (BR90_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048897.step1.auth-only.json`, `TD-TC-048897.step2.completion.json`, `TD-TC-048897.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only the DB bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the three legs: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-049020`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `698970cb`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049020** (BR90_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-049020.step1.return.json`, `TD-TC-049020.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-048800 → TD-TC-048800.step1.purchase.json, TD-TC-048800.step2.timeout-reversal.json<br>TC-048815 → TD-TC-048815.step1.purchase.json, TD-TC-048815.step2.reversal.json<br>TC-048818 → TD-TC-048818.step1.purchase.json, TD-TC-048818.step2.timeout-reversal.json<br>TC-048833 → TD-TC-048833.step1.purchase.json, TD-TC-048833.step2.reversal.json<br>TC-048836 → TD-TC-048836.step1.purchase.json, TD-TC-048836.step2.timeout-reversal.json<br>TC-048851 → TD-TC-048851.step1.purchase.json, TD-TC-048851.step2.reversal.json<br>TC-048854 → TD-TC-048854.step1.purchase.json, TD-TC-048854.step2.timeout-reversal.json<br>TC-048884 → TD-TC-048884.step1.auth-only.json, TD-TC-048884.step2.cancellation.json<br>TC-048886 → TD-TC-048886.step1.auth-only.json, TD-TC-048886.step2.completion.json<br>TC-048923 → TD-TC-048923.step1.auth-only.json, TD-TC-048923.step2.cancellation.json<br>TC-048925 → TD-TC-048925.step1.auth-only.json, TD-TC-048925.step2.completion.json<br>TC-048958 → TD-TC-048958.step1.auth-only.json, TD-TC-048958.step2.cancellation.json<br>TC-048960 → TD-TC-048960.step1.auth-only.json, TD-TC-048960.step2.completion.json<br>TC-048993 → TD-TC-048993.step1.auth-only.json, TD-TC-048993.step2.cancellation.json<br>TC-048995 → TD-TC-048995.step1.auth-only.json, TD-TC-048995.step2.completion.json<br>TC-049016 → TD-TC-049016.step1.return.json, TD-TC-049016.step2.void-return.json<br>TC-049025 → TD-TC-049025.step1.return.json, TD-TC-049025.step2.void-return.json<br>TC-049034 → TD-TC-049034.step1.return.json, TD-TC-049034.step2.void-return.json<br>TC-049043 → TD-TC-049043.step1.return.json, TD-TC-049043.step2.void-return.json<br>TC-049102 → TD-TC-049102.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048800** (BR90_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048800.step1.purchase.json`, `TD-TC-048800.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-048800.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-048796`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `68a2bf4e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048796** (BR90_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048796.step1.purchase.json`, `TD-TC-048796.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-048906`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened the test case and TD-TC-048906.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.2.2 (debit, PDF p.95) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `8fbaed84`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048906** (BR90_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Optis (Omaha) Cycle Debit card (transaction not supported) → declined<br>**File:** `TD-TC-048906.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the test case and TD-TC-048906.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.2.2 (debit, PDF p.95) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-048794`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `def39ca0`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048794** (BR90_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-048794.step1.purchase.json`, `TD-TC-048794.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-048797`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened both legs of TC-048797: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** Environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `e73ca562`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optis_omaha_cycle_debit/Optis_(Omaha)_Cycle_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048797** (BR90_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048797.step1.purchase.json`, `TD-TC-048797.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both legs of TC-048797: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
