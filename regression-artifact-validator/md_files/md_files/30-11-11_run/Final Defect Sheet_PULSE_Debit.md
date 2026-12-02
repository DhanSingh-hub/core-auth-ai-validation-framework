# Run Set 30-11-2026: Defect Sheet (PULSE Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/pulse_debit/test_cases/test_cases.jsonl>) (412 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/pulse_debit/test_data>) (714 files)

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

**Main:** `atl105-full-generated-290249d4cc`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `pulse_debit:main:20261201-155037-30ff2f` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 411 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [PULSE_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md>) · easy-read: [PULSE_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md>)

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

6-8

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

9-13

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

14-17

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

§ Main: all 8 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-8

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

9-13

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

14-17

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `pulse_debit@20261201-155037-30ff2f`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**18 TCs** (Main)<br>TC-014935 → TD-TC-014935.step1.auth-only.json, TD-TC-014935.step2.completion.json, TD-TC-014935.step3.totals.json<br>TC-014936 → TD-TC-014936.step1.auth-only.json, TD-TC-014936.step2.totals.json<br>TC-014981 → TD-TC-014981.step1.auth-only.json, TD-TC-014981.step2.completion.json, TD-TC-014981.step3.totals.json<br>TC-014982 → TD-TC-014982.step1.auth-only.json, TD-TC-014982.step2.totals.json<br>TC-015017 → TD-TC-015017.step1.auth-only.json, TD-TC-015017.step2.completion.json, TD-TC-015017.step3.totals.json<br>TC-015018 → TD-TC-015018.step1.auth-only.json, TD-TC-015018.step2.totals.json<br>TC-015052 → TD-TC-015052.step1.auth-only.json, TD-TC-015052.step2.completion.json, TD-TC-015052.step3.totals.json<br>TC-015053 → TD-TC-015053.step1.auth-only.json, TD-TC-015053.step2.totals.json<br>TC-015087 → TD-TC-015087.step1.auth-only.json, TD-TC-015087.step2.completion.json, TD-TC-015087.step3.totals.json<br>TC-015088 → TD-TC-015088.step1.auth-only.json, TD-TC-015088.step2.totals.json<br>TC-015122 → TD-TC-015122.step1.auth-only.json, TD-TC-015122.step2.completion.json, TD-TC-015122.step3.totals.json<br>TC-015123 → TD-TC-015123.step1.auth-only.json, TD-TC-015123.step2.totals.json<br>TC-015136 → TD-TC-015136.step1.return.json, TD-TC-015136.step2.void-return.json, TD-TC-015136.step3.totals.json<br>TC-015145 → TD-TC-015145.step1.return.json, TD-TC-015145.step2.void-return.json, TD-TC-015145.step3.totals.json<br>TC-015154 → TD-TC-015154.step1.return.json, TD-TC-015154.step2.void-return.json, TD-TC-015154.step3.totals.json<br>TC-015162 → TD-TC-015162.step1.return.json, TD-TC-015162.step2.void-return.json, TD-TC-015162.step3.totals.json<br>TC-015170 → TD-TC-015170.step1.return.json, TD-TC-015170.step2.void-return.json, TD-TC-015170.step3.totals.json<br>TC-015178 → TD-TC-015178.step1.return.json, TD-TC-015178.step2.void-return.json, TD-TC-015178.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014935** (BR8_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014935.step1.auth-only.json`, `TD-TC-014935.step2.completion.json`, `TD-TC-014935.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-014935.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5568998191603552`**<br>• **Card Discretionary Block Data** = **`27052018260274438910`**<br>• **Encrypted PIN Block Data** = **`6147AD7371F10C71224A20E2E0025A934D86`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`149351`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-014935.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568998191603552`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`149351`**<br>• **Approval Number** = **`GW08S0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-014935.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DJE6JNJ3`**<br>• **Software Version** = **`FOBKU4U5`**<br>• **Firmware Version** = **`L7GRR60C`**<br>• **Sequence Number** = **`149352`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-014935.step3.totals.json line 5](<../../../../30_11_11_full_run/pulse_debit/test_data/TD-TC-014935.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-014801 → TD-TC-014801.step1.purchase.json, TD-TC-014801.step2.reversal.json<br>TC-014802 → TD-TC-014802.step1.purchase.json, TD-TC-014802.step2.timeout-reversal.json<br>TC-014803 → TD-TC-014803.step1.purchase.json, TD-TC-014803.step2.timeout-reversal.json<br>TC-014804 → TD-TC-014804.step1.purchase.json, TD-TC-014804.step2.timeout-reversal.json<br>TC-014808 → TD-TC-014808.step1.purchase.json, TD-TC-014808.step2.timeout-reversal.json, TD-TC-014808.step3.timeout-reversal.json<br>TC-014809 → TD-TC-014809.step1.purchase.json, TD-TC-014809.step2.timeout-reversal.json<br>TC-014818 → TD-TC-014818.step1.purchase.json, TD-TC-014818.step2.reversal.json<br>TC-014819 → TD-TC-014819.step1.purchase.json, TD-TC-014819.step2.reversal.json<br>TC-014820 → TD-TC-014820.step1.purchase.json, TD-TC-014820.step2.timeout-reversal.json<br>TC-014821 → TD-TC-014821.step1.purchase.json, TD-TC-014821.step2.timeout-reversal.json<br>TC-014822 → TD-TC-014822.step1.purchase.json, TD-TC-014822.step2.timeout-reversal.json<br>TC-014826 → TD-TC-014826.step1.purchase.json, TD-TC-014826.step2.timeout-reversal.json, TD-TC-014826.step3.timeout-reversal.json<br>TC-014827 → TD-TC-014827.step1.purchase.json, TD-TC-014827.step2.timeout-reversal.json<br>TC-014836 → TD-TC-014836.step1.purchase.json, TD-TC-014836.step2.reversal.json<br>TC-014837 → TD-TC-014837.step1.purchase.json, TD-TC-014837.step2.reversal.json<br>TC-014838 → TD-TC-014838.step1.purchase.json, TD-TC-014838.step2.timeout-reversal.json<br>TC-014839 → TD-TC-014839.step1.purchase.json, TD-TC-014839.step2.timeout-reversal.json<br>TC-014840 → TD-TC-014840.step1.purchase.json, TD-TC-014840.step2.timeout-reversal.json<br>TC-014844 → TD-TC-014844.step1.purchase.json, TD-TC-014844.step2.timeout-reversal.json, TD-TC-014844.step3.timeout-reversal.json<br>TC-014845 → TD-TC-014845.step1.purchase.json, TD-TC-014845.step2.timeout-reversal.json<br>TC-014853 → TD-TC-014853.step1.purchase.json, TD-TC-014853.step2.reversal.json<br>TC-014854 → TD-TC-014854.step1.purchase.json, TD-TC-014854.step2.reversal.json<br>TC-014855 → TD-TC-014855.step1.purchase.json, TD-TC-014855.step2.timeout-reversal.json<br>TC-014856 → TD-TC-014856.step1.purchase.json, TD-TC-014856.step2.timeout-reversal.json<br>TC-014857 → TD-TC-014857.step1.purchase.json, TD-TC-014857.step2.timeout-reversal.json<br>TC-014861 → TD-TC-014861.step1.purchase.json, TD-TC-014861.step2.timeout-reversal.json, TD-TC-014861.step3.timeout-reversal.json<br>TC-014862 → TD-TC-014862.step1.purchase.json, TD-TC-014862.step2.timeout-reversal.json<br>TC-014870 → TD-TC-014870.step1.purchase.json, TD-TC-014870.step2.reversal.json<br>TC-014871 → TD-TC-014871.step1.purchase.json, TD-TC-014871.step2.reversal.json<br>TC-014872 → TD-TC-014872.step1.purchase.json, TD-TC-014872.step2.timeout-reversal.json<br>TC-014873 → TD-TC-014873.step1.purchase.json, TD-TC-014873.step2.timeout-reversal.json<br>TC-014874 → TD-TC-014874.step1.purchase.json, TD-TC-014874.step2.timeout-reversal.json<br>TC-014878 → TD-TC-014878.step1.purchase.json, TD-TC-014878.step2.timeout-reversal.json, TD-TC-014878.step3.timeout-reversal.json<br>TC-014879 → TD-TC-014879.step1.purchase.json, TD-TC-014879.step2.timeout-reversal.json<br>TC-014887 → TD-TC-014887.step1.purchase.json, TD-TC-014887.step2.reversal.json<br>TC-014888 → TD-TC-014888.step1.purchase.json, TD-TC-014888.step2.reversal.json<br>TC-014889 → TD-TC-014889.step1.purchase.json, TD-TC-014889.step2.timeout-reversal.json<br>TC-014890 → TD-TC-014890.step1.purchase.json, TD-TC-014890.step2.timeout-reversal.json<br>TC-014891 → TD-TC-014891.step1.purchase.json, TD-TC-014891.step2.timeout-reversal.json<br>TC-014895 → TD-TC-014895.step1.purchase.json, TD-TC-014895.step2.timeout-reversal.json, TD-TC-014895.step3.timeout-reversal.json<br>TC-014896 → TD-TC-014896.step1.purchase.json, TD-TC-014896.step2.timeout-reversal.json<br>TC-014920 → TD-TC-014920.step1.auth-only.json, TD-TC-014920.step2.cancellation.json<br>TC-014921 → TD-TC-014921.step1.auth-only.json, TD-TC-014921.step2.cancellation.json<br>TC-014922 → TD-TC-014922.step1.auth-only.json, TD-TC-014922.step2.completion.json<br>TC-014923 → TD-TC-014923.step1.auth-only.json, TD-TC-014923.step2.completion.json<br>TC-014933 → TD-TC-014933.step1.auth-only.json, TD-TC-014933.step2.cancellation.json, TD-TC-014933.step3.cancellation.json<br>TC-014941 → TD-TC-014941.step1.auth-only.json, TD-TC-014941.step2.completion.json<br>TC-014948 → TD-TC-014948.json<br>TC-014965 → TD-TC-014965.step1.auth-only.json, TD-TC-014965.step2.cancellation.json<br>TC-014966 → TD-TC-014966.step1.auth-only.json, TD-TC-014966.step2.cancellation.json<br>TC-014967 → TD-TC-014967.step1.auth-only.json, TD-TC-014967.step2.completion.json<br>TC-014968 → TD-TC-014968.step1.auth-only.json, TD-TC-014968.step2.completion.json<br>TC-014979 → TD-TC-014979.step1.auth-only.json, TD-TC-014979.step2.cancellation.json, TD-TC-014979.step3.cancellation.json<br>TC-014985 → TD-TC-014985.step1.auth-only.json, TD-TC-014985.step2.completion.json<br>TC-015004 → TD-TC-015004.step1.auth-only.json, TD-TC-015004.step2.cancellation.json<br>TC-015005 → TD-TC-015005.step1.auth-only.json, TD-TC-015005.step2.cancellation.json<br>TC-015006 → TD-TC-015006.step1.auth-only.json, TD-TC-015006.step2.completion.json<br>TC-015007 → TD-TC-015007.step1.auth-only.json, TD-TC-015007.step2.completion.json<br>TC-015015 → TD-TC-015015.step1.auth-only.json, TD-TC-015015.step2.cancellation.json, TD-TC-015015.step3.cancellation.json<br>TC-015020 → TD-TC-015020.step1.auth-only.json, TD-TC-015020.step2.completion.json<br>TC-015039 → TD-TC-015039.step1.auth-only.json, TD-TC-015039.step2.cancellation.json<br>TC-015040 → TD-TC-015040.step1.auth-only.json, TD-TC-015040.step2.cancellation.json<br>TC-015041 → TD-TC-015041.step1.auth-only.json, TD-TC-015041.step2.completion.json<br>TC-015042 → TD-TC-015042.step1.auth-only.json, TD-TC-015042.step2.completion.json<br>TC-015050 → TD-TC-015050.step1.auth-only.json, TD-TC-015050.step2.cancellation.json, TD-TC-015050.step3.cancellation.json<br>TC-015055 → TD-TC-015055.step1.auth-only.json, TD-TC-015055.step2.completion.json<br>TC-015074 → TD-TC-015074.step1.auth-only.json, TD-TC-015074.step2.cancellation.json<br>TC-015075 → TD-TC-015075.step1.auth-only.json, TD-TC-015075.step2.cancellation.json<br>TC-015076 → TD-TC-015076.step1.auth-only.json, TD-TC-015076.step2.completion.json<br>TC-015077 → TD-TC-015077.step1.auth-only.json, TD-TC-015077.step2.completion.json<br>TC-015085 → TD-TC-015085.step1.auth-only.json, TD-TC-015085.step2.cancellation.json, TD-TC-015085.step3.cancellation.json<br>TC-015090 → TD-TC-015090.step1.auth-only.json, TD-TC-015090.step2.completion.json<br>TC-015109 → TD-TC-015109.step1.auth-only.json, TD-TC-015109.step2.cancellation.json<br>TC-015110 → TD-TC-015110.step1.auth-only.json, TD-TC-015110.step2.cancellation.json<br>TC-015111 → TD-TC-015111.step1.auth-only.json, TD-TC-015111.step2.completion.json<br>TC-015112 → TD-TC-015112.step1.auth-only.json, TD-TC-015112.step2.completion.json<br>TC-015120 → TD-TC-015120.step1.auth-only.json, TD-TC-015120.step2.cancellation.json, TD-TC-015120.step3.cancellation.json<br>TC-015125 → TD-TC-015125.step1.auth-only.json, TD-TC-015125.step2.completion.json<br>TC-015132 → TD-TC-015132.step1.return.json, TD-TC-015132.step2.void-return.json<br>TC-015133 → TD-TC-015133.step1.return.json, TD-TC-015133.step2.void-return.json<br>TC-015135 → TD-TC-015135.step1.return.json, TD-TC-015135.step2.void-return.json, TD-TC-015135.step3.void-return.json<br>TC-015141 → TD-TC-015141.step1.return.json, TD-TC-015141.step2.void-return.json<br>TC-015142 → TD-TC-015142.step1.return.json, TD-TC-015142.step2.void-return.json<br>TC-015144 → TD-TC-015144.step1.return.json, TD-TC-015144.step2.void-return.json, TD-TC-015144.step3.void-return.json<br>TC-015150 → TD-TC-015150.step1.return.json, TD-TC-015150.step2.void-return.json<br>TC-015151 → TD-TC-015151.step1.return.json, TD-TC-015151.step2.void-return.json<br>TC-015153 → TD-TC-015153.step1.return.json, TD-TC-015153.step2.void-return.json, TD-TC-015153.step3.void-return.json<br>TC-015158 → TD-TC-015158.step1.return.json, TD-TC-015158.step2.void-return.json<br>TC-015159 → TD-TC-015159.step1.return.json, TD-TC-015159.step2.void-return.json<br>TC-015161 → TD-TC-015161.step1.return.json, TD-TC-015161.step2.void-return.json, TD-TC-015161.step3.void-return.json<br>TC-015166 → TD-TC-015166.step1.return.json, TD-TC-015166.step2.void-return.json<br>TC-015167 → TD-TC-015167.step1.return.json, TD-TC-015167.step2.void-return.json<br>TC-015169 → TD-TC-015169.step1.return.json, TD-TC-015169.step2.void-return.json, TD-TC-015169.step3.void-return.json<br>TC-015174 → TD-TC-015174.step1.return.json, TD-TC-015174.step2.void-return.json<br>TC-015175 → TD-TC-015175.step1.return.json, TD-TC-015175.step2.void-return.json<br>TC-015177 → TD-TC-015177.step1.return.json, TD-TC-015177.step2.void-return.json, TD-TC-015177.step3.void-return.json<br>TC-015214 → TD-TC-015214.step1.purchase.json, TD-TC-015214.step2.reversal.json, TD-TC-015214.step3.reversal.json<br>TC-015216 → TD-TC-015216.step1.purchase.json, TD-TC-015216.step2.reversal.json, TD-TC-015216.step3.reversal.json<br>TC-015218 → TD-TC-015218.step1.purchase.json, TD-TC-015218.step2.reversal.json, TD-TC-015218.step3.reversal.json<br>TC-015220 → TD-TC-015220.step1.purchase.json, TD-TC-015220.step2.reversal.json, TD-TC-015220.step3.reversal.json<br>TC-015222 → TD-TC-015222.step1.purchase.json, TD-TC-015222.step2.reversal.json, TD-TC-015222.step3.reversal.json<br>TC-015224 → TD-TC-015224.step1.purchase.json, TD-TC-015224.step2.reversal.json, TD-TC-015224.step3.reversal.json<br>TC-015251 → TD-TC-015251.json<br>TC-015253 → TD-TC-015253.json<br>TC-015254 → TD-TC-015254.json<br>TC-015255 → TD-TC-015255.json<br>TC-015256 → TD-TC-015256.json<br>TC-015258 → TD-TC-015258.json<br>TC-015259 → TD-TC-015259.json<br>TC-015260 → TD-TC-015260.json<br>TC-015261 → TD-TC-015261.json<br>TC-015264 → TD-TC-015264.json<br>TC-015265 → TD-TC-015265.json<br>TC-015266 → TD-TC-015266.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-014800.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014801** (BR8_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-014801.step1.purchase.json`, `TD-TC-014801.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-014801.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5561079448899561`**<br>• **Card Discretionary Block Data** = **`30082013326452764210`**<br>• **Encrypted PIN Block Data** = **`8C3582858F36BF0AA07B2F82681CC0EB348D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`148011`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-014801.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561079448899561`**<br>• **Card Discretionary Block Data** = **`3008`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`148011`**<br>• **Approval Number** = **`A5JD3R`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-014801.step1.purchase.json line 10](<../../../../30_11_11_full_run/pulse_debit/test_data/TD-TC-014801.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-015253 → TD-TC-015253.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015253** (BR8_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-015253.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Encrypted PIN Block Data** = **`E3802BAD953A7676B0B3F11B3A2BAD30E4C2`**<br>• **Sequence Number** = **`152531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-015253.json line 15](<../../../../30_11_11_full_run/pulse_debit/test_data/TD-TC-015253.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**295 TCs** (Main)<br>TC-014799 → TD-TC-014799.json<br>TC-014805 → TD-TC-014805.json<br>TC-014806 → TD-TC-014806.step1.purchase.json, TD-TC-014806.step2.reversal.json<br>TC-014807 → TD-TC-014807.step1.purchase.json, TD-TC-014807.step2.timeout-reversal.json<br>TC-014810 → TD-TC-014810.step1.purchase.json, TD-TC-014810.step2.timeout-reversal.json<br>TC-014811 → TD-TC-014811.step1.purchase.json, TD-TC-014811.step2.timeout-reversal.json<br>TC-014812 → TD-TC-014812.step1.purchase.json, TD-TC-014812.step2.timeout-reversal.json, TD-TC-014812.step3.timeout-reversal.json, TD-TC-014812.step4.timeout-reversal.json<br>TC-014813 → TD-TC-014813.step1.purchase.json, TD-TC-014813.step2.reversal.json, TD-TC-014813.step3.totals.json<br>TC-014814 → TD-TC-014814.step1.purchase.json, TD-TC-014814.step2.totals.json<br>TC-014815 → TD-TC-014815.json<br>TC-014817 → TD-TC-014817.json<br>TC-014823 → TD-TC-014823.json<br>TC-014824 → TD-TC-014824.step1.purchase.json, TD-TC-014824.step2.reversal.json<br>TC-014825 → TD-TC-014825.step1.purchase.json, TD-TC-014825.step2.timeout-reversal.json<br>TC-014828 → TD-TC-014828.step1.purchase.json, TD-TC-014828.step2.timeout-reversal.json<br>TC-014829 → TD-TC-014829.step1.purchase.json, TD-TC-014829.step2.timeout-reversal.json<br>TC-014830 → TD-TC-014830.step1.purchase.json, TD-TC-014830.step2.timeout-reversal.json, TD-TC-014830.step3.timeout-reversal.json, TD-TC-014830.step4.timeout-reversal.json<br>TC-014831 → TD-TC-014831.step1.purchase.json, TD-TC-014831.step2.reversal.json, TD-TC-014831.step3.totals.json<br>TC-014832 → TD-TC-014832.step1.purchase.json, TD-TC-014832.step2.totals.json<br>TC-014833 → TD-TC-014833.json<br>TC-014835 → TD-TC-014835.json<br>TC-014841 → TD-TC-014841.json<br>TC-014842 → TD-TC-014842.step1.purchase.json, TD-TC-014842.step2.reversal.json<br>TC-014843 → TD-TC-014843.step1.purchase.json, TD-TC-014843.step2.timeout-reversal.json<br>TC-014846 → TD-TC-014846.step1.purchase.json, TD-TC-014846.step2.timeout-reversal.json<br>TC-014847 → TD-TC-014847.step1.purchase.json, TD-TC-014847.step2.timeout-reversal.json<br>TC-014848 → TD-TC-014848.step1.purchase.json, TD-TC-014848.step2.timeout-reversal.json, TD-TC-014848.step3.timeout-reversal.json, TD-TC-014848.step4.timeout-reversal.json<br>TC-014849 → TD-TC-014849.step1.purchase.json, TD-TC-014849.step2.reversal.json, TD-TC-014849.step3.totals.json<br>TC-014850 → TD-TC-014850.step1.purchase.json, TD-TC-014850.step2.totals.json<br>TC-014852 → TD-TC-014852.json<br>TC-014858 → TD-TC-014858.json<br>TC-014859 → TD-TC-014859.step1.purchase.json, TD-TC-014859.step2.reversal.json<br>TC-014860 → TD-TC-014860.step1.purchase.json, TD-TC-014860.step2.timeout-reversal.json<br>TC-014863 → TD-TC-014863.step1.purchase.json, TD-TC-014863.step2.timeout-reversal.json<br>TC-014864 → TD-TC-014864.step1.purchase.json, TD-TC-014864.step2.timeout-reversal.json<br>TC-014865 → TD-TC-014865.step1.purchase.json, TD-TC-014865.step2.timeout-reversal.json, TD-TC-014865.step3.timeout-reversal.json, TD-TC-014865.step4.timeout-reversal.json<br>TC-014866 → TD-TC-014866.step1.purchase.json, TD-TC-014866.step2.reversal.json, TD-TC-014866.step3.totals.json<br>TC-014867 → TD-TC-014867.step1.purchase.json, TD-TC-014867.step2.totals.json<br>TC-014869 → TD-TC-014869.json<br>TC-014875 → TD-TC-014875.json<br>TC-014876 → TD-TC-014876.step1.purchase.json, TD-TC-014876.step2.reversal.json<br>TC-014877 → TD-TC-014877.step1.purchase.json, TD-TC-014877.step2.timeout-reversal.json<br>TC-014880 → TD-TC-014880.step1.purchase.json, TD-TC-014880.step2.timeout-reversal.json<br>TC-014881 → TD-TC-014881.step1.purchase.json, TD-TC-014881.step2.timeout-reversal.json<br>TC-014882 → TD-TC-014882.step1.purchase.json, TD-TC-014882.step2.timeout-reversal.json, TD-TC-014882.step3.timeout-reversal.json, TD-TC-014882.step4.timeout-reversal.json<br>TC-014883 → TD-TC-014883.step1.purchase.json, TD-TC-014883.step2.reversal.json, TD-TC-014883.step3.totals.json<br>TC-014884 → TD-TC-014884.step1.purchase.json, TD-TC-014884.step2.totals.json<br>TC-014886 → TD-TC-014886.json<br>TC-014892 → TD-TC-014892.json<br>TC-014893 → TD-TC-014893.step1.purchase.json, TD-TC-014893.step2.reversal.json<br>TC-014894 → TD-TC-014894.step1.purchase.json, TD-TC-014894.step2.timeout-reversal.json<br>TC-014897 → TD-TC-014897.step1.purchase.json, TD-TC-014897.step2.timeout-reversal.json<br>TC-014898 → TD-TC-014898.step1.purchase.json, TD-TC-014898.step2.timeout-reversal.json<br>TC-014899 → TD-TC-014899.step1.purchase.json, TD-TC-014899.step2.timeout-reversal.json, TD-TC-014899.step3.timeout-reversal.json, TD-TC-014899.step4.timeout-reversal.json<br>TC-014900 → TD-TC-014900.step1.purchase.json, TD-TC-014900.step2.reversal.json, TD-TC-014900.step3.totals.json<br>TC-014901 → TD-TC-014901.step1.purchase.json, TD-TC-014901.step2.totals.json<br>TC-014903 → TD-TC-014903.step1.auth-only.json, TD-TC-014903.step2.cancellation.json<br>TC-014904 → TD-TC-014904.step1.auth-only.json, TD-TC-014904.step2.completion.json<br>TC-014905 → TD-TC-014905.json<br>TC-014906 → TD-TC-014906.json<br>TC-014907 → TD-TC-014907.json<br>TC-014908 → TD-TC-014908.json<br>TC-014909 → TD-TC-014909.json<br>TC-014910 → TD-TC-014910.json<br>TC-014911 → TD-TC-014911.json<br>TC-014912 → TD-TC-014912.json<br>TC-014913 → TD-TC-014913.json<br>TC-014914 → TD-TC-014914.json<br>TC-014915 → TD-TC-014915.json<br>TC-014916 → TD-TC-014916.json<br>TC-014917 → TD-TC-014917.json<br>TC-014918 → TD-TC-014918.json<br>TC-014919 → TD-TC-014919.json<br>TC-014924 → TD-TC-014924.json<br>TC-014925 → TD-TC-014925.step1.auth-only.json, TD-TC-014925.step2.cancellation.json<br>TC-014926 → TD-TC-014926.step1.auth-only.json, TD-TC-014926.step2.completion.json<br>TC-014927 → TD-TC-014927.step1.auth-only.json, TD-TC-014927.step2.completion.json, TD-TC-014927.step3.reversal.json<br>TC-014928 → TD-TC-014928.step1.auth-only.json, TD-TC-014928.step2.completion.json, TD-TC-014928.step3.timeout-reversal.json<br>TC-014929 → TD-TC-014929.step1.auth-only.json, TD-TC-014929.step2.completion.json<br>TC-014930 → TD-TC-014930.step1.auth-only.json, TD-TC-014930.step2.completion.json<br>TC-014931 → TD-TC-014931.step1.auth-only.json, TD-TC-014931.step2.completion.json<br>TC-014932 → TD-TC-014932.step1.auth-only.json, TD-TC-014932.step2.completion.json<br>TC-014934 → TD-TC-014934.step1.auth-only.json, TD-TC-014934.step2.cancellation.json, TD-TC-014934.step3.totals.json<br>TC-014935 → TD-TC-014935.step1.auth-only.json, TD-TC-014935.step2.completion.json, TD-TC-014935.step3.totals.json<br>TC-014936 → TD-TC-014936.step1.auth-only.json, TD-TC-014936.step2.totals.json<br>TC-014937 → TD-TC-014937.json<br>TC-014938 → TD-TC-014938.json<br>TC-014939 → TD-TC-014939.json<br>TC-014940 → TD-TC-014940.json<br>TC-014942 → TD-TC-014942.json<br>TC-014943 → TD-TC-014943.json<br>TC-014945 → TD-TC-014945.json<br>TC-014946 → TD-TC-014946.json<br>TC-014947 → TD-TC-014947.json<br>TC-014949 → TD-TC-014949.json<br>TC-014950 → TD-TC-014950.json<br>TC-014951 → TD-TC-014951.json<br>TC-014952 → TD-TC-014952.json<br>TC-014953 → TD-TC-014953.json<br>TC-014954 → TD-TC-014954.json<br>TC-014955 → TD-TC-014955.json<br>TC-014956 → TD-TC-014956.json<br>TC-014957 → TD-TC-014957.json<br>TC-014958 → TD-TC-014958.json<br>TC-014959 → TD-TC-014959.json<br>TC-014960 → TD-TC-014960.json<br>TC-014961 → TD-TC-014961.json<br>TC-014962 → TD-TC-014962.json<br>TC-014963 → TD-TC-014963.json<br>TC-014964 → TD-TC-014964.json<br>TC-014969 → TD-TC-014969.json<br>TC-014970 → TD-TC-014970.json<br>TC-014971 → TD-TC-014971.step1.auth-only.json, TD-TC-014971.step2.cancellation.json<br>TC-014972 → TD-TC-014972.step1.auth-only.json, TD-TC-014972.step2.completion.json<br>TC-014973 → TD-TC-014973.step1.auth-only.json, TD-TC-014973.step2.completion.json, TD-TC-014973.step3.reversal.json<br>TC-014974 → TD-TC-014974.step1.auth-only.json, TD-TC-014974.step2.completion.json, TD-TC-014974.step3.timeout-reversal.json<br>TC-014975 → TD-TC-014975.step1.auth-only.json, TD-TC-014975.step2.completion.json<br>TC-014976 → TD-TC-014976.step1.auth-only.json, TD-TC-014976.step2.completion.json<br>TC-014977 → TD-TC-014977.step1.auth-only.json, TD-TC-014977.step2.completion.json<br>TC-014978 → TD-TC-014978.step1.auth-only.json, TD-TC-014978.step2.completion.json<br>TC-014980 → TD-TC-014980.step1.auth-only.json, TD-TC-014980.step2.cancellation.json, TD-TC-014980.step3.totals.json<br>TC-014981 → TD-TC-014981.step1.auth-only.json, TD-TC-014981.step2.completion.json, TD-TC-014981.step3.totals.json<br>TC-014982 → TD-TC-014982.step1.auth-only.json, TD-TC-014982.step2.totals.json<br>TC-014983 → TD-TC-014983.json<br>TC-014984 → TD-TC-014984.json<br>TC-014986 → TD-TC-014986.json<br>TC-014987 → TD-TC-014987.json<br>TC-014989 → TD-TC-014989.json<br>TC-014990 → TD-TC-014990.json<br>TC-014992 → TD-TC-014992.json<br>TC-014993 → TD-TC-014993.json<br>TC-014994 → TD-TC-014994.json<br>TC-014995 → TD-TC-014995.json<br>TC-014996 → TD-TC-014996.json<br>TC-014998 → TD-TC-014998.json<br>TC-014999 → TD-TC-014999.json<br>TC-015000 → TD-TC-015000.json<br>TC-015001 → TD-TC-015001.json<br>TC-015008 → TD-TC-015008.json<br>TC-015009 → TD-TC-015009.step1.auth-only.json, TD-TC-015009.step2.cancellation.json<br>TC-015010 → TD-TC-015010.step1.auth-only.json, TD-TC-015010.step2.completion.json<br>TC-015011 → TD-TC-015011.step1.auth-only.json, TD-TC-015011.step2.completion.json, TD-TC-015011.step3.reversal.json<br>TC-015012 → TD-TC-015012.step1.auth-only.json, TD-TC-015012.step2.completion.json, TD-TC-015012.step3.timeout-reversal.json<br>TC-015013 → TD-TC-015013.step1.auth-only.json, TD-TC-015013.step2.completion.json<br>TC-015014 → TD-TC-015014.step1.auth-only.json, TD-TC-015014.step2.completion.json<br>TC-015016 → TD-TC-015016.step1.auth-only.json, TD-TC-015016.step2.cancellation.json, TD-TC-015016.step3.totals.json<br>TC-015017 → TD-TC-015017.step1.auth-only.json, TD-TC-015017.step2.completion.json, TD-TC-015017.step3.totals.json<br>TC-015018 → TD-TC-015018.step1.auth-only.json, TD-TC-015018.step2.totals.json<br>TC-015021 → TD-TC-015021.json<br>TC-015022 → TD-TC-015022.json<br>TC-015025 → TD-TC-015025.json<br>TC-015027 → TD-TC-015027.json<br>TC-015028 → TD-TC-015028.json<br>TC-015029 → TD-TC-015029.json<br>TC-015030 → TD-TC-015030.json<br>TC-015031 → TD-TC-015031.json<br>TC-015033 → TD-TC-015033.json<br>TC-015034 → TD-TC-015034.json<br>TC-015035 → TD-TC-015035.json<br>TC-015036 → TD-TC-015036.json<br>TC-015043 → TD-TC-015043.json<br>TC-015044 → TD-TC-015044.step1.auth-only.json, TD-TC-015044.step2.cancellation.json<br>TC-015045 → TD-TC-015045.step1.auth-only.json, TD-TC-015045.step2.completion.json<br>TC-015046 → TD-TC-015046.step1.auth-only.json, TD-TC-015046.step2.completion.json, TD-TC-015046.step3.reversal.json<br>TC-015047 → TD-TC-015047.step1.auth-only.json, TD-TC-015047.step2.completion.json, TD-TC-015047.step3.timeout-reversal.json<br>TC-015048 → TD-TC-015048.step1.auth-only.json, TD-TC-015048.step2.completion.json<br>TC-015049 → TD-TC-015049.step1.auth-only.json, TD-TC-015049.step2.completion.json<br>TC-015051 → TD-TC-015051.step1.auth-only.json, TD-TC-015051.step2.cancellation.json, TD-TC-015051.step3.totals.json<br>TC-015052 → TD-TC-015052.step1.auth-only.json, TD-TC-015052.step2.completion.json, TD-TC-015052.step3.totals.json<br>TC-015053 → TD-TC-015053.step1.auth-only.json, TD-TC-015053.step2.totals.json<br>TC-015056 → TD-TC-015056.json<br>TC-015057 → TD-TC-015057.json<br>TC-015060 → TD-TC-015060.json<br>TC-015062 → TD-TC-015062.json<br>TC-015063 → TD-TC-015063.json<br>TC-015064 → TD-TC-015064.json<br>TC-015065 → TD-TC-015065.json<br>TC-015066 → TD-TC-015066.json<br>TC-015068 → TD-TC-015068.json<br>TC-015069 → TD-TC-015069.json<br>TC-015070 → TD-TC-015070.json<br>TC-015071 → TD-TC-015071.json<br>TC-015078 → TD-TC-015078.json<br>TC-015079 → TD-TC-015079.step1.auth-only.json, TD-TC-015079.step2.cancellation.json<br>TC-015080 → TD-TC-015080.step1.auth-only.json, TD-TC-015080.step2.completion.json<br>TC-015081 → TD-TC-015081.step1.auth-only.json, TD-TC-015081.step2.completion.json, TD-TC-015081.step3.reversal.json<br>TC-015082 → TD-TC-015082.step1.auth-only.json, TD-TC-015082.step2.completion.json, TD-TC-015082.step3.timeout-reversal.json<br>TC-015083 → TD-TC-015083.step1.auth-only.json, TD-TC-015083.step2.completion.json<br>TC-015084 → TD-TC-015084.step1.auth-only.json, TD-TC-015084.step2.completion.json<br>TC-015086 → TD-TC-015086.step1.auth-only.json, TD-TC-015086.step2.cancellation.json, TD-TC-015086.step3.totals.json<br>TC-015087 → TD-TC-015087.step1.auth-only.json, TD-TC-015087.step2.completion.json, TD-TC-015087.step3.totals.json<br>TC-015088 → TD-TC-015088.step1.auth-only.json, TD-TC-015088.step2.totals.json<br>TC-015091 → TD-TC-015091.json<br>TC-015092 → TD-TC-015092.json<br>TC-015095 → TD-TC-015095.json<br>TC-015097 → TD-TC-015097.json<br>TC-015098 → TD-TC-015098.json<br>TC-015099 → TD-TC-015099.json<br>TC-015100 → TD-TC-015100.json<br>TC-015101 → TD-TC-015101.json<br>TC-015103 → TD-TC-015103.json<br>TC-015104 → TD-TC-015104.json<br>TC-015105 → TD-TC-015105.json<br>TC-015106 → TD-TC-015106.json<br>TC-015113 → TD-TC-015113.json<br>TC-015114 → TD-TC-015114.step1.auth-only.json, TD-TC-015114.step2.cancellation.json<br>TC-015115 → TD-TC-015115.step1.auth-only.json, TD-TC-015115.step2.completion.json<br>TC-015116 → TD-TC-015116.step1.auth-only.json, TD-TC-015116.step2.completion.json, TD-TC-015116.step3.reversal.json<br>TC-015117 → TD-TC-015117.step1.auth-only.json, TD-TC-015117.step2.completion.json, TD-TC-015117.step3.timeout-reversal.json<br>TC-015118 → TD-TC-015118.step1.auth-only.json, TD-TC-015118.step2.completion.json<br>TC-015119 → TD-TC-015119.step1.auth-only.json, TD-TC-015119.step2.completion.json<br>TC-015121 → TD-TC-015121.step1.auth-only.json, TD-TC-015121.step2.cancellation.json, TD-TC-015121.step3.totals.json<br>TC-015122 → TD-TC-015122.step1.auth-only.json, TD-TC-015122.step2.completion.json, TD-TC-015122.step3.totals.json<br>TC-015123 → TD-TC-015123.step1.auth-only.json, TD-TC-015123.step2.totals.json<br>TC-015126 → TD-TC-015126.json<br>TC-015127 → TD-TC-015127.json<br>TC-015130 → TD-TC-015130.step1.return.json, TD-TC-015130.step2.void-return.json<br>TC-015131 → TD-TC-015131.json<br>TC-015134 → TD-TC-015134.step1.return.json, TD-TC-015134.step2.void-return.json<br>TC-015136 → TD-TC-015136.step1.return.json, TD-TC-015136.step2.void-return.json, TD-TC-015136.step3.totals.json<br>TC-015137 → TD-TC-015137.step1.return.json, TD-TC-015137.step2.totals.json<br>TC-015138 → TD-TC-015138.json<br>TC-015140 → TD-TC-015140.json<br>TC-015143 → TD-TC-015143.step1.return.json, TD-TC-015143.step2.void-return.json<br>TC-015145 → TD-TC-015145.step1.return.json, TD-TC-015145.step2.void-return.json, TD-TC-015145.step3.totals.json<br>TC-015146 → TD-TC-015146.step1.return.json, TD-TC-015146.step2.totals.json<br>TC-015147 → TD-TC-015147.json<br>TC-015149 → TD-TC-015149.json<br>TC-015152 → TD-TC-015152.step1.return.json, TD-TC-015152.step2.void-return.json<br>TC-015154 → TD-TC-015154.step1.return.json, TD-TC-015154.step2.void-return.json, TD-TC-015154.step3.totals.json<br>TC-015155 → TD-TC-015155.step1.return.json, TD-TC-015155.step2.totals.json<br>TC-015157 → TD-TC-015157.json<br>TC-015160 → TD-TC-015160.step1.return.json, TD-TC-015160.step2.void-return.json<br>TC-015162 → TD-TC-015162.step1.return.json, TD-TC-015162.step2.void-return.json, TD-TC-015162.step3.totals.json<br>TC-015163 → TD-TC-015163.step1.return.json, TD-TC-015163.step2.totals.json<br>TC-015165 → TD-TC-015165.json<br>TC-015168 → TD-TC-015168.step1.return.json, TD-TC-015168.step2.void-return.json<br>TC-015170 → TD-TC-015170.step1.return.json, TD-TC-015170.step2.void-return.json, TD-TC-015170.step3.totals.json<br>TC-015171 → TD-TC-015171.step1.return.json, TD-TC-015171.step2.totals.json<br>TC-015173 → TD-TC-015173.json<br>TC-015176 → TD-TC-015176.step1.return.json, TD-TC-015176.step2.void-return.json<br>TC-015178 → TD-TC-015178.step1.return.json, TD-TC-015178.step2.void-return.json, TD-TC-015178.step3.totals.json<br>TC-015179 → TD-TC-015179.step1.return.json, TD-TC-015179.step2.totals.json<br>TC-015181 → TD-TC-015181.json<br>TC-015182 → TD-TC-015182.step1.balance-inquiry.json, TD-TC-015182.step2.totals.json<br>TC-015183 → TD-TC-015183.json<br>TC-015185 → TD-TC-015185.json<br>TC-015186 → TD-TC-015186.step1.balance-inquiry.json, TD-TC-015186.step2.totals.json<br>TC-015187 → TD-TC-015187.json<br>TC-015189 → TD-TC-015189.json<br>TC-015190 → TD-TC-015190.step1.balance-inquiry.json, TD-TC-015190.step2.totals.json<br>TC-015192 → TD-TC-015192.json<br>TC-015193 → TD-TC-015193.step1.balance-inquiry.json, TD-TC-015193.step2.totals.json<br>TC-015195 → TD-TC-015195.json<br>TC-015196 → TD-TC-015196.step1.balance-inquiry.json, TD-TC-015196.step2.totals.json<br>TC-015198 → TD-TC-015198.json<br>TC-015199 → TD-TC-015199.step1.balance-inquiry.json, TD-TC-015199.step2.totals.json<br>TC-015201 → TD-TC-015201.json<br>TC-015202 → TD-TC-015202.json<br>TC-015203 → TD-TC-015203.json<br>TC-015204 → TD-TC-015204.json<br>TC-015205 → TD-TC-015205.json<br>TC-015206 → TD-TC-015206.json<br>TC-015207 → TD-TC-015207.json<br>TC-015208 → TD-TC-015208.json<br>TC-015209 → TD-TC-015209.json<br>TC-015210 → TD-TC-015210.json<br>TC-015211 → TD-TC-015211.json<br>TC-015212 → TD-TC-015212.json<br>TC-015213 → TD-TC-015213.json<br>TC-015215 → TD-TC-015215.json<br>TC-015217 → TD-TC-015217.json<br>TC-015219 → TD-TC-015219.json<br>TC-015221 → TD-TC-015221.json<br>TC-015223 → TD-TC-015223.json<br>TC-015225 → TD-TC-015225.json<br>TC-015226 → TD-TC-015226.json<br>TC-015228 → TD-TC-015228.json<br>TC-015229 → TD-TC-015229.json<br>TC-015231 → TD-TC-015231.json<br>TC-015233 → TD-TC-015233.json<br>TC-015235 → TD-TC-015235.json<br>TC-015237 → TD-TC-015237.json<br>TC-015239 → TD-TC-015239.json<br>TC-015240 → TD-TC-015240.json<br>TC-015241 → TD-TC-015241.json<br>TC-015242 → TD-TC-015242.json<br>TC-015243 → TD-TC-015243.json<br>TC-015244 → TD-TC-015244.json<br>TC-015245 → TD-TC-015245.json<br>TC-015246 → TD-TC-015246.json<br>TC-015247 → TD-TC-015247.json<br>TC-015248 → TD-TC-015248.json<br>TC-015249 → TD-TC-015249.json<br>TC-015250 → TD-TC-015250.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-014798.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014799** (BR8_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-014799.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533567582412204`**<br>• **Card Discretionary Block Data** = **`27032015167550971310`**<br>• **Encrypted PIN Block Data** = **`50EE6A4E2C76E8636E48837ADEC729253B83`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`147991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-014799.json line 10](<../../../../30_11_11_full_run/pulse_debit/test_data/TD-TC-014799.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-014814 → TD-TC-014814.step1.purchase.json, TD-TC-014814.step2.totals.json<br>TC-014832 → TD-TC-014832.step1.purchase.json, TD-TC-014832.step2.totals.json<br>TC-014850 → TD-TC-014850.step1.purchase.json, TD-TC-014850.step2.totals.json<br>TC-014867 → TD-TC-014867.step1.purchase.json, TD-TC-014867.step2.totals.json<br>TC-014884 → TD-TC-014884.step1.purchase.json, TD-TC-014884.step2.totals.json<br>TC-014901 → TD-TC-014901.step1.purchase.json, TD-TC-014901.step2.totals.json<br>TC-014935 → TD-TC-014935.step1.auth-only.json, TD-TC-014935.step2.completion.json, TD-TC-014935.step3.totals.json<br>TC-014936 → TD-TC-014936.step1.auth-only.json, TD-TC-014936.step2.totals.json<br>TC-014981 → TD-TC-014981.step1.auth-only.json, TD-TC-014981.step2.completion.json, TD-TC-014981.step3.totals.json<br>TC-014982 → TD-TC-014982.step1.auth-only.json, TD-TC-014982.step2.totals.json<br>TC-015017 → TD-TC-015017.step1.auth-only.json, TD-TC-015017.step2.completion.json, TD-TC-015017.step3.totals.json<br>TC-015018 → TD-TC-015018.step1.auth-only.json, TD-TC-015018.step2.totals.json<br>TC-015052 → TD-TC-015052.step1.auth-only.json, TD-TC-015052.step2.completion.json, TD-TC-015052.step3.totals.json<br>TC-015053 → TD-TC-015053.step1.auth-only.json, TD-TC-015053.step2.totals.json<br>TC-015087 → TD-TC-015087.step1.auth-only.json, TD-TC-015087.step2.completion.json, TD-TC-015087.step3.totals.json<br>TC-015088 → TD-TC-015088.step1.auth-only.json, TD-TC-015088.step2.totals.json<br>TC-015122 → TD-TC-015122.step1.auth-only.json, TD-TC-015122.step2.completion.json, TD-TC-015122.step3.totals.json<br>TC-015123 → TD-TC-015123.step1.auth-only.json, TD-TC-015123.step2.totals.json<br>TC-015136 → TD-TC-015136.step1.return.json, TD-TC-015136.step2.void-return.json, TD-TC-015136.step3.totals.json<br>TC-015137 → TD-TC-015137.step1.return.json, TD-TC-015137.step2.totals.json<br>TC-015145 → TD-TC-015145.step1.return.json, TD-TC-015145.step2.void-return.json, TD-TC-015145.step3.totals.json<br>TC-015146 → TD-TC-015146.step1.return.json, TD-TC-015146.step2.totals.json<br>TC-015154 → TD-TC-015154.step1.return.json, TD-TC-015154.step2.void-return.json, TD-TC-015154.step3.totals.json<br>TC-015155 → TD-TC-015155.step1.return.json, TD-TC-015155.step2.totals.json<br>TC-015162 → TD-TC-015162.step1.return.json, TD-TC-015162.step2.void-return.json, TD-TC-015162.step3.totals.json<br>TC-015163 → TD-TC-015163.step1.return.json, TD-TC-015163.step2.totals.json<br>TC-015170 → TD-TC-015170.step1.return.json, TD-TC-015170.step2.void-return.json, TD-TC-015170.step3.totals.json<br>TC-015171 → TD-TC-015171.step1.return.json, TD-TC-015171.step2.totals.json<br>TC-015178 → TD-TC-015178.step1.return.json, TD-TC-015178.step2.void-return.json, TD-TC-015178.step3.totals.json<br>TC-015179 → TD-TC-015179.step1.return.json, TD-TC-015179.step2.totals.json<br>TC-015182 → TD-TC-015182.step1.balance-inquiry.json, TD-TC-015182.step2.totals.json<br>TC-015186 → TD-TC-015186.step1.balance-inquiry.json, TD-TC-015186.step2.totals.json<br>TC-015190 → TD-TC-015190.step1.balance-inquiry.json, TD-TC-015190.step2.totals.json<br>TC-015193 → TD-TC-015193.step1.balance-inquiry.json, TD-TC-015193.step2.totals.json<br>TC-015196 → TD-TC-015196.step1.balance-inquiry.json, TD-TC-015196.step2.totals.json<br>TC-015199 → TD-TC-015199.step1.balance-inquiry.json, TD-TC-015199.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014814** (BR8_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-014814.step1.purchase.json`, `TD-TC-014814.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-014814.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567673221952961`**<br>• **Card Discretionary Block Data** = **`32022018907856817110`**<br>• **Encrypted PIN Block Data** = **`4B3AE52EC31CD12E026608A6F7FE89CF2E61`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`148141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-014814.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`URC8K2VD`**<br>• **Software Version** = **`MFB330IK`**<br>• **Firmware Version** = **`ASPJIVA0`**<br>• **Sequence Number** = **`148142`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-014814.step2.totals.json line 20](<../../../../30_11_11_full_run/pulse_debit/test_data/TD-TC-014814.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**145 TCs** (Main)<br>TC-014806 → TD-TC-014806.step1.purchase.json, TD-TC-014806.step2.reversal.json<br>TC-014807 → TD-TC-014807.step1.purchase.json, TD-TC-014807.step2.timeout-reversal.json<br>TC-014808 → TD-TC-014808.step1.purchase.json, TD-TC-014808.step2.timeout-reversal.json, TD-TC-014808.step3.timeout-reversal.json<br>TC-014810 → TD-TC-014810.step1.purchase.json, TD-TC-014810.step2.timeout-reversal.json<br>TC-014811 → TD-TC-014811.step1.purchase.json, TD-TC-014811.step2.timeout-reversal.json<br>TC-014812 → TD-TC-014812.step1.purchase.json, TD-TC-014812.step2.timeout-reversal.json, TD-TC-014812.step3.timeout-reversal.json, TD-TC-014812.step4.timeout-reversal.json<br>TC-014813 → TD-TC-014813.step1.purchase.json, TD-TC-014813.step2.reversal.json, TD-TC-014813.step3.totals.json<br>TC-014824 → TD-TC-014824.step1.purchase.json, TD-TC-014824.step2.reversal.json<br>TC-014825 → TD-TC-014825.step1.purchase.json, TD-TC-014825.step2.timeout-reversal.json<br>TC-014826 → TD-TC-014826.step1.purchase.json, TD-TC-014826.step2.timeout-reversal.json, TD-TC-014826.step3.timeout-reversal.json<br>TC-014828 → TD-TC-014828.step1.purchase.json, TD-TC-014828.step2.timeout-reversal.json<br>TC-014829 → TD-TC-014829.step1.purchase.json, TD-TC-014829.step2.timeout-reversal.json<br>TC-014830 → TD-TC-014830.step1.purchase.json, TD-TC-014830.step2.timeout-reversal.json, TD-TC-014830.step3.timeout-reversal.json, TD-TC-014830.step4.timeout-reversal.json<br>TC-014831 → TD-TC-014831.step1.purchase.json, TD-TC-014831.step2.reversal.json, TD-TC-014831.step3.totals.json<br>TC-014842 → TD-TC-014842.step1.purchase.json, TD-TC-014842.step2.reversal.json<br>TC-014843 → TD-TC-014843.step1.purchase.json, TD-TC-014843.step2.timeout-reversal.json<br>TC-014844 → TD-TC-014844.step1.purchase.json, TD-TC-014844.step2.timeout-reversal.json, TD-TC-014844.step3.timeout-reversal.json<br>TC-014846 → TD-TC-014846.step1.purchase.json, TD-TC-014846.step2.timeout-reversal.json<br>TC-014847 → TD-TC-014847.step1.purchase.json, TD-TC-014847.step2.timeout-reversal.json<br>TC-014848 → TD-TC-014848.step1.purchase.json, TD-TC-014848.step2.timeout-reversal.json, TD-TC-014848.step3.timeout-reversal.json, TD-TC-014848.step4.timeout-reversal.json<br>TC-014849 → TD-TC-014849.step1.purchase.json, TD-TC-014849.step2.reversal.json, TD-TC-014849.step3.totals.json<br>TC-014859 → TD-TC-014859.step1.purchase.json, TD-TC-014859.step2.reversal.json<br>TC-014860 → TD-TC-014860.step1.purchase.json, TD-TC-014860.step2.timeout-reversal.json<br>TC-014861 → TD-TC-014861.step1.purchase.json, TD-TC-014861.step2.timeout-reversal.json, TD-TC-014861.step3.timeout-reversal.json<br>TC-014863 → TD-TC-014863.step1.purchase.json, TD-TC-014863.step2.timeout-reversal.json<br>TC-014864 → TD-TC-014864.step1.purchase.json, TD-TC-014864.step2.timeout-reversal.json<br>TC-014865 → TD-TC-014865.step1.purchase.json, TD-TC-014865.step2.timeout-reversal.json, TD-TC-014865.step3.timeout-reversal.json, TD-TC-014865.step4.timeout-reversal.json<br>TC-014866 → TD-TC-014866.step1.purchase.json, TD-TC-014866.step2.reversal.json, TD-TC-014866.step3.totals.json<br>TC-014876 → TD-TC-014876.step1.purchase.json, TD-TC-014876.step2.reversal.json<br>TC-014877 → TD-TC-014877.step1.purchase.json, TD-TC-014877.step2.timeout-reversal.json<br>TC-014878 → TD-TC-014878.step1.purchase.json, TD-TC-014878.step2.timeout-reversal.json, TD-TC-014878.step3.timeout-reversal.json<br>TC-014880 → TD-TC-014880.step1.purchase.json, TD-TC-014880.step2.timeout-reversal.json<br>TC-014881 → TD-TC-014881.step1.purchase.json, TD-TC-014881.step2.timeout-reversal.json<br>TC-014882 → TD-TC-014882.step1.purchase.json, TD-TC-014882.step2.timeout-reversal.json, TD-TC-014882.step3.timeout-reversal.json, TD-TC-014882.step4.timeout-reversal.json<br>TC-014883 → TD-TC-014883.step1.purchase.json, TD-TC-014883.step2.reversal.json, TD-TC-014883.step3.totals.json<br>TC-014893 → TD-TC-014893.step1.purchase.json, TD-TC-014893.step2.reversal.json<br>TC-014894 → TD-TC-014894.step1.purchase.json, TD-TC-014894.step2.timeout-reversal.json<br>TC-014895 → TD-TC-014895.step1.purchase.json, TD-TC-014895.step2.timeout-reversal.json, TD-TC-014895.step3.timeout-reversal.json<br>TC-014897 → TD-TC-014897.step1.purchase.json, TD-TC-014897.step2.timeout-reversal.json<br>TC-014898 → TD-TC-014898.step1.purchase.json, TD-TC-014898.step2.timeout-reversal.json<br>TC-014899 → TD-TC-014899.step1.purchase.json, TD-TC-014899.step2.timeout-reversal.json, TD-TC-014899.step3.timeout-reversal.json, TD-TC-014899.step4.timeout-reversal.json<br>TC-014900 → TD-TC-014900.step1.purchase.json, TD-TC-014900.step2.reversal.json, TD-TC-014900.step3.totals.json<br>TC-014903 → TD-TC-014903.step1.auth-only.json, TD-TC-014903.step2.cancellation.json<br>TC-014925 → TD-TC-014925.step1.auth-only.json, TD-TC-014925.step2.cancellation.json<br>TC-014927 → TD-TC-014927.step1.auth-only.json, TD-TC-014927.step2.completion.json, TD-TC-014927.step3.reversal.json<br>TC-014928 → TD-TC-014928.step1.auth-only.json, TD-TC-014928.step2.completion.json, TD-TC-014928.step3.timeout-reversal.json<br>TC-014933 → TD-TC-014933.step1.auth-only.json, TD-TC-014933.step2.cancellation.json, TD-TC-014933.step3.cancellation.json<br>TC-014934 → TD-TC-014934.step1.auth-only.json, TD-TC-014934.step2.cancellation.json, TD-TC-014934.step3.totals.json<br>TC-014949 → TD-TC-014949.json<br>TC-014971 → TD-TC-014971.step1.auth-only.json, TD-TC-014971.step2.cancellation.json<br>TC-014973 → TD-TC-014973.step1.auth-only.json, TD-TC-014973.step2.completion.json, TD-TC-014973.step3.reversal.json<br>TC-014974 → TD-TC-014974.step1.auth-only.json, TD-TC-014974.step2.completion.json, TD-TC-014974.step3.timeout-reversal.json<br>TC-014979 → TD-TC-014979.step1.auth-only.json, TD-TC-014979.step2.cancellation.json, TD-TC-014979.step3.cancellation.json<br>TC-014980 → TD-TC-014980.step1.auth-only.json, TD-TC-014980.step2.cancellation.json, TD-TC-014980.step3.totals.json<br>TC-015009 → TD-TC-015009.step1.auth-only.json, TD-TC-015009.step2.cancellation.json<br>TC-015011 → TD-TC-015011.step1.auth-only.json, TD-TC-015011.step2.completion.json, TD-TC-015011.step3.reversal.json<br>TC-015012 → TD-TC-015012.step1.auth-only.json, TD-TC-015012.step2.completion.json, TD-TC-015012.step3.timeout-reversal.json<br>TC-015015 → TD-TC-015015.step1.auth-only.json, TD-TC-015015.step2.cancellation.json, TD-TC-015015.step3.cancellation.json<br>TC-015016 → TD-TC-015016.step1.auth-only.json, TD-TC-015016.step2.cancellation.json, TD-TC-015016.step3.totals.json<br>TC-015044 → TD-TC-015044.step1.auth-only.json, TD-TC-015044.step2.cancellation.json<br>TC-015046 → TD-TC-015046.step1.auth-only.json, TD-TC-015046.step2.completion.json, TD-TC-015046.step3.reversal.json<br>TC-015047 → TD-TC-015047.step1.auth-only.json, TD-TC-015047.step2.completion.json, TD-TC-015047.step3.timeout-reversal.json<br>TC-015050 → TD-TC-015050.step1.auth-only.json, TD-TC-015050.step2.cancellation.json, TD-TC-015050.step3.cancellation.json<br>TC-015051 → TD-TC-015051.step1.auth-only.json, TD-TC-015051.step2.cancellation.json, TD-TC-015051.step3.totals.json<br>TC-015079 → TD-TC-015079.step1.auth-only.json, TD-TC-015079.step2.cancellation.json<br>TC-015081 → TD-TC-015081.step1.auth-only.json, TD-TC-015081.step2.completion.json, TD-TC-015081.step3.reversal.json<br>TC-015082 → TD-TC-015082.step1.auth-only.json, TD-TC-015082.step2.completion.json, TD-TC-015082.step3.timeout-reversal.json<br>TC-015085 → TD-TC-015085.step1.auth-only.json, TD-TC-015085.step2.cancellation.json, TD-TC-015085.step3.cancellation.json<br>TC-015086 → TD-TC-015086.step1.auth-only.json, TD-TC-015086.step2.cancellation.json, TD-TC-015086.step3.totals.json<br>TC-015114 → TD-TC-015114.step1.auth-only.json, TD-TC-015114.step2.cancellation.json<br>TC-015116 → TD-TC-015116.step1.auth-only.json, TD-TC-015116.step2.completion.json, TD-TC-015116.step3.reversal.json<br>TC-015117 → TD-TC-015117.step1.auth-only.json, TD-TC-015117.step2.completion.json, TD-TC-015117.step3.timeout-reversal.json<br>TC-015120 → TD-TC-015120.step1.auth-only.json, TD-TC-015120.step2.cancellation.json, TD-TC-015120.step3.cancellation.json<br>TC-015121 → TD-TC-015121.step1.auth-only.json, TD-TC-015121.step2.cancellation.json, TD-TC-015121.step3.totals.json<br>TC-015130 → TD-TC-015130.step1.return.json, TD-TC-015130.step2.void-return.json<br>TC-015131 → TD-TC-015131.json<br>TC-015132 → TD-TC-015132.step1.return.json, TD-TC-015132.step2.void-return.json<br>TC-015133 → TD-TC-015133.step1.return.json, TD-TC-015133.step2.void-return.json<br>TC-015134 → TD-TC-015134.step1.return.json, TD-TC-015134.step2.void-return.json<br>TC-015135 → TD-TC-015135.step1.return.json, TD-TC-015135.step2.void-return.json, TD-TC-015135.step3.void-return.json<br>TC-015136 → TD-TC-015136.step1.return.json, TD-TC-015136.step2.void-return.json, TD-TC-015136.step3.totals.json<br>TC-015137 → TD-TC-015137.step1.return.json, TD-TC-015137.step2.totals.json<br>TC-015138 → TD-TC-015138.json<br>TC-015140 → TD-TC-015140.json<br>TC-015141 → TD-TC-015141.step1.return.json, TD-TC-015141.step2.void-return.json<br>TC-015142 → TD-TC-015142.step1.return.json, TD-TC-015142.step2.void-return.json<br>TC-015143 → TD-TC-015143.step1.return.json, TD-TC-015143.step2.void-return.json<br>TC-015144 → TD-TC-015144.step1.return.json, TD-TC-015144.step2.void-return.json, TD-TC-015144.step3.void-return.json<br>TC-015145 → TD-TC-015145.step1.return.json, TD-TC-015145.step2.void-return.json, TD-TC-015145.step3.totals.json<br>TC-015146 → TD-TC-015146.step1.return.json, TD-TC-015146.step2.totals.json<br>TC-015147 → TD-TC-015147.json<br>TC-015149 → TD-TC-015149.json<br>TC-015150 → TD-TC-015150.step1.return.json, TD-TC-015150.step2.void-return.json<br>TC-015151 → TD-TC-015151.step1.return.json, TD-TC-015151.step2.void-return.json<br>TC-015152 → TD-TC-015152.step1.return.json, TD-TC-015152.step2.void-return.json<br>TC-015153 → TD-TC-015153.step1.return.json, TD-TC-015153.step2.void-return.json, TD-TC-015153.step3.void-return.json<br>TC-015154 → TD-TC-015154.step1.return.json, TD-TC-015154.step2.void-return.json, TD-TC-015154.step3.totals.json<br>TC-015155 → TD-TC-015155.step1.return.json, TD-TC-015155.step2.totals.json<br>TC-015157 → TD-TC-015157.json<br>TC-015158 → TD-TC-015158.step1.return.json, TD-TC-015158.step2.void-return.json<br>TC-015159 → TD-TC-015159.step1.return.json, TD-TC-015159.step2.void-return.json<br>TC-015160 → TD-TC-015160.step1.return.json, TD-TC-015160.step2.void-return.json<br>TC-015161 → TD-TC-015161.step1.return.json, TD-TC-015161.step2.void-return.json, TD-TC-015161.step3.void-return.json<br>TC-015162 → TD-TC-015162.step1.return.json, TD-TC-015162.step2.void-return.json, TD-TC-015162.step3.totals.json<br>TC-015163 → TD-TC-015163.step1.return.json, TD-TC-015163.step2.totals.json<br>TC-015165 → TD-TC-015165.json<br>TC-015166 → TD-TC-015166.step1.return.json, TD-TC-015166.step2.void-return.json<br>TC-015167 → TD-TC-015167.step1.return.json, TD-TC-015167.step2.void-return.json<br>TC-015168 → TD-TC-015168.step1.return.json, TD-TC-015168.step2.void-return.json<br>TC-015169 → TD-TC-015169.step1.return.json, TD-TC-015169.step2.void-return.json, TD-TC-015169.step3.void-return.json<br>TC-015170 → TD-TC-015170.step1.return.json, TD-TC-015170.step2.void-return.json, TD-TC-015170.step3.totals.json<br>TC-015171 → TD-TC-015171.step1.return.json, TD-TC-015171.step2.totals.json<br>TC-015173 → TD-TC-015173.json<br>TC-015174 → TD-TC-015174.step1.return.json, TD-TC-015174.step2.void-return.json<br>TC-015175 → TD-TC-015175.step1.return.json, TD-TC-015175.step2.void-return.json<br>TC-015176 → TD-TC-015176.step1.return.json, TD-TC-015176.step2.void-return.json<br>TC-015177 → TD-TC-015177.step1.return.json, TD-TC-015177.step2.void-return.json, TD-TC-015177.step3.void-return.json<br>TC-015178 → TD-TC-015178.step1.return.json, TD-TC-015178.step2.void-return.json, TD-TC-015178.step3.totals.json<br>TC-015179 → TD-TC-015179.step1.return.json, TD-TC-015179.step2.totals.json<br>TC-015181 → TD-TC-015181.json<br>TC-015182 → TD-TC-015182.step1.balance-inquiry.json, TD-TC-015182.step2.totals.json<br>TC-015183 → TD-TC-015183.json<br>TC-015185 → TD-TC-015185.json<br>TC-015186 → TD-TC-015186.step1.balance-inquiry.json, TD-TC-015186.step2.totals.json<br>TC-015187 → TD-TC-015187.json<br>TC-015189 → TD-TC-015189.json<br>TC-015190 → TD-TC-015190.step1.balance-inquiry.json, TD-TC-015190.step2.totals.json<br>TC-015192 → TD-TC-015192.json<br>TC-015193 → TD-TC-015193.step1.balance-inquiry.json, TD-TC-015193.step2.totals.json<br>TC-015195 → TD-TC-015195.json<br>TC-015196 → TD-TC-015196.step1.balance-inquiry.json, TD-TC-015196.step2.totals.json<br>TC-015198 → TD-TC-015198.json<br>TC-015199 → TD-TC-015199.step1.balance-inquiry.json, TD-TC-015199.step2.totals.json<br>TC-015214 → TD-TC-015214.step1.purchase.json, TD-TC-015214.step2.reversal.json, TD-TC-015214.step3.reversal.json<br>TC-015216 → TD-TC-015216.step1.purchase.json, TD-TC-015216.step2.reversal.json, TD-TC-015216.step3.reversal.json<br>TC-015218 → TD-TC-015218.step1.purchase.json, TD-TC-015218.step2.reversal.json, TD-TC-015218.step3.reversal.json<br>TC-015220 → TD-TC-015220.step1.purchase.json, TD-TC-015220.step2.reversal.json, TD-TC-015220.step3.reversal.json<br>TC-015222 → TD-TC-015222.step1.purchase.json, TD-TC-015222.step2.reversal.json, TD-TC-015222.step3.reversal.json<br>TC-015224 → TD-TC-015224.step1.purchase.json, TD-TC-015224.step2.reversal.json, TD-TC-015224.step3.reversal.json<br>TC-015239 → TD-TC-015239.json<br>TC-015240 → TD-TC-015240.json<br>TC-015241 → TD-TC-015241.json<br>TC-015242 → TD-TC-015242.json<br>TC-015243 → TD-TC-015243.json<br>TC-015244 → TD-TC-015244.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-014798.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014806** (BR8_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-014806.step1.purchase.json`, `TD-TC-014806.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-014806.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568040096525570`**<br>• **Card Discretionary Block Data** = **`32052016020189063510`**<br>• **Encrypted PIN Block Data** = **`890D8DE4FB63BF6FC5D0D92AB6540D53EA60`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`148061`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-014806.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5568040096525570`**<br>• **Card Discretionary Block Data** = **`3205`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`148061`**<br>• **Approval Number** = **`OALR49`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/pulse_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-014906 → TD-TC-014906.json<br>TC-014913 → TD-TC-014913.json<br>TC-014914 → TD-TC-014914.json<br>TC-014924 → TD-TC-014924.json<br>TC-014951 → TD-TC-014951.json<br>TC-014958 → TD-TC-014958.json<br>TC-014959 → TD-TC-014959.json<br>TC-014969 → TD-TC-014969.json<br>TC-014990 → TD-TC-014990.json<br>TC-014998 → TD-TC-014998.json<br>TC-015008 → TD-TC-015008.json<br>TC-015025 → TD-TC-015025.json<br>TC-015033 → TD-TC-015033.json<br>TC-015043 → TD-TC-015043.json<br>TC-015060 → TD-TC-015060.json<br>TC-015068 → TD-TC-015068.json<br>TC-015078 → TD-TC-015078.json<br>TC-015095 → TD-TC-015095.json<br>TC-015103 → TD-TC-015103.json<br>TC-015113 → TD-TC-015113.json<br>TC-015251 → TD-TC-015251.json<br>TC-015253 → TD-TC-015253.json<br>TC-015254 → TD-TC-015254.json<br>TC-015255 → TD-TC-015255.json<br>TC-015256 → TD-TC-015256.json<br>TC-015258 → TD-TC-015258.json<br>TC-015259 → TD-TC-015259.json<br>TC-015260 → TD-TC-015260.json<br>TC-015261 → TD-TC-015261.json<br>TC-015264 → TD-TC-015264.json<br>TC-015265 → TD-TC-015265.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014906** (BR8_TS7_TC5)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014906.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562509836986603`**<br>• **Card Discretionary Block Data** = **`30042013635318217910`**<br>• **Encrypted PIN Block Data** = **`6205BFCF1E596416264E5CD03F36539BE97A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`149061`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 103](<../../../../30_11_11_full_run/pulse_debit/test_cases/test_cases.jsonl#L103>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-015266 → TD-TC-015266.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015266** (BR8_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-015266.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568407011665221`**<br>• **Card Discretionary Block Data** = **`29012012817462960710`**<br>• **Encrypted PIN Block Data** = **`DA6F0B041A4CB606A082D692F696882F77BA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 412](<../../../../30_11_11_full_run/pulse_debit/test_cases/test_cases.jsonl#L412>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-014798`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-014798 and its test data; several acceptable codes without a stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `530df696`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014798** (BR8_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-014798.step1.purchase.json`, `TD-TC-014798.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 2`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-014798 and its test data; several acceptable codes without a stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-014935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): opened TD-TC-014935.step2.completion.json: no Segment 130 after an EMV contact Auth Only; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `8dc4b56c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014935** (BR8_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014935.step1.auth-only.json`, `TD-TC-014935.step2.completion.json`, `TD-TC-014935.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-014935.step2.completion.json: no Segment 130 after an EMV contact Auth Only; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-014935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C8 (30-11): opened TD-TC-014935.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `7500ae6e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014935** (BR8_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014935.step1.auth-only.json`, `TD-TC-014935.step2.completion.json`, `TD-TC-014935.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-014935.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-015137`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-015137 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `11012dea`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015137** (BR8_TS13_TC9)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-015137.step1.return.json`, `TD-TC-015137.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-015137 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-014801 → TD-TC-014801.step1.purchase.json, TD-TC-014801.step2.reversal.json<br>TC-014804 → TD-TC-014804.step1.purchase.json, TD-TC-014804.step2.timeout-reversal.json<br>TC-014819 → TD-TC-014819.step1.purchase.json, TD-TC-014819.step2.reversal.json<br>TC-014822 → TD-TC-014822.step1.purchase.json, TD-TC-014822.step2.timeout-reversal.json<br>TC-014837 → TD-TC-014837.step1.purchase.json, TD-TC-014837.step2.reversal.json<br>TC-014840 → TD-TC-014840.step1.purchase.json, TD-TC-014840.step2.timeout-reversal.json<br>TC-014854 → TD-TC-014854.step1.purchase.json, TD-TC-014854.step2.reversal.json<br>TC-014857 → TD-TC-014857.step1.purchase.json, TD-TC-014857.step2.timeout-reversal.json<br>TC-014871 → TD-TC-014871.step1.purchase.json, TD-TC-014871.step2.reversal.json<br>TC-014874 → TD-TC-014874.step1.purchase.json, TD-TC-014874.step2.timeout-reversal.json<br>TC-014888 → TD-TC-014888.step1.purchase.json, TD-TC-014888.step2.reversal.json<br>TC-014891 → TD-TC-014891.step1.purchase.json, TD-TC-014891.step2.timeout-reversal.json<br>TC-014921 → TD-TC-014921.step1.auth-only.json, TD-TC-014921.step2.cancellation.json<br>TC-014923 → TD-TC-014923.step1.auth-only.json, TD-TC-014923.step2.completion.json<br>TC-014966 → TD-TC-014966.step1.auth-only.json, TD-TC-014966.step2.cancellation.json<br>TC-014968 → TD-TC-014968.step1.auth-only.json, TD-TC-014968.step2.completion.json<br>TC-015005 → TD-TC-015005.step1.auth-only.json, TD-TC-015005.step2.cancellation.json<br>TC-015007 → TD-TC-015007.step1.auth-only.json, TD-TC-015007.step2.completion.json<br>TC-015040 → TD-TC-015040.step1.auth-only.json, TD-TC-015040.step2.cancellation.json<br>TC-015042 → TD-TC-015042.step1.auth-only.json, TD-TC-015042.step2.completion.json<br>TC-015075 → TD-TC-015075.step1.auth-only.json, TD-TC-015075.step2.cancellation.json<br>TC-015077 → TD-TC-015077.step1.auth-only.json, TD-TC-015077.step2.completion.json<br>TC-015110 → TD-TC-015110.step1.auth-only.json, TD-TC-015110.step2.cancellation.json<br>TC-015112 → TD-TC-015112.step1.auth-only.json, TD-TC-015112.step2.completion.json<br>TC-015133 → TD-TC-015133.step1.return.json, TD-TC-015133.step2.void-return.json<br>TC-015142 → TD-TC-015142.step1.return.json, TD-TC-015142.step2.void-return.json<br>TC-015151 → TD-TC-015151.step1.return.json, TD-TC-015151.step2.void-return.json<br>TC-015159 → TD-TC-015159.step1.return.json, TD-TC-015159.step2.void-return.json<br>TC-015167 → TD-TC-015167.step1.return.json, TD-TC-015167.step2.void-return.json<br>TC-015175 → TD-TC-015175.step1.return.json, TD-TC-015175.step2.void-return.json<br>TC-015258 → TD-TC-015258.json<br>TC-015259 → TD-TC-015259.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014801** (BR8_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-014801.step1.purchase.json`, `TD-TC-014801.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-014801.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-014800`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-014800 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, so the Prompt Code is valid for this PULSE Debit card; the Sequence Number change is the only intended break<br><br>**Conclusion:** validator expects card type 020 Credit<br><br>**Recorded review:** `696f6f32`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014800** (BR8_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014800.step1.purchase.json`, `TD-TC-014800.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (card type 011)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-014800 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, so the Prompt Code is valid for this PULSE Debit card; the Sequence Number change is the only intended break<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-014948`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TD-TC-014948.json and spec p.95 (10.2.2): the debit supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator: premise not in ATL105<br><br>**Recorded review:** `26e7f0b4`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014948** (BR8_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE Debit card (transaction not supported) → declined<br>**File:** `TD-TC-014948.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C011 (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on PULSE Debit card type 011, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-014948.json and spec p.95 (10.2.2): the debit supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: premise not in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-014798`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-014798 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, valid for this PULSE Debit card<br><br>**Conclusion:** validator expects card type 020 Credit<br><br>**Recorded review:** `30ac45a6`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014798** (BR8_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-014798.step1.purchase.json`, `TD-TC-014798.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (card type 011)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-014798 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, valid for this PULSE Debit card<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-015257`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-015257.json: the negative test (N-C7) omits Standard Message Data Segment 100 (only Segment 111 is sent), so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is omission of Segment 100<br><br>**Recorded review:** `f4ae7926`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_debit/PULSE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015257** (BR8_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-015257.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-015257.json: the negative test (N-C7) omits Standard Message Data Segment 100 (only Segment 111 is sent), so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is omission of Segment 100

</td>
</tr>
</tbody>
</table>
