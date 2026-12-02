# Run Set 30-11-2026: Defect Sheet (A Toda Hora Global Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-11e53d8c5a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_global_debit:main:20261130-221530-12d7e9` (status `finalized`)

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

**Main:** [A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md>)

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

12-15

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (3 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

8-11

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

12-15

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

16 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `a_toda_hora_global_debit@20261130-221530-12d7e9`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-039853 → TD-TC-039853.step1.auth-only.json, TD-TC-039853.step2.completion.json, TD-TC-039853.step3.totals.json<br>TC-039854 → TD-TC-039854.step1.auth-only.json, TD-TC-039854.step2.totals.json<br>TC-039892 → TD-TC-039892.step1.auth-only.json, TD-TC-039892.step2.completion.json, TD-TC-039892.step3.totals.json<br>TC-039893 → TD-TC-039893.step1.auth-only.json, TD-TC-039893.step2.totals.json<br>TC-039927 → TD-TC-039927.step1.auth-only.json, TD-TC-039927.step2.completion.json, TD-TC-039927.step3.totals.json<br>TC-039928 → TD-TC-039928.step1.auth-only.json, TD-TC-039928.step2.totals.json<br>TC-039962 → TD-TC-039962.step1.auth-only.json, TD-TC-039962.step2.completion.json, TD-TC-039962.step3.totals.json<br>TC-039963 → TD-TC-039963.step1.auth-only.json, TD-TC-039963.step2.totals.json<br>TC-039975 → TD-TC-039975.step1.return.json, TD-TC-039975.step2.void-return.json, TD-TC-039975.step3.totals.json<br>TC-039984 → TD-TC-039984.step1.return.json, TD-TC-039984.step2.void-return.json, TD-TC-039984.step3.totals.json<br>TC-039993 → TD-TC-039993.step1.return.json, TD-TC-039993.step2.void-return.json, TD-TC-039993.step3.totals.json<br>TC-040002 → TD-TC-040002.step1.return.json, TD-TC-040002.step2.void-return.json, TD-TC-040002.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039853** (BR68_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-039853.step1.auth-only.json`, `TD-TC-039853.step2.completion.json`, `TD-TC-039853.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039853.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5565709386991683`**<br>• **Card Discretionary Block Data** = **`27101012361803138810`**<br>• **Encrypted PIN Block Data** = **`95043821420AE69709F59CE02869BF6FA0C8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`398531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039853.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5565709386991683`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`398531`**<br>• **Approval Number** = **`TV47HE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-039853.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`RLXVFRZ6`**<br>• **Software Version** = **`F5EM3G34`**<br>• **Firmware Version** = **`GQKRRP74`**<br>• **Sequence Number** = **`398532`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-039853.step3.totals.json line 5](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data/TD-TC-039853.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-039753 → TD-TC-039753.step1.purchase.json, TD-TC-039753.step2.reversal.json<br>TC-039754 → TD-TC-039754.step1.purchase.json, TD-TC-039754.step2.timeout-reversal.json<br>TC-039755 → TD-TC-039755.step1.purchase.json, TD-TC-039755.step2.timeout-reversal.json<br>TC-039756 → TD-TC-039756.step1.purchase.json, TD-TC-039756.step2.timeout-reversal.json<br>TC-039760 → TD-TC-039760.step1.purchase.json, TD-TC-039760.step2.timeout-reversal.json, TD-TC-039760.step3.timeout-reversal.json<br>TC-039761 → TD-TC-039761.step1.purchase.json, TD-TC-039761.step2.timeout-reversal.json<br>TC-039770 → TD-TC-039770.step1.purchase.json, TD-TC-039770.step2.reversal.json<br>TC-039771 → TD-TC-039771.step1.purchase.json, TD-TC-039771.step2.reversal.json<br>TC-039772 → TD-TC-039772.step1.purchase.json, TD-TC-039772.step2.timeout-reversal.json<br>TC-039773 → TD-TC-039773.step1.purchase.json, TD-TC-039773.step2.timeout-reversal.json<br>TC-039774 → TD-TC-039774.step1.purchase.json, TD-TC-039774.step2.timeout-reversal.json<br>TC-039778 → TD-TC-039778.step1.purchase.json, TD-TC-039778.step2.timeout-reversal.json, TD-TC-039778.step3.timeout-reversal.json<br>TC-039779 → TD-TC-039779.step1.purchase.json, TD-TC-039779.step2.timeout-reversal.json<br>TC-039788 → TD-TC-039788.step1.purchase.json, TD-TC-039788.step2.reversal.json<br>TC-039789 → TD-TC-039789.step1.purchase.json, TD-TC-039789.step2.reversal.json<br>TC-039790 → TD-TC-039790.step1.purchase.json, TD-TC-039790.step2.timeout-reversal.json<br>TC-039791 → TD-TC-039791.step1.purchase.json, TD-TC-039791.step2.timeout-reversal.json<br>TC-039792 → TD-TC-039792.step1.purchase.json, TD-TC-039792.step2.timeout-reversal.json<br>TC-039796 → TD-TC-039796.step1.purchase.json, TD-TC-039796.step2.timeout-reversal.json, TD-TC-039796.step3.timeout-reversal.json<br>TC-039797 → TD-TC-039797.step1.purchase.json, TD-TC-039797.step2.timeout-reversal.json<br>TC-039806 → TD-TC-039806.step1.purchase.json, TD-TC-039806.step2.reversal.json<br>TC-039807 → TD-TC-039807.step1.purchase.json, TD-TC-039807.step2.reversal.json<br>TC-039808 → TD-TC-039808.step1.purchase.json, TD-TC-039808.step2.timeout-reversal.json<br>TC-039809 → TD-TC-039809.step1.purchase.json, TD-TC-039809.step2.timeout-reversal.json<br>TC-039810 → TD-TC-039810.step1.purchase.json, TD-TC-039810.step2.timeout-reversal.json<br>TC-039814 → TD-TC-039814.step1.purchase.json, TD-TC-039814.step2.timeout-reversal.json, TD-TC-039814.step3.timeout-reversal.json<br>TC-039815 → TD-TC-039815.step1.purchase.json, TD-TC-039815.step2.timeout-reversal.json<br>TC-039839 → TD-TC-039839.step1.auth-only.json, TD-TC-039839.step2.cancellation.json<br>TC-039840 → TD-TC-039840.step1.auth-only.json, TD-TC-039840.step2.cancellation.json<br>TC-039841 → TD-TC-039841.step1.auth-only.json, TD-TC-039841.step2.completion.json<br>TC-039842 → TD-TC-039842.step1.auth-only.json, TD-TC-039842.step2.completion.json<br>TC-039851 → TD-TC-039851.step1.auth-only.json, TD-TC-039851.step2.cancellation.json, TD-TC-039851.step3.cancellation.json<br>TC-039855 → TD-TC-039855.step1.auth-only.json, TD-TC-039855.step2.completion.json<br>TC-039862 → TD-TC-039862.json<br>TC-039878 → TD-TC-039878.step1.auth-only.json, TD-TC-039878.step2.cancellation.json<br>TC-039879 → TD-TC-039879.step1.auth-only.json, TD-TC-039879.step2.cancellation.json<br>TC-039880 → TD-TC-039880.step1.auth-only.json, TD-TC-039880.step2.completion.json<br>TC-039881 → TD-TC-039881.step1.auth-only.json, TD-TC-039881.step2.completion.json<br>TC-039890 → TD-TC-039890.step1.auth-only.json, TD-TC-039890.step2.cancellation.json, TD-TC-039890.step3.cancellation.json<br>TC-039894 → TD-TC-039894.step1.auth-only.json, TD-TC-039894.step2.completion.json<br>TC-039913 → TD-TC-039913.step1.auth-only.json, TD-TC-039913.step2.cancellation.json<br>TC-039914 → TD-TC-039914.step1.auth-only.json, TD-TC-039914.step2.cancellation.json<br>TC-039915 → TD-TC-039915.step1.auth-only.json, TD-TC-039915.step2.completion.json<br>TC-039916 → TD-TC-039916.step1.auth-only.json, TD-TC-039916.step2.completion.json<br>TC-039925 → TD-TC-039925.step1.auth-only.json, TD-TC-039925.step2.cancellation.json, TD-TC-039925.step3.cancellation.json<br>TC-039929 → TD-TC-039929.step1.auth-only.json, TD-TC-039929.step2.completion.json<br>TC-039948 → TD-TC-039948.step1.auth-only.json, TD-TC-039948.step2.cancellation.json<br>TC-039949 → TD-TC-039949.step1.auth-only.json, TD-TC-039949.step2.cancellation.json<br>TC-039950 → TD-TC-039950.step1.auth-only.json, TD-TC-039950.step2.completion.json<br>TC-039951 → TD-TC-039951.step1.auth-only.json, TD-TC-039951.step2.completion.json<br>TC-039960 → TD-TC-039960.step1.auth-only.json, TD-TC-039960.step2.cancellation.json, TD-TC-039960.step3.cancellation.json<br>TC-039964 → TD-TC-039964.step1.auth-only.json, TD-TC-039964.step2.completion.json<br>TC-039971 → TD-TC-039971.step1.return.json, TD-TC-039971.step2.void-return.json<br>TC-039972 → TD-TC-039972.step1.return.json, TD-TC-039972.step2.void-return.json<br>TC-039974 → TD-TC-039974.step1.return.json, TD-TC-039974.step2.void-return.json, TD-TC-039974.step3.void-return.json<br>TC-039980 → TD-TC-039980.step1.return.json, TD-TC-039980.step2.void-return.json<br>TC-039981 → TD-TC-039981.step1.return.json, TD-TC-039981.step2.void-return.json<br>TC-039983 → TD-TC-039983.step1.return.json, TD-TC-039983.step2.void-return.json, TD-TC-039983.step3.void-return.json<br>TC-039989 → TD-TC-039989.step1.return.json, TD-TC-039989.step2.void-return.json<br>TC-039990 → TD-TC-039990.step1.return.json, TD-TC-039990.step2.void-return.json<br>TC-039992 → TD-TC-039992.step1.return.json, TD-TC-039992.step2.void-return.json, TD-TC-039992.step3.void-return.json<br>TC-039998 → TD-TC-039998.step1.return.json, TD-TC-039998.step2.void-return.json<br>TC-039999 → TD-TC-039999.step1.return.json, TD-TC-039999.step2.void-return.json<br>TC-040001 → TD-TC-040001.step1.return.json, TD-TC-040001.step2.void-return.json, TD-TC-040001.step3.void-return.json<br>TC-040031 → TD-TC-040031.step1.purchase.json, TD-TC-040031.step2.reversal.json, TD-TC-040031.step3.reversal.json<br>TC-040033 → TD-TC-040033.step1.purchase.json, TD-TC-040033.step2.reversal.json, TD-TC-040033.step3.reversal.json<br>TC-040035 → TD-TC-040035.step1.purchase.json, TD-TC-040035.step2.reversal.json, TD-TC-040035.step3.reversal.json<br>TC-040037 → TD-TC-040037.step1.purchase.json, TD-TC-040037.step2.reversal.json, TD-TC-040037.step3.reversal.json<br>TC-040056 → TD-TC-040056.json<br>TC-040057 → TD-TC-040057.json<br>TC-040058 → TD-TC-040058.json<br>TC-040060 → TD-TC-040060.json<br>TC-040062 → TD-TC-040062.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039752.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039753** (BR68_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039753.step1.purchase.json`, `TD-TC-039753.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039753.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533671239226767`**<br>• **Card Discretionary Block Data** = **`28111016622050902610`**<br>• **Encrypted PIN Block Data** = **`6E5B024866CCB5FB010F92F7108EC3A02D64`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039753.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5533671239226767`**<br>• **Card Discretionary Block Data** = **`2811`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397531`**<br>• **Approval Number** = **`ZOQ4T2`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-039753.step1.purchase.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data/TD-TC-039753.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040057 → TD-TC-040057.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040057** (BR68_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-040057.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5560909971605863`**<br>• **Card Discretionary Block Data** = **`27051016866004460210`**<br>• **Encrypted PIN Block Data** = **`39BBF0A4B21EE7FD4B7DF34DAD7D6FFC76AC`**<br>• **Sequence Number** = **`400571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-040057.json line 27](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data/TD-TC-040057.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-039751 → TD-TC-039751.json<br>TC-039757 → TD-TC-039757.json<br>TC-039758 → TD-TC-039758.step1.purchase.json, TD-TC-039758.step2.reversal.json<br>TC-039759 → TD-TC-039759.step1.purchase.json, TD-TC-039759.step2.timeout-reversal.json<br>TC-039762 → TD-TC-039762.step1.purchase.json, TD-TC-039762.step2.timeout-reversal.json<br>TC-039763 → TD-TC-039763.step1.purchase.json, TD-TC-039763.step2.timeout-reversal.json<br>TC-039764 → TD-TC-039764.step1.purchase.json, TD-TC-039764.step2.timeout-reversal.json, TD-TC-039764.step3.timeout-reversal.json, TD-TC-039764.step4.timeout-reversal.json<br>TC-039765 → TD-TC-039765.step1.purchase.json, TD-TC-039765.step2.reversal.json, TD-TC-039765.step3.totals.json<br>TC-039766 → TD-TC-039766.step1.purchase.json, TD-TC-039766.step2.totals.json<br>TC-039769 → TD-TC-039769.json<br>TC-039775 → TD-TC-039775.json<br>TC-039776 → TD-TC-039776.step1.purchase.json, TD-TC-039776.step2.reversal.json<br>TC-039777 → TD-TC-039777.step1.purchase.json, TD-TC-039777.step2.timeout-reversal.json<br>TC-039780 → TD-TC-039780.step1.purchase.json, TD-TC-039780.step2.timeout-reversal.json<br>TC-039781 → TD-TC-039781.step1.purchase.json, TD-TC-039781.step2.timeout-reversal.json<br>TC-039782 → TD-TC-039782.step1.purchase.json, TD-TC-039782.step2.timeout-reversal.json, TD-TC-039782.step3.timeout-reversal.json, TD-TC-039782.step4.timeout-reversal.json<br>TC-039783 → TD-TC-039783.step1.purchase.json, TD-TC-039783.step2.reversal.json, TD-TC-039783.step3.totals.json<br>TC-039784 → TD-TC-039784.step1.purchase.json, TD-TC-039784.step2.totals.json<br>TC-039787 → TD-TC-039787.json<br>TC-039793 → TD-TC-039793.json<br>TC-039794 → TD-TC-039794.step1.purchase.json, TD-TC-039794.step2.reversal.json<br>TC-039795 → TD-TC-039795.step1.purchase.json, TD-TC-039795.step2.timeout-reversal.json<br>TC-039798 → TD-TC-039798.step1.purchase.json, TD-TC-039798.step2.timeout-reversal.json<br>TC-039799 → TD-TC-039799.step1.purchase.json, TD-TC-039799.step2.timeout-reversal.json<br>TC-039800 → TD-TC-039800.step1.purchase.json, TD-TC-039800.step2.timeout-reversal.json, TD-TC-039800.step3.timeout-reversal.json, TD-TC-039800.step4.timeout-reversal.json<br>TC-039801 → TD-TC-039801.step1.purchase.json, TD-TC-039801.step2.reversal.json, TD-TC-039801.step3.totals.json<br>TC-039802 → TD-TC-039802.step1.purchase.json, TD-TC-039802.step2.totals.json<br>TC-039805 → TD-TC-039805.json<br>TC-039811 → TD-TC-039811.json<br>TC-039812 → TD-TC-039812.step1.purchase.json, TD-TC-039812.step2.reversal.json<br>TC-039813 → TD-TC-039813.step1.purchase.json, TD-TC-039813.step2.timeout-reversal.json<br>TC-039816 → TD-TC-039816.step1.purchase.json, TD-TC-039816.step2.timeout-reversal.json<br>TC-039817 → TD-TC-039817.step1.purchase.json, TD-TC-039817.step2.timeout-reversal.json<br>TC-039818 → TD-TC-039818.step1.purchase.json, TD-TC-039818.step2.timeout-reversal.json, TD-TC-039818.step3.timeout-reversal.json, TD-TC-039818.step4.timeout-reversal.json<br>TC-039819 → TD-TC-039819.step1.purchase.json, TD-TC-039819.step2.reversal.json, TD-TC-039819.step3.totals.json<br>TC-039820 → TD-TC-039820.step1.purchase.json, TD-TC-039820.step2.totals.json<br>TC-039823 → TD-TC-039823.step1.auth-only.json, TD-TC-039823.step2.cancellation.json<br>TC-039824 → TD-TC-039824.step1.auth-only.json, TD-TC-039824.step2.completion.json<br>TC-039825 → TD-TC-039825.json<br>TC-039827 → TD-TC-039827.json<br>TC-039828 → TD-TC-039828.json<br>TC-039829 → TD-TC-039829.json<br>TC-039830 → TD-TC-039830.json<br>TC-039831 → TD-TC-039831.json<br>TC-039833 → TD-TC-039833.json<br>TC-039834 → TD-TC-039834.json<br>TC-039835 → TD-TC-039835.json<br>TC-039836 → TD-TC-039836.json<br>TC-039843 → TD-TC-039843.json<br>TC-039845 → TD-TC-039845.step1.auth-only.json, TD-TC-039845.step2.cancellation.json<br>TC-039846 → TD-TC-039846.step1.auth-only.json, TD-TC-039846.step2.completion.json<br>TC-039847 → TD-TC-039847.step1.auth-only.json, TD-TC-039847.step2.completion.json, TD-TC-039847.step3.reversal.json<br>TC-039848 → TD-TC-039848.step1.auth-only.json, TD-TC-039848.step2.completion.json, TD-TC-039848.step3.timeout-reversal.json<br>TC-039849 → TD-TC-039849.step1.auth-only.json, TD-TC-039849.step2.completion.json<br>TC-039850 → TD-TC-039850.step1.auth-only.json, TD-TC-039850.step2.completion.json<br>TC-039852 → TD-TC-039852.step1.auth-only.json, TD-TC-039852.step2.cancellation.json, TD-TC-039852.step3.totals.json<br>TC-039853 → TD-TC-039853.step1.auth-only.json, TD-TC-039853.step2.completion.json, TD-TC-039853.step3.totals.json<br>TC-039854 → TD-TC-039854.step1.auth-only.json, TD-TC-039854.step2.totals.json<br>TC-039856 → TD-TC-039856.json<br>TC-039857 → TD-TC-039857.json<br>TC-039860 → TD-TC-039860.json<br>TC-039861 → TD-TC-039861.json<br>TC-039863 → TD-TC-039863.json<br>TC-039864 → TD-TC-039864.json<br>TC-039866 → TD-TC-039866.json<br>TC-039867 → TD-TC-039867.json<br>TC-039868 → TD-TC-039868.json<br>TC-039869 → TD-TC-039869.json<br>TC-039870 → TD-TC-039870.json<br>TC-039872 → TD-TC-039872.json<br>TC-039873 → TD-TC-039873.json<br>TC-039874 → TD-TC-039874.json<br>TC-039875 → TD-TC-039875.json<br>TC-039882 → TD-TC-039882.json<br>TC-039884 → TD-TC-039884.step1.auth-only.json, TD-TC-039884.step2.cancellation.json<br>TC-039885 → TD-TC-039885.step1.auth-only.json, TD-TC-039885.step2.completion.json<br>TC-039886 → TD-TC-039886.step1.auth-only.json, TD-TC-039886.step2.completion.json, TD-TC-039886.step3.reversal.json<br>TC-039887 → TD-TC-039887.step1.auth-only.json, TD-TC-039887.step2.completion.json, TD-TC-039887.step3.timeout-reversal.json<br>TC-039888 → TD-TC-039888.step1.auth-only.json, TD-TC-039888.step2.completion.json<br>TC-039889 → TD-TC-039889.step1.auth-only.json, TD-TC-039889.step2.completion.json<br>TC-039891 → TD-TC-039891.step1.auth-only.json, TD-TC-039891.step2.cancellation.json, TD-TC-039891.step3.totals.json<br>TC-039892 → TD-TC-039892.step1.auth-only.json, TD-TC-039892.step2.completion.json, TD-TC-039892.step3.totals.json<br>TC-039893 → TD-TC-039893.step1.auth-only.json, TD-TC-039893.step2.totals.json<br>TC-039895 → TD-TC-039895.json<br>TC-039896 → TD-TC-039896.json<br>TC-039899 → TD-TC-039899.json<br>TC-039901 → TD-TC-039901.json<br>TC-039902 → TD-TC-039902.json<br>TC-039903 → TD-TC-039903.json<br>TC-039904 → TD-TC-039904.json<br>TC-039905 → TD-TC-039905.json<br>TC-039907 → TD-TC-039907.json<br>TC-039908 → TD-TC-039908.json<br>TC-039909 → TD-TC-039909.json<br>TC-039910 → TD-TC-039910.json<br>TC-039917 → TD-TC-039917.json<br>TC-039919 → TD-TC-039919.step1.auth-only.json, TD-TC-039919.step2.cancellation.json<br>TC-039920 → TD-TC-039920.step1.auth-only.json, TD-TC-039920.step2.completion.json<br>TC-039921 → TD-TC-039921.step1.auth-only.json, TD-TC-039921.step2.completion.json, TD-TC-039921.step3.reversal.json<br>TC-039922 → TD-TC-039922.step1.auth-only.json, TD-TC-039922.step2.completion.json, TD-TC-039922.step3.timeout-reversal.json<br>TC-039923 → TD-TC-039923.step1.auth-only.json, TD-TC-039923.step2.completion.json<br>TC-039924 → TD-TC-039924.step1.auth-only.json, TD-TC-039924.step2.completion.json<br>TC-039926 → TD-TC-039926.step1.auth-only.json, TD-TC-039926.step2.cancellation.json, TD-TC-039926.step3.totals.json<br>TC-039927 → TD-TC-039927.step1.auth-only.json, TD-TC-039927.step2.completion.json, TD-TC-039927.step3.totals.json<br>TC-039928 → TD-TC-039928.step1.auth-only.json, TD-TC-039928.step2.totals.json<br>TC-039930 → TD-TC-039930.json<br>TC-039931 → TD-TC-039931.json<br>TC-039934 → TD-TC-039934.json<br>TC-039936 → TD-TC-039936.json<br>TC-039937 → TD-TC-039937.json<br>TC-039938 → TD-TC-039938.json<br>TC-039939 → TD-TC-039939.json<br>TC-039940 → TD-TC-039940.json<br>TC-039942 → TD-TC-039942.json<br>TC-039943 → TD-TC-039943.json<br>TC-039944 → TD-TC-039944.json<br>TC-039945 → TD-TC-039945.json<br>TC-039952 → TD-TC-039952.json<br>TC-039954 → TD-TC-039954.step1.auth-only.json, TD-TC-039954.step2.cancellation.json<br>TC-039955 → TD-TC-039955.step1.auth-only.json, TD-TC-039955.step2.completion.json<br>TC-039956 → TD-TC-039956.step1.auth-only.json, TD-TC-039956.step2.completion.json, TD-TC-039956.step3.reversal.json<br>TC-039957 → TD-TC-039957.step1.auth-only.json, TD-TC-039957.step2.completion.json, TD-TC-039957.step3.timeout-reversal.json<br>TC-039958 → TD-TC-039958.step1.auth-only.json, TD-TC-039958.step2.completion.json<br>TC-039959 → TD-TC-039959.step1.auth-only.json, TD-TC-039959.step2.completion.json<br>TC-039961 → TD-TC-039961.step1.auth-only.json, TD-TC-039961.step2.cancellation.json, TD-TC-039961.step3.totals.json<br>TC-039962 → TD-TC-039962.step1.auth-only.json, TD-TC-039962.step2.completion.json, TD-TC-039962.step3.totals.json<br>TC-039963 → TD-TC-039963.step1.auth-only.json, TD-TC-039963.step2.totals.json<br>TC-039965 → TD-TC-039965.json<br>TC-039966 → TD-TC-039966.json<br>TC-039969 → TD-TC-039969.step1.return.json, TD-TC-039969.step2.void-return.json<br>TC-039970 → TD-TC-039970.json<br>TC-039973 → TD-TC-039973.step1.return.json, TD-TC-039973.step2.void-return.json<br>TC-039975 → TD-TC-039975.step1.return.json, TD-TC-039975.step2.void-return.json, TD-TC-039975.step3.totals.json<br>TC-039976 → TD-TC-039976.step1.return.json, TD-TC-039976.step2.totals.json<br>TC-039979 → TD-TC-039979.json<br>TC-039982 → TD-TC-039982.step1.return.json, TD-TC-039982.step2.void-return.json<br>TC-039984 → TD-TC-039984.step1.return.json, TD-TC-039984.step2.void-return.json, TD-TC-039984.step3.totals.json<br>TC-039985 → TD-TC-039985.step1.return.json, TD-TC-039985.step2.totals.json<br>TC-039988 → TD-TC-039988.json<br>TC-039991 → TD-TC-039991.step1.return.json, TD-TC-039991.step2.void-return.json<br>TC-039993 → TD-TC-039993.step1.return.json, TD-TC-039993.step2.void-return.json, TD-TC-039993.step3.totals.json<br>TC-039994 → TD-TC-039994.step1.return.json, TD-TC-039994.step2.totals.json<br>TC-039997 → TD-TC-039997.json<br>TC-040000 → TD-TC-040000.step1.return.json, TD-TC-040000.step2.void-return.json<br>TC-040002 → TD-TC-040002.step1.return.json, TD-TC-040002.step2.void-return.json, TD-TC-040002.step3.totals.json<br>TC-040003 → TD-TC-040003.step1.return.json, TD-TC-040003.step2.totals.json<br>TC-040006 → TD-TC-040006.json<br>TC-040007 → TD-TC-040007.step1.balance-inquiry.json, TD-TC-040007.step2.totals.json<br>TC-040010 → TD-TC-040010.json<br>TC-040011 → TD-TC-040011.step1.balance-inquiry.json, TD-TC-040011.step2.totals.json<br>TC-040014 → TD-TC-040014.json<br>TC-040015 → TD-TC-040015.step1.balance-inquiry.json, TD-TC-040015.step2.totals.json<br>TC-040018 → TD-TC-040018.json<br>TC-040019 → TD-TC-040019.step1.balance-inquiry.json, TD-TC-040019.step2.totals.json<br>TC-040022 → TD-TC-040022.json<br>TC-040023 → TD-TC-040023.json<br>TC-040024 → TD-TC-040024.json<br>TC-040025 → TD-TC-040025.json<br>TC-040026 → TD-TC-040026.json<br>TC-040027 → TD-TC-040027.json<br>TC-040028 → TD-TC-040028.json<br>TC-040029 → TD-TC-040029.json<br>TC-040030 → TD-TC-040030.json<br>TC-040032 → TD-TC-040032.json<br>TC-040034 → TD-TC-040034.json<br>TC-040036 → TD-TC-040036.json<br>TC-040038 → TD-TC-040038.json<br>TC-040040 → TD-TC-040040.json<br>TC-040042 → TD-TC-040042.json<br>TC-040044 → TD-TC-040044.json<br>TC-040046 → TD-TC-040046.json<br>TC-040047 → TD-TC-040047.json<br>TC-040048 → TD-TC-040048.json<br>TC-040049 → TD-TC-040049.json<br>TC-040050 → TD-TC-040050.json<br>TC-040051 → TD-TC-040051.json<br>TC-040052 → TD-TC-040052.json<br>TC-040053 → TD-TC-040053.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039750.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039751** (BR68_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039751.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5563435752795332`**<br>• **Card Discretionary Block Data** = **`31041017843194811710`**<br>• **Encrypted PIN Block Data** = **`0B26EB252CFD8C74F132D62531F0C6ED1546`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397511`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-039751.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data/TD-TC-039751.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-039766 → TD-TC-039766.step1.purchase.json, TD-TC-039766.step2.totals.json<br>TC-039784 → TD-TC-039784.step1.purchase.json, TD-TC-039784.step2.totals.json<br>TC-039802 → TD-TC-039802.step1.purchase.json, TD-TC-039802.step2.totals.json<br>TC-039820 → TD-TC-039820.step1.purchase.json, TD-TC-039820.step2.totals.json<br>TC-039853 → TD-TC-039853.step1.auth-only.json, TD-TC-039853.step2.completion.json, TD-TC-039853.step3.totals.json<br>TC-039854 → TD-TC-039854.step1.auth-only.json, TD-TC-039854.step2.totals.json<br>TC-039892 → TD-TC-039892.step1.auth-only.json, TD-TC-039892.step2.completion.json, TD-TC-039892.step3.totals.json<br>TC-039893 → TD-TC-039893.step1.auth-only.json, TD-TC-039893.step2.totals.json<br>TC-039927 → TD-TC-039927.step1.auth-only.json, TD-TC-039927.step2.completion.json, TD-TC-039927.step3.totals.json<br>TC-039928 → TD-TC-039928.step1.auth-only.json, TD-TC-039928.step2.totals.json<br>TC-039962 → TD-TC-039962.step1.auth-only.json, TD-TC-039962.step2.completion.json, TD-TC-039962.step3.totals.json<br>TC-039963 → TD-TC-039963.step1.auth-only.json, TD-TC-039963.step2.totals.json<br>TC-039975 → TD-TC-039975.step1.return.json, TD-TC-039975.step2.void-return.json, TD-TC-039975.step3.totals.json<br>TC-039976 → TD-TC-039976.step1.return.json, TD-TC-039976.step2.totals.json<br>TC-039984 → TD-TC-039984.step1.return.json, TD-TC-039984.step2.void-return.json, TD-TC-039984.step3.totals.json<br>TC-039985 → TD-TC-039985.step1.return.json, TD-TC-039985.step2.totals.json<br>TC-039993 → TD-TC-039993.step1.return.json, TD-TC-039993.step2.void-return.json, TD-TC-039993.step3.totals.json<br>TC-039994 → TD-TC-039994.step1.return.json, TD-TC-039994.step2.totals.json<br>TC-040002 → TD-TC-040002.step1.return.json, TD-TC-040002.step2.void-return.json, TD-TC-040002.step3.totals.json<br>TC-040003 → TD-TC-040003.step1.return.json, TD-TC-040003.step2.totals.json<br>TC-040007 → TD-TC-040007.step1.balance-inquiry.json, TD-TC-040007.step2.totals.json<br>TC-040011 → TD-TC-040011.step1.balance-inquiry.json, TD-TC-040011.step2.totals.json<br>TC-040015 → TD-TC-040015.step1.balance-inquiry.json, TD-TC-040015.step2.totals.json<br>TC-040019 → TD-TC-040019.step1.balance-inquiry.json, TD-TC-040019.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039766** (BR68_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-039766.step1.purchase.json`, `TD-TC-039766.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039766.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532554773764032`**<br>• **Card Discretionary Block Data** = **`28091012416591603110`**<br>• **Encrypted PIN Block Data** = **`9E192F3BDF8523A04A26C0F3FDC5B41950EB`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039766.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`78N1V6FY`**<br>• **Software Version** = **`4QF7GXM1`**<br>• **Firmware Version** = **`KCCVS7D1`**<br>• **Sequence Number** = **`397662`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-039766.step2.totals.json line 20](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_data/TD-TC-039766.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-039758 → TD-TC-039758.step1.purchase.json, TD-TC-039758.step2.reversal.json<br>TC-039759 → TD-TC-039759.step1.purchase.json, TD-TC-039759.step2.timeout-reversal.json<br>TC-039760 → TD-TC-039760.step1.purchase.json, TD-TC-039760.step2.timeout-reversal.json, TD-TC-039760.step3.timeout-reversal.json<br>TC-039762 → TD-TC-039762.step1.purchase.json, TD-TC-039762.step2.timeout-reversal.json<br>TC-039763 → TD-TC-039763.step1.purchase.json, TD-TC-039763.step2.timeout-reversal.json<br>TC-039764 → TD-TC-039764.step1.purchase.json, TD-TC-039764.step2.timeout-reversal.json, TD-TC-039764.step3.timeout-reversal.json, TD-TC-039764.step4.timeout-reversal.json<br>TC-039765 → TD-TC-039765.step1.purchase.json, TD-TC-039765.step2.reversal.json, TD-TC-039765.step3.totals.json<br>TC-039776 → TD-TC-039776.step1.purchase.json, TD-TC-039776.step2.reversal.json<br>TC-039777 → TD-TC-039777.step1.purchase.json, TD-TC-039777.step2.timeout-reversal.json<br>TC-039778 → TD-TC-039778.step1.purchase.json, TD-TC-039778.step2.timeout-reversal.json, TD-TC-039778.step3.timeout-reversal.json<br>TC-039780 → TD-TC-039780.step1.purchase.json, TD-TC-039780.step2.timeout-reversal.json<br>TC-039781 → TD-TC-039781.step1.purchase.json, TD-TC-039781.step2.timeout-reversal.json<br>TC-039782 → TD-TC-039782.step1.purchase.json, TD-TC-039782.step2.timeout-reversal.json, TD-TC-039782.step3.timeout-reversal.json, TD-TC-039782.step4.timeout-reversal.json<br>TC-039783 → TD-TC-039783.step1.purchase.json, TD-TC-039783.step2.reversal.json, TD-TC-039783.step3.totals.json<br>TC-039794 → TD-TC-039794.step1.purchase.json, TD-TC-039794.step2.reversal.json<br>TC-039795 → TD-TC-039795.step1.purchase.json, TD-TC-039795.step2.timeout-reversal.json<br>TC-039796 → TD-TC-039796.step1.purchase.json, TD-TC-039796.step2.timeout-reversal.json, TD-TC-039796.step3.timeout-reversal.json<br>TC-039798 → TD-TC-039798.step1.purchase.json, TD-TC-039798.step2.timeout-reversal.json<br>TC-039799 → TD-TC-039799.step1.purchase.json, TD-TC-039799.step2.timeout-reversal.json<br>TC-039800 → TD-TC-039800.step1.purchase.json, TD-TC-039800.step2.timeout-reversal.json, TD-TC-039800.step3.timeout-reversal.json, TD-TC-039800.step4.timeout-reversal.json<br>TC-039801 → TD-TC-039801.step1.purchase.json, TD-TC-039801.step2.reversal.json, TD-TC-039801.step3.totals.json<br>TC-039812 → TD-TC-039812.step1.purchase.json, TD-TC-039812.step2.reversal.json<br>TC-039813 → TD-TC-039813.step1.purchase.json, TD-TC-039813.step2.timeout-reversal.json<br>TC-039814 → TD-TC-039814.step1.purchase.json, TD-TC-039814.step2.timeout-reversal.json, TD-TC-039814.step3.timeout-reversal.json<br>TC-039816 → TD-TC-039816.step1.purchase.json, TD-TC-039816.step2.timeout-reversal.json<br>TC-039817 → TD-TC-039817.step1.purchase.json, TD-TC-039817.step2.timeout-reversal.json<br>TC-039818 → TD-TC-039818.step1.purchase.json, TD-TC-039818.step2.timeout-reversal.json, TD-TC-039818.step3.timeout-reversal.json, TD-TC-039818.step4.timeout-reversal.json<br>TC-039819 → TD-TC-039819.step1.purchase.json, TD-TC-039819.step2.reversal.json, TD-TC-039819.step3.totals.json<br>TC-039823 → TD-TC-039823.step1.auth-only.json, TD-TC-039823.step2.cancellation.json<br>TC-039845 → TD-TC-039845.step1.auth-only.json, TD-TC-039845.step2.cancellation.json<br>TC-039847 → TD-TC-039847.step1.auth-only.json, TD-TC-039847.step2.completion.json, TD-TC-039847.step3.reversal.json<br>TC-039848 → TD-TC-039848.step1.auth-only.json, TD-TC-039848.step2.completion.json, TD-TC-039848.step3.timeout-reversal.json<br>TC-039851 → TD-TC-039851.step1.auth-only.json, TD-TC-039851.step2.cancellation.json, TD-TC-039851.step3.cancellation.json<br>TC-039852 → TD-TC-039852.step1.auth-only.json, TD-TC-039852.step2.cancellation.json, TD-TC-039852.step3.totals.json<br>TC-039863 → TD-TC-039863.json<br>TC-039884 → TD-TC-039884.step1.auth-only.json, TD-TC-039884.step2.cancellation.json<br>TC-039886 → TD-TC-039886.step1.auth-only.json, TD-TC-039886.step2.completion.json, TD-TC-039886.step3.reversal.json<br>TC-039887 → TD-TC-039887.step1.auth-only.json, TD-TC-039887.step2.completion.json, TD-TC-039887.step3.timeout-reversal.json<br>TC-039890 → TD-TC-039890.step1.auth-only.json, TD-TC-039890.step2.cancellation.json, TD-TC-039890.step3.cancellation.json<br>TC-039891 → TD-TC-039891.step1.auth-only.json, TD-TC-039891.step2.cancellation.json, TD-TC-039891.step3.totals.json<br>TC-039919 → TD-TC-039919.step1.auth-only.json, TD-TC-039919.step2.cancellation.json<br>TC-039921 → TD-TC-039921.step1.auth-only.json, TD-TC-039921.step2.completion.json, TD-TC-039921.step3.reversal.json<br>TC-039922 → TD-TC-039922.step1.auth-only.json, TD-TC-039922.step2.completion.json, TD-TC-039922.step3.timeout-reversal.json<br>TC-039925 → TD-TC-039925.step1.auth-only.json, TD-TC-039925.step2.cancellation.json, TD-TC-039925.step3.cancellation.json<br>TC-039926 → TD-TC-039926.step1.auth-only.json, TD-TC-039926.step2.cancellation.json, TD-TC-039926.step3.totals.json<br>TC-039954 → TD-TC-039954.step1.auth-only.json, TD-TC-039954.step2.cancellation.json<br>TC-039956 → TD-TC-039956.step1.auth-only.json, TD-TC-039956.step2.completion.json, TD-TC-039956.step3.reversal.json<br>TC-039957 → TD-TC-039957.step1.auth-only.json, TD-TC-039957.step2.completion.json, TD-TC-039957.step3.timeout-reversal.json<br>TC-039960 → TD-TC-039960.step1.auth-only.json, TD-TC-039960.step2.cancellation.json, TD-TC-039960.step3.cancellation.json<br>TC-039961 → TD-TC-039961.step1.auth-only.json, TD-TC-039961.step2.cancellation.json, TD-TC-039961.step3.totals.json<br>TC-039969 → TD-TC-039969.step1.return.json, TD-TC-039969.step2.void-return.json<br>TC-039970 → TD-TC-039970.json<br>TC-039971 → TD-TC-039971.step1.return.json, TD-TC-039971.step2.void-return.json<br>TC-039972 → TD-TC-039972.step1.return.json, TD-TC-039972.step2.void-return.json<br>TC-039973 → TD-TC-039973.step1.return.json, TD-TC-039973.step2.void-return.json<br>TC-039974 → TD-TC-039974.step1.return.json, TD-TC-039974.step2.void-return.json, TD-TC-039974.step3.void-return.json<br>TC-039975 → TD-TC-039975.step1.return.json, TD-TC-039975.step2.void-return.json, TD-TC-039975.step3.totals.json<br>TC-039976 → TD-TC-039976.step1.return.json, TD-TC-039976.step2.totals.json<br>TC-039979 → TD-TC-039979.json<br>TC-039980 → TD-TC-039980.step1.return.json, TD-TC-039980.step2.void-return.json<br>TC-039981 → TD-TC-039981.step1.return.json, TD-TC-039981.step2.void-return.json<br>TC-039982 → TD-TC-039982.step1.return.json, TD-TC-039982.step2.void-return.json<br>TC-039983 → TD-TC-039983.step1.return.json, TD-TC-039983.step2.void-return.json, TD-TC-039983.step3.void-return.json<br>TC-039984 → TD-TC-039984.step1.return.json, TD-TC-039984.step2.void-return.json, TD-TC-039984.step3.totals.json<br>TC-039985 → TD-TC-039985.step1.return.json, TD-TC-039985.step2.totals.json<br>TC-039988 → TD-TC-039988.json<br>TC-039989 → TD-TC-039989.step1.return.json, TD-TC-039989.step2.void-return.json<br>TC-039990 → TD-TC-039990.step1.return.json, TD-TC-039990.step2.void-return.json<br>TC-039991 → TD-TC-039991.step1.return.json, TD-TC-039991.step2.void-return.json<br>TC-039992 → TD-TC-039992.step1.return.json, TD-TC-039992.step2.void-return.json, TD-TC-039992.step3.void-return.json<br>TC-039993 → TD-TC-039993.step1.return.json, TD-TC-039993.step2.void-return.json, TD-TC-039993.step3.totals.json<br>TC-039994 → TD-TC-039994.step1.return.json, TD-TC-039994.step2.totals.json<br>TC-039997 → TD-TC-039997.json<br>TC-039998 → TD-TC-039998.step1.return.json, TD-TC-039998.step2.void-return.json<br>TC-039999 → TD-TC-039999.step1.return.json, TD-TC-039999.step2.void-return.json<br>TC-040000 → TD-TC-040000.step1.return.json, TD-TC-040000.step2.void-return.json<br>TC-040001 → TD-TC-040001.step1.return.json, TD-TC-040001.step2.void-return.json, TD-TC-040001.step3.void-return.json<br>TC-040002 → TD-TC-040002.step1.return.json, TD-TC-040002.step2.void-return.json, TD-TC-040002.step3.totals.json<br>TC-040003 → TD-TC-040003.step1.return.json, TD-TC-040003.step2.totals.json<br>TC-040006 → TD-TC-040006.json<br>TC-040007 → TD-TC-040007.step1.balance-inquiry.json, TD-TC-040007.step2.totals.json<br>TC-040010 → TD-TC-040010.json<br>TC-040011 → TD-TC-040011.step1.balance-inquiry.json, TD-TC-040011.step2.totals.json<br>TC-040014 → TD-TC-040014.json<br>TC-040015 → TD-TC-040015.step1.balance-inquiry.json, TD-TC-040015.step2.totals.json<br>TC-040018 → TD-TC-040018.json<br>TC-040019 → TD-TC-040019.step1.balance-inquiry.json, TD-TC-040019.step2.totals.json<br>TC-040031 → TD-TC-040031.step1.purchase.json, TD-TC-040031.step2.reversal.json, TD-TC-040031.step3.reversal.json<br>TC-040033 → TD-TC-040033.step1.purchase.json, TD-TC-040033.step2.reversal.json, TD-TC-040033.step3.reversal.json<br>TC-040035 → TD-TC-040035.step1.purchase.json, TD-TC-040035.step2.reversal.json, TD-TC-040035.step3.reversal.json<br>TC-040037 → TD-TC-040037.step1.purchase.json, TD-TC-040037.step2.reversal.json, TD-TC-040037.step3.reversal.json<br>TC-040046 → TD-TC-040046.json<br>TC-040047 → TD-TC-040047.json<br>TC-040048 → TD-TC-040048.json<br>TC-040049 → TD-TC-040049.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-039750.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039758** (BR68_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-039758.step1.purchase.json`, `TD-TC-039758.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039758.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533457834866136`**<br>• **Card Discretionary Block Data** = **`29121017665661063310`**<br>• **Encrypted PIN Block Data** = **`BCB75198C7CC4490490C1C290D5F0914C093`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039758.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5533457834866136`**<br>• **Card Discretionary Block Data** = **`2912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397581`**<br>• **Approval Number** = **`UHB8ZQ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-039825 → TD-TC-039825.json<br>TC-039833 → TD-TC-039833.json<br>TC-039843 → TD-TC-039843.json<br>TC-039864 → TD-TC-039864.json<br>TC-039872 → TD-TC-039872.json<br>TC-039882 → TD-TC-039882.json<br>TC-039899 → TD-TC-039899.json<br>TC-039907 → TD-TC-039907.json<br>TC-039917 → TD-TC-039917.json<br>TC-039934 → TD-TC-039934.json<br>TC-039942 → TD-TC-039942.json<br>TC-039952 → TD-TC-039952.json<br>TC-040056 → TD-TC-040056.json<br>TC-040057 → TD-TC-040057.json<br>TC-040058 → TD-TC-040058.json<br>TC-040060 → TD-TC-040060.json<br>TC-040062 → TD-TC-040062.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039825** (BR68_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-039825.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5569301267742421`**<br>• **Card Discretionary Block Data** = **`30021011192001031210`**<br>• **Encrypted PIN Block Data** = **`3BAE0F09AE8683C2481883D3C1CB9393557A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`398251`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/a_toda_hora_global_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-039750`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-039750; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `efbc5fae`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039750** (BR68_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-039750.step1.purchase.json`, `TD-TC-039750.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-039750; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-039853`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened TC-039853 (Authorization Only then Purchase/Capture then totals); whether the AO bucket is still sent after the authorization is completed is not decided by a rule - NEEDS_SME.<br><br>**Action:** AO bucket after completion - not stated<br><br>**Recorded review:** `36f62447`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039853** (BR68_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-039853.step1.auth-only.json`, `TD-TC-039853.step2.completion.json`, `TD-TC-039853.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `DB   only (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-039853 (Authorization Only then Purchase/Capture then totals); whether the AO bucket is still sent after the authorization is completed is not decided by a rule - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** AO bucket after completion - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-039976`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened TC-039976 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME.<br><br>**Action:** negative net amount representation - not stated<br><br>**Recorded review:** `3a9a4cba`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039976** (BR68_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-039976.step1.return.json`, `TD-TC-039976.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-039976 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** negative net amount representation - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-039756 → TD-TC-039756.step1.purchase.json, TD-TC-039756.step2.timeout-reversal.json<br>TC-039771 → TD-TC-039771.step1.purchase.json, TD-TC-039771.step2.reversal.json<br>TC-039774 → TD-TC-039774.step1.purchase.json, TD-TC-039774.step2.timeout-reversal.json<br>TC-039789 → TD-TC-039789.step1.purchase.json, TD-TC-039789.step2.reversal.json<br>TC-039792 → TD-TC-039792.step1.purchase.json, TD-TC-039792.step2.timeout-reversal.json<br>TC-039807 → TD-TC-039807.step1.purchase.json, TD-TC-039807.step2.reversal.json<br>TC-039810 → TD-TC-039810.step1.purchase.json, TD-TC-039810.step2.timeout-reversal.json<br>TC-039840 → TD-TC-039840.step1.auth-only.json, TD-TC-039840.step2.cancellation.json<br>TC-039842 → TD-TC-039842.step1.auth-only.json, TD-TC-039842.step2.completion.json<br>TC-039879 → TD-TC-039879.step1.auth-only.json, TD-TC-039879.step2.cancellation.json<br>TC-039881 → TD-TC-039881.step1.auth-only.json, TD-TC-039881.step2.completion.json<br>TC-039914 → TD-TC-039914.step1.auth-only.json, TD-TC-039914.step2.cancellation.json<br>TC-039916 → TD-TC-039916.step1.auth-only.json, TD-TC-039916.step2.completion.json<br>TC-039949 → TD-TC-039949.step1.auth-only.json, TD-TC-039949.step2.cancellation.json<br>TC-039951 → TD-TC-039951.step1.auth-only.json, TD-TC-039951.step2.completion.json<br>TC-039972 → TD-TC-039972.step1.return.json, TD-TC-039972.step2.void-return.json<br>TC-039981 → TD-TC-039981.step1.return.json, TD-TC-039981.step2.void-return.json<br>TC-039990 → TD-TC-039990.step1.return.json, TD-TC-039990.step2.void-return.json<br>TC-039999 → TD-TC-039999.step1.return.json, TD-TC-039999.step2.void-return.json<br>TC-040058 → TD-TC-040058.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039756** (BR68_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039756.step1.purchase.json`, `TD-TC-039756.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-039756.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-039752`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TC-039752; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `fc197730`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039752** (BR68_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039752.step1.purchase.json`, `TD-TC-039752.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-039752; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-039862`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-039862 and ATL105 2026-3 PDF p.95; Section 10.2.2 lists the transactions supported for debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `187e28d6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039862** (BR68_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Global Debit card (transaction not supported) → declined<br>**File:** `TD-TC-039862.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-039862 and ATL105 2026-3 PDF p.95; Section 10.2.2 lists the transactions supported for debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-039750`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TC-039750; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `91b05924`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039750** (BR68_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-039750.step1.purchase.json`, `TD-TC-039750.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-039750; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-039753`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TC-039753; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br><br>**Conclusion:** a terminal set up at BUYPASS<br><br>**Recorded review:** `c68177bb`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_debit/A_Toda_Hora_Global_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039753** (BR68_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039753.step1.purchase.json`, `TD-TC-039753.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-039753; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a terminal set up at BUYPASS

</td>
</tr>
</tbody>
</table>
