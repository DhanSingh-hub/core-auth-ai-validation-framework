# Run Set 30-11-2026: Defect Sheet (Wells Fargo Direct Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-60294e786d`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wells_fargo_direct_debit:main:20261201-160545-8b15f5` (status `finalized`)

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

**Main:** [Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md>) · easy-read: [Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md>)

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

8-11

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

12-14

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

8-11

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

12-14

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `wells_fargo_direct_debit@20261201-160545-8b15f5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-031967 → TD-TC-031967.step1.auth-only.json, TD-TC-031967.step2.completion.json, TD-TC-031967.step3.totals.json<br>TC-031968 → TD-TC-031968.step1.auth-only.json, TD-TC-031968.step2.totals.json<br>TC-032006 → TD-TC-032006.step1.auth-only.json, TD-TC-032006.step2.completion.json, TD-TC-032006.step3.totals.json<br>TC-032007 → TD-TC-032007.step1.auth-only.json, TD-TC-032007.step2.totals.json<br>TC-032041 → TD-TC-032041.step1.auth-only.json, TD-TC-032041.step2.completion.json, TD-TC-032041.step3.totals.json<br>TC-032042 → TD-TC-032042.step1.auth-only.json, TD-TC-032042.step2.totals.json<br>TC-032076 → TD-TC-032076.step1.auth-only.json, TD-TC-032076.step2.completion.json, TD-TC-032076.step3.totals.json<br>TC-032077 → TD-TC-032077.step1.auth-only.json, TD-TC-032077.step2.totals.json<br>TC-032089 → TD-TC-032089.step1.return.json, TD-TC-032089.step2.void-return.json, TD-TC-032089.step3.totals.json<br>TC-032098 → TD-TC-032098.step1.return.json, TD-TC-032098.step2.void-return.json, TD-TC-032098.step3.totals.json<br>TC-032107 → TD-TC-032107.step1.return.json, TD-TC-032107.step2.void-return.json, TD-TC-032107.step3.totals.json<br>TC-032116 → TD-TC-032116.step1.return.json, TD-TC-032116.step2.void-return.json, TD-TC-032116.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031967** (BR50_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-031967.step1.auth-only.json`, `TD-TC-031967.step2.completion.json`, `TD-TC-031967.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031967.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560993674025892`**<br>• **Card Discretionary Block Data** = **`27041019295678368810`**<br>• **Encrypted PIN Block Data** = **`54F362A9FE4A0F116DF0E959D5A5ADFC9CCA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`319671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031967.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560993674025892`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`319671`**<br>• **Approval Number** = **`EIEMET`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-031967.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ERPCFHBW`**<br>• **Software Version** = **`D8Q1QC4Y`**<br>• **Firmware Version** = **`SD3QU2SK`**<br>• **Sequence Number** = **`319672`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-031967.step3.totals.json line 5](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data/TD-TC-031967.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-031867 → TD-TC-031867.step1.purchase.json, TD-TC-031867.step2.reversal.json<br>TC-031868 → TD-TC-031868.step1.purchase.json, TD-TC-031868.step2.timeout-reversal.json<br>TC-031869 → TD-TC-031869.step1.purchase.json, TD-TC-031869.step2.timeout-reversal.json<br>TC-031870 → TD-TC-031870.step1.purchase.json, TD-TC-031870.step2.timeout-reversal.json<br>TC-031874 → TD-TC-031874.step1.purchase.json, TD-TC-031874.step2.timeout-reversal.json, TD-TC-031874.step3.timeout-reversal.json<br>TC-031875 → TD-TC-031875.step1.purchase.json, TD-TC-031875.step2.timeout-reversal.json<br>TC-031884 → TD-TC-031884.step1.purchase.json, TD-TC-031884.step2.reversal.json<br>TC-031885 → TD-TC-031885.step1.purchase.json, TD-TC-031885.step2.reversal.json<br>TC-031886 → TD-TC-031886.step1.purchase.json, TD-TC-031886.step2.timeout-reversal.json<br>TC-031887 → TD-TC-031887.step1.purchase.json, TD-TC-031887.step2.timeout-reversal.json<br>TC-031888 → TD-TC-031888.step1.purchase.json, TD-TC-031888.step2.timeout-reversal.json<br>TC-031892 → TD-TC-031892.step1.purchase.json, TD-TC-031892.step2.timeout-reversal.json, TD-TC-031892.step3.timeout-reversal.json<br>TC-031893 → TD-TC-031893.step1.purchase.json, TD-TC-031893.step2.timeout-reversal.json<br>TC-031902 → TD-TC-031902.step1.purchase.json, TD-TC-031902.step2.reversal.json<br>TC-031903 → TD-TC-031903.step1.purchase.json, TD-TC-031903.step2.reversal.json<br>TC-031904 → TD-TC-031904.step1.purchase.json, TD-TC-031904.step2.timeout-reversal.json<br>TC-031905 → TD-TC-031905.step1.purchase.json, TD-TC-031905.step2.timeout-reversal.json<br>TC-031906 → TD-TC-031906.step1.purchase.json, TD-TC-031906.step2.timeout-reversal.json<br>TC-031910 → TD-TC-031910.step1.purchase.json, TD-TC-031910.step2.timeout-reversal.json, TD-TC-031910.step3.timeout-reversal.json<br>TC-031911 → TD-TC-031911.step1.purchase.json, TD-TC-031911.step2.timeout-reversal.json<br>TC-031920 → TD-TC-031920.step1.purchase.json, TD-TC-031920.step2.reversal.json<br>TC-031921 → TD-TC-031921.step1.purchase.json, TD-TC-031921.step2.reversal.json<br>TC-031922 → TD-TC-031922.step1.purchase.json, TD-TC-031922.step2.timeout-reversal.json<br>TC-031923 → TD-TC-031923.step1.purchase.json, TD-TC-031923.step2.timeout-reversal.json<br>TC-031924 → TD-TC-031924.step1.purchase.json, TD-TC-031924.step2.timeout-reversal.json<br>TC-031928 → TD-TC-031928.step1.purchase.json, TD-TC-031928.step2.timeout-reversal.json, TD-TC-031928.step3.timeout-reversal.json<br>TC-031929 → TD-TC-031929.step1.purchase.json, TD-TC-031929.step2.timeout-reversal.json<br>TC-031953 → TD-TC-031953.step1.auth-only.json, TD-TC-031953.step2.cancellation.json<br>TC-031954 → TD-TC-031954.step1.auth-only.json, TD-TC-031954.step2.cancellation.json<br>TC-031955 → TD-TC-031955.step1.auth-only.json, TD-TC-031955.step2.completion.json<br>TC-031956 → TD-TC-031956.step1.auth-only.json, TD-TC-031956.step2.completion.json<br>TC-031965 → TD-TC-031965.step1.auth-only.json, TD-TC-031965.step2.cancellation.json, TD-TC-031965.step3.cancellation.json<br>TC-031969 → TD-TC-031969.step1.auth-only.json, TD-TC-031969.step2.completion.json<br>TC-031976 → TD-TC-031976.json<br>TC-031992 → TD-TC-031992.step1.auth-only.json, TD-TC-031992.step2.cancellation.json<br>TC-031993 → TD-TC-031993.step1.auth-only.json, TD-TC-031993.step2.cancellation.json<br>TC-031994 → TD-TC-031994.step1.auth-only.json, TD-TC-031994.step2.completion.json<br>TC-031995 → TD-TC-031995.step1.auth-only.json, TD-TC-031995.step2.completion.json<br>TC-032004 → TD-TC-032004.step1.auth-only.json, TD-TC-032004.step2.cancellation.json, TD-TC-032004.step3.cancellation.json<br>TC-032008 → TD-TC-032008.step1.auth-only.json, TD-TC-032008.step2.completion.json<br>TC-032027 → TD-TC-032027.step1.auth-only.json, TD-TC-032027.step2.cancellation.json<br>TC-032028 → TD-TC-032028.step1.auth-only.json, TD-TC-032028.step2.cancellation.json<br>TC-032029 → TD-TC-032029.step1.auth-only.json, TD-TC-032029.step2.completion.json<br>TC-032030 → TD-TC-032030.step1.auth-only.json, TD-TC-032030.step2.completion.json<br>TC-032039 → TD-TC-032039.step1.auth-only.json, TD-TC-032039.step2.cancellation.json, TD-TC-032039.step3.cancellation.json<br>TC-032043 → TD-TC-032043.step1.auth-only.json, TD-TC-032043.step2.completion.json<br>TC-032062 → TD-TC-032062.step1.auth-only.json, TD-TC-032062.step2.cancellation.json<br>TC-032063 → TD-TC-032063.step1.auth-only.json, TD-TC-032063.step2.cancellation.json<br>TC-032064 → TD-TC-032064.step1.auth-only.json, TD-TC-032064.step2.completion.json<br>TC-032065 → TD-TC-032065.step1.auth-only.json, TD-TC-032065.step2.completion.json<br>TC-032074 → TD-TC-032074.step1.auth-only.json, TD-TC-032074.step2.cancellation.json, TD-TC-032074.step3.cancellation.json<br>TC-032078 → TD-TC-032078.step1.auth-only.json, TD-TC-032078.step2.completion.json<br>TC-032085 → TD-TC-032085.step1.return.json, TD-TC-032085.step2.void-return.json<br>TC-032086 → TD-TC-032086.step1.return.json, TD-TC-032086.step2.void-return.json<br>TC-032088 → TD-TC-032088.step1.return.json, TD-TC-032088.step2.void-return.json, TD-TC-032088.step3.void-return.json<br>TC-032094 → TD-TC-032094.step1.return.json, TD-TC-032094.step2.void-return.json<br>TC-032095 → TD-TC-032095.step1.return.json, TD-TC-032095.step2.void-return.json<br>TC-032097 → TD-TC-032097.step1.return.json, TD-TC-032097.step2.void-return.json, TD-TC-032097.step3.void-return.json<br>TC-032103 → TD-TC-032103.step1.return.json, TD-TC-032103.step2.void-return.json<br>TC-032104 → TD-TC-032104.step1.return.json, TD-TC-032104.step2.void-return.json<br>TC-032106 → TD-TC-032106.step1.return.json, TD-TC-032106.step2.void-return.json, TD-TC-032106.step3.void-return.json<br>TC-032112 → TD-TC-032112.step1.return.json, TD-TC-032112.step2.void-return.json<br>TC-032113 → TD-TC-032113.step1.return.json, TD-TC-032113.step2.void-return.json<br>TC-032115 → TD-TC-032115.step1.return.json, TD-TC-032115.step2.void-return.json, TD-TC-032115.step3.void-return.json<br>TC-032145 → TD-TC-032145.step1.purchase.json, TD-TC-032145.step2.reversal.json, TD-TC-032145.step3.reversal.json<br>TC-032147 → TD-TC-032147.step1.purchase.json, TD-TC-032147.step2.reversal.json, TD-TC-032147.step3.reversal.json<br>TC-032149 → TD-TC-032149.step1.purchase.json, TD-TC-032149.step2.reversal.json, TD-TC-032149.step3.reversal.json<br>TC-032151 → TD-TC-032151.step1.purchase.json, TD-TC-032151.step2.reversal.json, TD-TC-032151.step3.reversal.json<br>TC-032170 → TD-TC-032170.json<br>TC-032171 → TD-TC-032171.json<br>TC-032172 → TD-TC-032172.json<br>TC-032174 → TD-TC-032174.json<br>TC-032176 → TD-TC-032176.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-031866.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031867** (BR50_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031867.step1.purchase.json`, `TD-TC-031867.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031867.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560948664171544`**<br>• **Card Discretionary Block Data** = **`29101014514848379110`**<br>• **Encrypted PIN Block Data** = **`A44A9A9EB0A2DF661B2B50CD5BD10B17F930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031867.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560948664171544`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318671`**<br>• **Approval Number** = **`3APV2E`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-031867.step1.purchase.json line 10](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data/TD-TC-031867.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-032171 → TD-TC-032171.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032171** (BR50_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-032171.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5560906388975285`**<br>• **Card Discretionary Block Data** = **`29111011144397931510`**<br>• **Encrypted PIN Block Data** = **`90006B92960076FC5642334ADF937020978B`**<br>• **Sequence Number** = **`321711`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-032171.json line 27](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data/TD-TC-032171.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-031865 → TD-TC-031865.json<br>TC-031871 → TD-TC-031871.json<br>TC-031872 → TD-TC-031872.step1.purchase.json, TD-TC-031872.step2.reversal.json<br>TC-031873 → TD-TC-031873.step1.purchase.json, TD-TC-031873.step2.timeout-reversal.json<br>TC-031876 → TD-TC-031876.step1.purchase.json, TD-TC-031876.step2.timeout-reversal.json<br>TC-031877 → TD-TC-031877.step1.purchase.json, TD-TC-031877.step2.timeout-reversal.json<br>TC-031878 → TD-TC-031878.step1.purchase.json, TD-TC-031878.step2.timeout-reversal.json, TD-TC-031878.step3.timeout-reversal.json, TD-TC-031878.step4.timeout-reversal.json<br>TC-031879 → TD-TC-031879.step1.purchase.json, TD-TC-031879.step2.reversal.json, TD-TC-031879.step3.totals.json<br>TC-031880 → TD-TC-031880.step1.purchase.json, TD-TC-031880.step2.totals.json<br>TC-031883 → TD-TC-031883.json<br>TC-031889 → TD-TC-031889.json<br>TC-031890 → TD-TC-031890.step1.purchase.json, TD-TC-031890.step2.reversal.json<br>TC-031891 → TD-TC-031891.step1.purchase.json, TD-TC-031891.step2.timeout-reversal.json<br>TC-031894 → TD-TC-031894.step1.purchase.json, TD-TC-031894.step2.timeout-reversal.json<br>TC-031895 → TD-TC-031895.step1.purchase.json, TD-TC-031895.step2.timeout-reversal.json<br>TC-031896 → TD-TC-031896.step1.purchase.json, TD-TC-031896.step2.timeout-reversal.json, TD-TC-031896.step3.timeout-reversal.json, TD-TC-031896.step4.timeout-reversal.json<br>TC-031897 → TD-TC-031897.step1.purchase.json, TD-TC-031897.step2.reversal.json, TD-TC-031897.step3.totals.json<br>TC-031898 → TD-TC-031898.step1.purchase.json, TD-TC-031898.step2.totals.json<br>TC-031901 → TD-TC-031901.json<br>TC-031907 → TD-TC-031907.json<br>TC-031908 → TD-TC-031908.step1.purchase.json, TD-TC-031908.step2.reversal.json<br>TC-031909 → TD-TC-031909.step1.purchase.json, TD-TC-031909.step2.timeout-reversal.json<br>TC-031912 → TD-TC-031912.step1.purchase.json, TD-TC-031912.step2.timeout-reversal.json<br>TC-031913 → TD-TC-031913.step1.purchase.json, TD-TC-031913.step2.timeout-reversal.json<br>TC-031914 → TD-TC-031914.step1.purchase.json, TD-TC-031914.step2.timeout-reversal.json, TD-TC-031914.step3.timeout-reversal.json, TD-TC-031914.step4.timeout-reversal.json<br>TC-031915 → TD-TC-031915.step1.purchase.json, TD-TC-031915.step2.reversal.json, TD-TC-031915.step3.totals.json<br>TC-031916 → TD-TC-031916.step1.purchase.json, TD-TC-031916.step2.totals.json<br>TC-031919 → TD-TC-031919.json<br>TC-031925 → TD-TC-031925.json<br>TC-031926 → TD-TC-031926.step1.purchase.json, TD-TC-031926.step2.reversal.json<br>TC-031927 → TD-TC-031927.step1.purchase.json, TD-TC-031927.step2.timeout-reversal.json<br>TC-031930 → TD-TC-031930.step1.purchase.json, TD-TC-031930.step2.timeout-reversal.json<br>TC-031931 → TD-TC-031931.step1.purchase.json, TD-TC-031931.step2.timeout-reversal.json<br>TC-031932 → TD-TC-031932.step1.purchase.json, TD-TC-031932.step2.timeout-reversal.json, TD-TC-031932.step3.timeout-reversal.json, TD-TC-031932.step4.timeout-reversal.json<br>TC-031933 → TD-TC-031933.step1.purchase.json, TD-TC-031933.step2.reversal.json, TD-TC-031933.step3.totals.json<br>TC-031934 → TD-TC-031934.step1.purchase.json, TD-TC-031934.step2.totals.json<br>TC-031937 → TD-TC-031937.step1.auth-only.json, TD-TC-031937.step2.cancellation.json<br>TC-031938 → TD-TC-031938.step1.auth-only.json, TD-TC-031938.step2.completion.json<br>TC-031939 → TD-TC-031939.json<br>TC-031941 → TD-TC-031941.json<br>TC-031942 → TD-TC-031942.json<br>TC-031943 → TD-TC-031943.json<br>TC-031944 → TD-TC-031944.json<br>TC-031945 → TD-TC-031945.json<br>TC-031947 → TD-TC-031947.json<br>TC-031948 → TD-TC-031948.json<br>TC-031949 → TD-TC-031949.json<br>TC-031950 → TD-TC-031950.json<br>TC-031957 → TD-TC-031957.json<br>TC-031959 → TD-TC-031959.step1.auth-only.json, TD-TC-031959.step2.cancellation.json<br>TC-031960 → TD-TC-031960.step1.auth-only.json, TD-TC-031960.step2.completion.json<br>TC-031961 → TD-TC-031961.step1.auth-only.json, TD-TC-031961.step2.completion.json, TD-TC-031961.step3.reversal.json<br>TC-031962 → TD-TC-031962.step1.auth-only.json, TD-TC-031962.step2.completion.json, TD-TC-031962.step3.timeout-reversal.json<br>TC-031963 → TD-TC-031963.step1.auth-only.json, TD-TC-031963.step2.completion.json<br>TC-031964 → TD-TC-031964.step1.auth-only.json, TD-TC-031964.step2.completion.json<br>TC-031966 → TD-TC-031966.step1.auth-only.json, TD-TC-031966.step2.cancellation.json, TD-TC-031966.step3.totals.json<br>TC-031967 → TD-TC-031967.step1.auth-only.json, TD-TC-031967.step2.completion.json, TD-TC-031967.step3.totals.json<br>TC-031968 → TD-TC-031968.step1.auth-only.json, TD-TC-031968.step2.totals.json<br>TC-031970 → TD-TC-031970.json<br>TC-031971 → TD-TC-031971.json<br>TC-031974 → TD-TC-031974.json<br>TC-031975 → TD-TC-031975.json<br>TC-031977 → TD-TC-031977.json<br>TC-031978 → TD-TC-031978.json<br>TC-031980 → TD-TC-031980.json<br>TC-031981 → TD-TC-031981.json<br>TC-031982 → TD-TC-031982.json<br>TC-031983 → TD-TC-031983.json<br>TC-031984 → TD-TC-031984.json<br>TC-031986 → TD-TC-031986.json<br>TC-031987 → TD-TC-031987.json<br>TC-031988 → TD-TC-031988.json<br>TC-031989 → TD-TC-031989.json<br>TC-031996 → TD-TC-031996.json<br>TC-031998 → TD-TC-031998.step1.auth-only.json, TD-TC-031998.step2.cancellation.json<br>TC-031999 → TD-TC-031999.step1.auth-only.json, TD-TC-031999.step2.completion.json<br>TC-032000 → TD-TC-032000.step1.auth-only.json, TD-TC-032000.step2.completion.json, TD-TC-032000.step3.reversal.json<br>TC-032001 → TD-TC-032001.step1.auth-only.json, TD-TC-032001.step2.completion.json, TD-TC-032001.step3.timeout-reversal.json<br>TC-032002 → TD-TC-032002.step1.auth-only.json, TD-TC-032002.step2.completion.json<br>TC-032003 → TD-TC-032003.step1.auth-only.json, TD-TC-032003.step2.completion.json<br>TC-032005 → TD-TC-032005.step1.auth-only.json, TD-TC-032005.step2.cancellation.json, TD-TC-032005.step3.totals.json<br>TC-032006 → TD-TC-032006.step1.auth-only.json, TD-TC-032006.step2.completion.json, TD-TC-032006.step3.totals.json<br>TC-032007 → TD-TC-032007.step1.auth-only.json, TD-TC-032007.step2.totals.json<br>TC-032009 → TD-TC-032009.json<br>TC-032010 → TD-TC-032010.json<br>TC-032013 → TD-TC-032013.json<br>TC-032015 → TD-TC-032015.json<br>TC-032016 → TD-TC-032016.json<br>TC-032017 → TD-TC-032017.json<br>TC-032018 → TD-TC-032018.json<br>TC-032019 → TD-TC-032019.json<br>TC-032021 → TD-TC-032021.json<br>TC-032022 → TD-TC-032022.json<br>TC-032023 → TD-TC-032023.json<br>TC-032024 → TD-TC-032024.json<br>TC-032031 → TD-TC-032031.json<br>TC-032033 → TD-TC-032033.step1.auth-only.json, TD-TC-032033.step2.cancellation.json<br>TC-032034 → TD-TC-032034.step1.auth-only.json, TD-TC-032034.step2.completion.json<br>TC-032035 → TD-TC-032035.step1.auth-only.json, TD-TC-032035.step2.completion.json, TD-TC-032035.step3.reversal.json<br>TC-032036 → TD-TC-032036.step1.auth-only.json, TD-TC-032036.step2.completion.json, TD-TC-032036.step3.timeout-reversal.json<br>TC-032037 → TD-TC-032037.step1.auth-only.json, TD-TC-032037.step2.completion.json<br>TC-032038 → TD-TC-032038.step1.auth-only.json, TD-TC-032038.step2.completion.json<br>TC-032040 → TD-TC-032040.step1.auth-only.json, TD-TC-032040.step2.cancellation.json, TD-TC-032040.step3.totals.json<br>TC-032041 → TD-TC-032041.step1.auth-only.json, TD-TC-032041.step2.completion.json, TD-TC-032041.step3.totals.json<br>TC-032042 → TD-TC-032042.step1.auth-only.json, TD-TC-032042.step2.totals.json<br>TC-032044 → TD-TC-032044.json<br>TC-032045 → TD-TC-032045.json<br>TC-032048 → TD-TC-032048.json<br>TC-032050 → TD-TC-032050.json<br>TC-032051 → TD-TC-032051.json<br>TC-032052 → TD-TC-032052.json<br>TC-032053 → TD-TC-032053.json<br>TC-032054 → TD-TC-032054.json<br>TC-032056 → TD-TC-032056.json<br>TC-032057 → TD-TC-032057.json<br>TC-032058 → TD-TC-032058.json<br>TC-032059 → TD-TC-032059.json<br>TC-032066 → TD-TC-032066.json<br>TC-032068 → TD-TC-032068.step1.auth-only.json, TD-TC-032068.step2.cancellation.json<br>TC-032069 → TD-TC-032069.step1.auth-only.json, TD-TC-032069.step2.completion.json<br>TC-032070 → TD-TC-032070.step1.auth-only.json, TD-TC-032070.step2.completion.json, TD-TC-032070.step3.reversal.json<br>TC-032071 → TD-TC-032071.step1.auth-only.json, TD-TC-032071.step2.completion.json, TD-TC-032071.step3.timeout-reversal.json<br>TC-032072 → TD-TC-032072.step1.auth-only.json, TD-TC-032072.step2.completion.json<br>TC-032073 → TD-TC-032073.step1.auth-only.json, TD-TC-032073.step2.completion.json<br>TC-032075 → TD-TC-032075.step1.auth-only.json, TD-TC-032075.step2.cancellation.json, TD-TC-032075.step3.totals.json<br>TC-032076 → TD-TC-032076.step1.auth-only.json, TD-TC-032076.step2.completion.json, TD-TC-032076.step3.totals.json<br>TC-032077 → TD-TC-032077.step1.auth-only.json, TD-TC-032077.step2.totals.json<br>TC-032079 → TD-TC-032079.json<br>TC-032080 → TD-TC-032080.json<br>TC-032083 → TD-TC-032083.step1.return.json, TD-TC-032083.step2.void-return.json<br>TC-032084 → TD-TC-032084.json<br>TC-032087 → TD-TC-032087.step1.return.json, TD-TC-032087.step2.void-return.json<br>TC-032089 → TD-TC-032089.step1.return.json, TD-TC-032089.step2.void-return.json, TD-TC-032089.step3.totals.json<br>TC-032090 → TD-TC-032090.step1.return.json, TD-TC-032090.step2.totals.json<br>TC-032093 → TD-TC-032093.json<br>TC-032096 → TD-TC-032096.step1.return.json, TD-TC-032096.step2.void-return.json<br>TC-032098 → TD-TC-032098.step1.return.json, TD-TC-032098.step2.void-return.json, TD-TC-032098.step3.totals.json<br>TC-032099 → TD-TC-032099.step1.return.json, TD-TC-032099.step2.totals.json<br>TC-032102 → TD-TC-032102.json<br>TC-032105 → TD-TC-032105.step1.return.json, TD-TC-032105.step2.void-return.json<br>TC-032107 → TD-TC-032107.step1.return.json, TD-TC-032107.step2.void-return.json, TD-TC-032107.step3.totals.json<br>TC-032108 → TD-TC-032108.step1.return.json, TD-TC-032108.step2.totals.json<br>TC-032111 → TD-TC-032111.json<br>TC-032114 → TD-TC-032114.step1.return.json, TD-TC-032114.step2.void-return.json<br>TC-032116 → TD-TC-032116.step1.return.json, TD-TC-032116.step2.void-return.json, TD-TC-032116.step3.totals.json<br>TC-032117 → TD-TC-032117.step1.return.json, TD-TC-032117.step2.totals.json<br>TC-032120 → TD-TC-032120.json<br>TC-032121 → TD-TC-032121.step1.balance-inquiry.json, TD-TC-032121.step2.totals.json<br>TC-032124 → TD-TC-032124.json<br>TC-032125 → TD-TC-032125.step1.balance-inquiry.json, TD-TC-032125.step2.totals.json<br>TC-032128 → TD-TC-032128.json<br>TC-032129 → TD-TC-032129.step1.balance-inquiry.json, TD-TC-032129.step2.totals.json<br>TC-032132 → TD-TC-032132.json<br>TC-032133 → TD-TC-032133.step1.balance-inquiry.json, TD-TC-032133.step2.totals.json<br>TC-032136 → TD-TC-032136.json<br>TC-032137 → TD-TC-032137.json<br>TC-032138 → TD-TC-032138.json<br>TC-032139 → TD-TC-032139.json<br>TC-032140 → TD-TC-032140.json<br>TC-032141 → TD-TC-032141.json<br>TC-032142 → TD-TC-032142.json<br>TC-032143 → TD-TC-032143.json<br>TC-032144 → TD-TC-032144.json<br>TC-032146 → TD-TC-032146.json<br>TC-032148 → TD-TC-032148.json<br>TC-032150 → TD-TC-032150.json<br>TC-032152 → TD-TC-032152.json<br>TC-032154 → TD-TC-032154.json<br>TC-032156 → TD-TC-032156.json<br>TC-032158 → TD-TC-032158.json<br>TC-032160 → TD-TC-032160.json<br>TC-032161 → TD-TC-032161.json<br>TC-032162 → TD-TC-032162.json<br>TC-032163 → TD-TC-032163.json<br>TC-032164 → TD-TC-032164.json<br>TC-032165 → TD-TC-032165.json<br>TC-032166 → TD-TC-032166.json<br>TC-032167 → TD-TC-032167.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-031864.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031865** (BR50_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031865.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5532860625717783`**<br>• **Card Discretionary Block Data** = **`32061011526786134410`**<br>• **Encrypted PIN Block Data** = **`80F0AF48A7D4F52649519E334919A4BDD9E7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318651`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-031865.json line 10](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data/TD-TC-031865.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-031880 → TD-TC-031880.step1.purchase.json, TD-TC-031880.step2.totals.json<br>TC-031898 → TD-TC-031898.step1.purchase.json, TD-TC-031898.step2.totals.json<br>TC-031916 → TD-TC-031916.step1.purchase.json, TD-TC-031916.step2.totals.json<br>TC-031934 → TD-TC-031934.step1.purchase.json, TD-TC-031934.step2.totals.json<br>TC-031967 → TD-TC-031967.step1.auth-only.json, TD-TC-031967.step2.completion.json, TD-TC-031967.step3.totals.json<br>TC-031968 → TD-TC-031968.step1.auth-only.json, TD-TC-031968.step2.totals.json<br>TC-032006 → TD-TC-032006.step1.auth-only.json, TD-TC-032006.step2.completion.json, TD-TC-032006.step3.totals.json<br>TC-032007 → TD-TC-032007.step1.auth-only.json, TD-TC-032007.step2.totals.json<br>TC-032041 → TD-TC-032041.step1.auth-only.json, TD-TC-032041.step2.completion.json, TD-TC-032041.step3.totals.json<br>TC-032042 → TD-TC-032042.step1.auth-only.json, TD-TC-032042.step2.totals.json<br>TC-032076 → TD-TC-032076.step1.auth-only.json, TD-TC-032076.step2.completion.json, TD-TC-032076.step3.totals.json<br>TC-032077 → TD-TC-032077.step1.auth-only.json, TD-TC-032077.step2.totals.json<br>TC-032089 → TD-TC-032089.step1.return.json, TD-TC-032089.step2.void-return.json, TD-TC-032089.step3.totals.json<br>TC-032090 → TD-TC-032090.step1.return.json, TD-TC-032090.step2.totals.json<br>TC-032098 → TD-TC-032098.step1.return.json, TD-TC-032098.step2.void-return.json, TD-TC-032098.step3.totals.json<br>TC-032099 → TD-TC-032099.step1.return.json, TD-TC-032099.step2.totals.json<br>TC-032107 → TD-TC-032107.step1.return.json, TD-TC-032107.step2.void-return.json, TD-TC-032107.step3.totals.json<br>TC-032108 → TD-TC-032108.step1.return.json, TD-TC-032108.step2.totals.json<br>TC-032116 → TD-TC-032116.step1.return.json, TD-TC-032116.step2.void-return.json, TD-TC-032116.step3.totals.json<br>TC-032117 → TD-TC-032117.step1.return.json, TD-TC-032117.step2.totals.json<br>TC-032121 → TD-TC-032121.step1.balance-inquiry.json, TD-TC-032121.step2.totals.json<br>TC-032125 → TD-TC-032125.step1.balance-inquiry.json, TD-TC-032125.step2.totals.json<br>TC-032129 → TD-TC-032129.step1.balance-inquiry.json, TD-TC-032129.step2.totals.json<br>TC-032133 → TD-TC-032133.step1.balance-inquiry.json, TD-TC-032133.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031880** (BR50_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-031880.step1.purchase.json`, `TD-TC-031880.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031880.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560952442845874`**<br>• **Card Discretionary Block Data** = **`29041019001159765810`**<br>• **Encrypted PIN Block Data** = **`6332E3225637BFAC41FFEAA06EA9BD2AAE3C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031880.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`SHFW0PUV`**<br>• **Software Version** = **`Z5I3YLSQ`**<br>• **Firmware Version** = **`GGQTBQUH`**<br>• **Sequence Number** = **`318802`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-031880.step2.totals.json line 20](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_data/TD-TC-031880.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-031872 → TD-TC-031872.step1.purchase.json, TD-TC-031872.step2.reversal.json<br>TC-031873 → TD-TC-031873.step1.purchase.json, TD-TC-031873.step2.timeout-reversal.json<br>TC-031874 → TD-TC-031874.step1.purchase.json, TD-TC-031874.step2.timeout-reversal.json, TD-TC-031874.step3.timeout-reversal.json<br>TC-031876 → TD-TC-031876.step1.purchase.json, TD-TC-031876.step2.timeout-reversal.json<br>TC-031877 → TD-TC-031877.step1.purchase.json, TD-TC-031877.step2.timeout-reversal.json<br>TC-031878 → TD-TC-031878.step1.purchase.json, TD-TC-031878.step2.timeout-reversal.json, TD-TC-031878.step3.timeout-reversal.json, TD-TC-031878.step4.timeout-reversal.json<br>TC-031879 → TD-TC-031879.step1.purchase.json, TD-TC-031879.step2.reversal.json, TD-TC-031879.step3.totals.json<br>TC-031890 → TD-TC-031890.step1.purchase.json, TD-TC-031890.step2.reversal.json<br>TC-031891 → TD-TC-031891.step1.purchase.json, TD-TC-031891.step2.timeout-reversal.json<br>TC-031892 → TD-TC-031892.step1.purchase.json, TD-TC-031892.step2.timeout-reversal.json, TD-TC-031892.step3.timeout-reversal.json<br>TC-031894 → TD-TC-031894.step1.purchase.json, TD-TC-031894.step2.timeout-reversal.json<br>TC-031895 → TD-TC-031895.step1.purchase.json, TD-TC-031895.step2.timeout-reversal.json<br>TC-031896 → TD-TC-031896.step1.purchase.json, TD-TC-031896.step2.timeout-reversal.json, TD-TC-031896.step3.timeout-reversal.json, TD-TC-031896.step4.timeout-reversal.json<br>TC-031897 → TD-TC-031897.step1.purchase.json, TD-TC-031897.step2.reversal.json, TD-TC-031897.step3.totals.json<br>TC-031908 → TD-TC-031908.step1.purchase.json, TD-TC-031908.step2.reversal.json<br>TC-031909 → TD-TC-031909.step1.purchase.json, TD-TC-031909.step2.timeout-reversal.json<br>TC-031910 → TD-TC-031910.step1.purchase.json, TD-TC-031910.step2.timeout-reversal.json, TD-TC-031910.step3.timeout-reversal.json<br>TC-031912 → TD-TC-031912.step1.purchase.json, TD-TC-031912.step2.timeout-reversal.json<br>TC-031913 → TD-TC-031913.step1.purchase.json, TD-TC-031913.step2.timeout-reversal.json<br>TC-031914 → TD-TC-031914.step1.purchase.json, TD-TC-031914.step2.timeout-reversal.json, TD-TC-031914.step3.timeout-reversal.json, TD-TC-031914.step4.timeout-reversal.json<br>TC-031915 → TD-TC-031915.step1.purchase.json, TD-TC-031915.step2.reversal.json, TD-TC-031915.step3.totals.json<br>TC-031926 → TD-TC-031926.step1.purchase.json, TD-TC-031926.step2.reversal.json<br>TC-031927 → TD-TC-031927.step1.purchase.json, TD-TC-031927.step2.timeout-reversal.json<br>TC-031928 → TD-TC-031928.step1.purchase.json, TD-TC-031928.step2.timeout-reversal.json, TD-TC-031928.step3.timeout-reversal.json<br>TC-031930 → TD-TC-031930.step1.purchase.json, TD-TC-031930.step2.timeout-reversal.json<br>TC-031931 → TD-TC-031931.step1.purchase.json, TD-TC-031931.step2.timeout-reversal.json<br>TC-031932 → TD-TC-031932.step1.purchase.json, TD-TC-031932.step2.timeout-reversal.json, TD-TC-031932.step3.timeout-reversal.json, TD-TC-031932.step4.timeout-reversal.json<br>TC-031933 → TD-TC-031933.step1.purchase.json, TD-TC-031933.step2.reversal.json, TD-TC-031933.step3.totals.json<br>TC-031937 → TD-TC-031937.step1.auth-only.json, TD-TC-031937.step2.cancellation.json<br>TC-031959 → TD-TC-031959.step1.auth-only.json, TD-TC-031959.step2.cancellation.json<br>TC-031961 → TD-TC-031961.step1.auth-only.json, TD-TC-031961.step2.completion.json, TD-TC-031961.step3.reversal.json<br>TC-031962 → TD-TC-031962.step1.auth-only.json, TD-TC-031962.step2.completion.json, TD-TC-031962.step3.timeout-reversal.json<br>TC-031965 → TD-TC-031965.step1.auth-only.json, TD-TC-031965.step2.cancellation.json, TD-TC-031965.step3.cancellation.json<br>TC-031966 → TD-TC-031966.step1.auth-only.json, TD-TC-031966.step2.cancellation.json, TD-TC-031966.step3.totals.json<br>TC-031977 → TD-TC-031977.json<br>TC-031998 → TD-TC-031998.step1.auth-only.json, TD-TC-031998.step2.cancellation.json<br>TC-032000 → TD-TC-032000.step1.auth-only.json, TD-TC-032000.step2.completion.json, TD-TC-032000.step3.reversal.json<br>TC-032001 → TD-TC-032001.step1.auth-only.json, TD-TC-032001.step2.completion.json, TD-TC-032001.step3.timeout-reversal.json<br>TC-032004 → TD-TC-032004.step1.auth-only.json, TD-TC-032004.step2.cancellation.json, TD-TC-032004.step3.cancellation.json<br>TC-032005 → TD-TC-032005.step1.auth-only.json, TD-TC-032005.step2.cancellation.json, TD-TC-032005.step3.totals.json<br>TC-032033 → TD-TC-032033.step1.auth-only.json, TD-TC-032033.step2.cancellation.json<br>TC-032035 → TD-TC-032035.step1.auth-only.json, TD-TC-032035.step2.completion.json, TD-TC-032035.step3.reversal.json<br>TC-032036 → TD-TC-032036.step1.auth-only.json, TD-TC-032036.step2.completion.json, TD-TC-032036.step3.timeout-reversal.json<br>TC-032039 → TD-TC-032039.step1.auth-only.json, TD-TC-032039.step2.cancellation.json, TD-TC-032039.step3.cancellation.json<br>TC-032040 → TD-TC-032040.step1.auth-only.json, TD-TC-032040.step2.cancellation.json, TD-TC-032040.step3.totals.json<br>TC-032068 → TD-TC-032068.step1.auth-only.json, TD-TC-032068.step2.cancellation.json<br>TC-032070 → TD-TC-032070.step1.auth-only.json, TD-TC-032070.step2.completion.json, TD-TC-032070.step3.reversal.json<br>TC-032071 → TD-TC-032071.step1.auth-only.json, TD-TC-032071.step2.completion.json, TD-TC-032071.step3.timeout-reversal.json<br>TC-032074 → TD-TC-032074.step1.auth-only.json, TD-TC-032074.step2.cancellation.json, TD-TC-032074.step3.cancellation.json<br>TC-032075 → TD-TC-032075.step1.auth-only.json, TD-TC-032075.step2.cancellation.json, TD-TC-032075.step3.totals.json<br>TC-032083 → TD-TC-032083.step1.return.json, TD-TC-032083.step2.void-return.json<br>TC-032084 → TD-TC-032084.json<br>TC-032085 → TD-TC-032085.step1.return.json, TD-TC-032085.step2.void-return.json<br>TC-032086 → TD-TC-032086.step1.return.json, TD-TC-032086.step2.void-return.json<br>TC-032087 → TD-TC-032087.step1.return.json, TD-TC-032087.step2.void-return.json<br>TC-032088 → TD-TC-032088.step1.return.json, TD-TC-032088.step2.void-return.json, TD-TC-032088.step3.void-return.json<br>TC-032089 → TD-TC-032089.step1.return.json, TD-TC-032089.step2.void-return.json, TD-TC-032089.step3.totals.json<br>TC-032090 → TD-TC-032090.step1.return.json, TD-TC-032090.step2.totals.json<br>TC-032093 → TD-TC-032093.json<br>TC-032094 → TD-TC-032094.step1.return.json, TD-TC-032094.step2.void-return.json<br>TC-032095 → TD-TC-032095.step1.return.json, TD-TC-032095.step2.void-return.json<br>TC-032096 → TD-TC-032096.step1.return.json, TD-TC-032096.step2.void-return.json<br>TC-032097 → TD-TC-032097.step1.return.json, TD-TC-032097.step2.void-return.json, TD-TC-032097.step3.void-return.json<br>TC-032098 → TD-TC-032098.step1.return.json, TD-TC-032098.step2.void-return.json, TD-TC-032098.step3.totals.json<br>TC-032099 → TD-TC-032099.step1.return.json, TD-TC-032099.step2.totals.json<br>TC-032102 → TD-TC-032102.json<br>TC-032103 → TD-TC-032103.step1.return.json, TD-TC-032103.step2.void-return.json<br>TC-032104 → TD-TC-032104.step1.return.json, TD-TC-032104.step2.void-return.json<br>TC-032105 → TD-TC-032105.step1.return.json, TD-TC-032105.step2.void-return.json<br>TC-032106 → TD-TC-032106.step1.return.json, TD-TC-032106.step2.void-return.json, TD-TC-032106.step3.void-return.json<br>TC-032107 → TD-TC-032107.step1.return.json, TD-TC-032107.step2.void-return.json, TD-TC-032107.step3.totals.json<br>TC-032108 → TD-TC-032108.step1.return.json, TD-TC-032108.step2.totals.json<br>TC-032111 → TD-TC-032111.json<br>TC-032112 → TD-TC-032112.step1.return.json, TD-TC-032112.step2.void-return.json<br>TC-032113 → TD-TC-032113.step1.return.json, TD-TC-032113.step2.void-return.json<br>TC-032114 → TD-TC-032114.step1.return.json, TD-TC-032114.step2.void-return.json<br>TC-032115 → TD-TC-032115.step1.return.json, TD-TC-032115.step2.void-return.json, TD-TC-032115.step3.void-return.json<br>TC-032116 → TD-TC-032116.step1.return.json, TD-TC-032116.step2.void-return.json, TD-TC-032116.step3.totals.json<br>TC-032117 → TD-TC-032117.step1.return.json, TD-TC-032117.step2.totals.json<br>TC-032120 → TD-TC-032120.json<br>TC-032121 → TD-TC-032121.step1.balance-inquiry.json, TD-TC-032121.step2.totals.json<br>TC-032124 → TD-TC-032124.json<br>TC-032125 → TD-TC-032125.step1.balance-inquiry.json, TD-TC-032125.step2.totals.json<br>TC-032128 → TD-TC-032128.json<br>TC-032129 → TD-TC-032129.step1.balance-inquiry.json, TD-TC-032129.step2.totals.json<br>TC-032132 → TD-TC-032132.json<br>TC-032133 → TD-TC-032133.step1.balance-inquiry.json, TD-TC-032133.step2.totals.json<br>TC-032145 → TD-TC-032145.step1.purchase.json, TD-TC-032145.step2.reversal.json, TD-TC-032145.step3.reversal.json<br>TC-032147 → TD-TC-032147.step1.purchase.json, TD-TC-032147.step2.reversal.json, TD-TC-032147.step3.reversal.json<br>TC-032149 → TD-TC-032149.step1.purchase.json, TD-TC-032149.step2.reversal.json, TD-TC-032149.step3.reversal.json<br>TC-032151 → TD-TC-032151.step1.purchase.json, TD-TC-032151.step2.reversal.json, TD-TC-032151.step3.reversal.json<br>TC-032160 → TD-TC-032160.json<br>TC-032161 → TD-TC-032161.json<br>TC-032162 → TD-TC-032162.json<br>TC-032163 → TD-TC-032163.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-031864.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031872** (BR50_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-031872.step1.purchase.json`, `TD-TC-031872.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031872.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532383925837730`**<br>• **Card Discretionary Block Data** = **`32021015089536022310`**<br>• **Encrypted PIN Block Data** = **`FC36BA9E578BF29F30541F28DC926A86459C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031872.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532383925837730`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318721`**<br>• **Approval Number** = **`BYQ7VK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-031939 → TD-TC-031939.json<br>TC-031947 → TD-TC-031947.json<br>TC-031957 → TD-TC-031957.json<br>TC-031978 → TD-TC-031978.json<br>TC-031986 → TD-TC-031986.json<br>TC-031996 → TD-TC-031996.json<br>TC-032013 → TD-TC-032013.json<br>TC-032021 → TD-TC-032021.json<br>TC-032031 → TD-TC-032031.json<br>TC-032048 → TD-TC-032048.json<br>TC-032056 → TD-TC-032056.json<br>TC-032066 → TD-TC-032066.json<br>TC-032170 → TD-TC-032170.json<br>TC-032171 → TD-TC-032171.json<br>TC-032172 → TD-TC-032172.json<br>TC-032174 → TD-TC-032174.json<br>TC-032176 → TD-TC-032176.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031939** (BR50_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-031939.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560897185324860`**<br>• **Card Discretionary Block Data** = **`31121015671437214410`**<br>• **Encrypted PIN Block Data** = **`5F1F2FA2756CF15D5A3F2B17E3166F561FF5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`319391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/wells_fargo_direct_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-031867`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TC-031867; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value).<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `06c91ece`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031867** (BR50_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031867.step1.purchase.json`, `TD-TC-031867.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-031867; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value). ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-031864`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-031864; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `ceba2e82`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031864** (BR50_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-031864.step1.purchase.json`, `TD-TC-031864.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-031864; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-031967`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened TC-031967; whether an AO bucket remains after the Auth Only is completed is not decided by a rule (precedent: S-xx NEEDS_SME).<br><br>**Action:** AO bucket after completion - to confirm<br><br>**Recorded review:** `7ad28c7a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031967** (BR50_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-031967.step1.auth-only.json`, `TD-TC-031967.step2.completion.json`, `TD-TC-031967.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket sent` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-031967; whether an AO bucket remains after the Auth Only is completed is not decided by a rule (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** AO bucket after completion - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-032090`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened TC-032090; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME).<br><br>**Action:** negative net amount - representation not stated<br><br>**Recorded review:** `4309a52e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032090** (BR50_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-032090.step1.return.json`, `TD-TC-032090.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount, Grand Total`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-032090; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** negative net amount - representation not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-031866`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TC-031866; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' from Appendix E-2b (code E-2b 011), the request carries an Encrypted PIN Block, so a PIN debit Debit card type is valid and 020 Credit is not required.<br><br>**Conclusion:** 020 (validator)<br><br>**Recorded review:** `6b578928`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031866** (BR50_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031866.step1.purchase.json`, `TD-TC-031866.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-031866; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' from Appendix E-2b (code E-2b 011), the request carries an Encrypted PIN Block, so a PIN debit Debit card type is valid and 020 Credit is not required.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-031976`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-031976; the validator cites the credit list (Section 10.1.2), but this is a Debit card (011) and the debit list on ATL105 2026-3 PDF p.95 (printed 10-18) does not include Mail/Phone Reversal, so the negative premise has a basis.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `fb507938`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031976** (BR50_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Wells Fargo Direct Debit card (transaction not supported) → declined<br>**File:** `TD-TC-031976.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-031976; the validator cites the credit list (Section 10.1.2), but this is a Debit card (011) and the debit list on ATL105 2026-3 PDF p.95 (printed 10-18) does not include Mail/Phone Reversal, so the negative premise has a basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-031864`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TC-031864; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' (Appendix E-2b) on a PIN debit request with Encrypted PIN Block; a valid card type, the validator's 020 expectation is wrong.<br><br>**Conclusion:** 020 (validator)<br><br>**Recorded review:** `1a33dc18`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_direct_debit/Wells_Fargo_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031864** (BR50_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-031864.step1.purchase.json`, `TD-TC-031864.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-031864; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' (Appendix E-2b) on a PIN debit request with Encrypted PIN Block; a valid card type, the validator's 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
</tbody>
</table>
