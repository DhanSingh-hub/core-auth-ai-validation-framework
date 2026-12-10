# Run Set 30-11-2026: Defect Sheet (Bank of America Direct Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-662dd59373`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `bank_of_america_direct_debit:main:20261130-221927-4377b6` (status `finalized`)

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

**Main:** [Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md>) · easy-read: [Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md>)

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

13-15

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

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

13-15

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

Generated from the finalized batch(es) `bank_of_america_direct_debit@20261130-221927-4377b6`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-030729 → TD-TC-030729.step1.auth-only.json, TD-TC-030729.step2.completion.json, TD-TC-030729.step3.totals.json<br>TC-030730 → TD-TC-030730.step1.auth-only.json, TD-TC-030730.step2.totals.json<br>TC-030768 → TD-TC-030768.step1.auth-only.json, TD-TC-030768.step2.completion.json, TD-TC-030768.step3.totals.json<br>TC-030769 → TD-TC-030769.step1.auth-only.json, TD-TC-030769.step2.totals.json<br>TC-030803 → TD-TC-030803.step1.auth-only.json, TD-TC-030803.step2.completion.json, TD-TC-030803.step3.totals.json<br>TC-030804 → TD-TC-030804.step1.auth-only.json, TD-TC-030804.step2.totals.json<br>TC-030838 → TD-TC-030838.step1.auth-only.json, TD-TC-030838.step2.completion.json, TD-TC-030838.step3.totals.json<br>TC-030839 → TD-TC-030839.step1.auth-only.json, TD-TC-030839.step2.totals.json<br>TC-030851 → TD-TC-030851.step1.return.json, TD-TC-030851.step2.void-return.json, TD-TC-030851.step3.totals.json<br>TC-030860 → TD-TC-030860.step1.return.json, TD-TC-030860.step2.void-return.json, TD-TC-030860.step3.totals.json<br>TC-030869 → TD-TC-030869.step1.return.json, TD-TC-030869.step2.void-return.json, TD-TC-030869.step3.totals.json<br>TC-030878 → TD-TC-030878.step1.return.json, TD-TC-030878.step2.void-return.json, TD-TC-030878.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030729** (BR46_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-030729.step1.auth-only.json`, `TD-TC-030729.step2.completion.json`, `TD-TC-030729.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030729.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5533425727048500`**<br>• **Card Discretionary Block Data** = **`32031016152158715410`**<br>• **Encrypted PIN Block Data** = **`ADC7B45A912E8E7128CA745C9184BFCDA192`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`307291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030729.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533425727048500`**<br>• **Card Discretionary Block Data** = **`3203`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`307291`**<br>• **Approval Number** = **`ZHCCU6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-030729.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7ZL1YRI2`**<br>• **Software Version** = **`0A3ESXUJ`**<br>• **Firmware Version** = **`VDIATTCB`**<br>• **Sequence Number** = **`307292`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Check by hand:** step 3, [TD-TC-030729.step3.totals.json line 5](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-030629 → TD-TC-030629.step1.purchase.json, TD-TC-030629.step2.reversal.json<br>TC-030630 → TD-TC-030630.step1.purchase.json, TD-TC-030630.step2.timeout-reversal.json<br>TC-030631 → TD-TC-030631.step1.purchase.json, TD-TC-030631.step2.timeout-reversal.json<br>TC-030632 → TD-TC-030632.step1.purchase.json, TD-TC-030632.step2.timeout-reversal.json<br>TC-030636 → TD-TC-030636.step1.purchase.json, TD-TC-030636.step2.timeout-reversal.json, TD-TC-030636.step3.timeout-reversal.json<br>TC-030637 → TD-TC-030637.step1.purchase.json, TD-TC-030637.step2.timeout-reversal.json<br>TC-030646 → TD-TC-030646.step1.purchase.json, TD-TC-030646.step2.reversal.json<br>TC-030647 → TD-TC-030647.step1.purchase.json, TD-TC-030647.step2.reversal.json<br>TC-030648 → TD-TC-030648.step1.purchase.json, TD-TC-030648.step2.timeout-reversal.json<br>TC-030649 → TD-TC-030649.step1.purchase.json, TD-TC-030649.step2.timeout-reversal.json<br>TC-030650 → TD-TC-030650.step1.purchase.json, TD-TC-030650.step2.timeout-reversal.json<br>TC-030654 → TD-TC-030654.step1.purchase.json, TD-TC-030654.step2.timeout-reversal.json, TD-TC-030654.step3.timeout-reversal.json<br>TC-030655 → TD-TC-030655.step1.purchase.json, TD-TC-030655.step2.timeout-reversal.json<br>TC-030664 → TD-TC-030664.step1.purchase.json, TD-TC-030664.step2.reversal.json<br>TC-030665 → TD-TC-030665.step1.purchase.json, TD-TC-030665.step2.reversal.json<br>TC-030666 → TD-TC-030666.step1.purchase.json, TD-TC-030666.step2.timeout-reversal.json<br>TC-030667 → TD-TC-030667.step1.purchase.json, TD-TC-030667.step2.timeout-reversal.json<br>TC-030668 → TD-TC-030668.step1.purchase.json, TD-TC-030668.step2.timeout-reversal.json<br>TC-030672 → TD-TC-030672.step1.purchase.json, TD-TC-030672.step2.timeout-reversal.json, TD-TC-030672.step3.timeout-reversal.json<br>TC-030673 → TD-TC-030673.step1.purchase.json, TD-TC-030673.step2.timeout-reversal.json<br>TC-030682 → TD-TC-030682.step1.purchase.json, TD-TC-030682.step2.reversal.json<br>TC-030683 → TD-TC-030683.step1.purchase.json, TD-TC-030683.step2.reversal.json<br>TC-030684 → TD-TC-030684.step1.purchase.json, TD-TC-030684.step2.timeout-reversal.json<br>TC-030685 → TD-TC-030685.step1.purchase.json, TD-TC-030685.step2.timeout-reversal.json<br>TC-030686 → TD-TC-030686.step1.purchase.json, TD-TC-030686.step2.timeout-reversal.json<br>TC-030690 → TD-TC-030690.step1.purchase.json, TD-TC-030690.step2.timeout-reversal.json, TD-TC-030690.step3.timeout-reversal.json<br>TC-030691 → TD-TC-030691.step1.purchase.json, TD-TC-030691.step2.timeout-reversal.json<br>TC-030715 → TD-TC-030715.step1.auth-only.json, TD-TC-030715.step2.cancellation.json<br>TC-030716 → TD-TC-030716.step1.auth-only.json, TD-TC-030716.step2.cancellation.json<br>TC-030717 → TD-TC-030717.step1.auth-only.json, TD-TC-030717.step2.completion.json<br>TC-030718 → TD-TC-030718.step1.auth-only.json, TD-TC-030718.step2.completion.json<br>TC-030727 → TD-TC-030727.step1.auth-only.json, TD-TC-030727.step2.cancellation.json, TD-TC-030727.step3.cancellation.json<br>TC-030731 → TD-TC-030731.step1.auth-only.json, TD-TC-030731.step2.completion.json<br>TC-030738 → TD-TC-030738.json<br>TC-030754 → TD-TC-030754.step1.auth-only.json, TD-TC-030754.step2.cancellation.json<br>TC-030755 → TD-TC-030755.step1.auth-only.json, TD-TC-030755.step2.cancellation.json<br>TC-030756 → TD-TC-030756.step1.auth-only.json, TD-TC-030756.step2.completion.json<br>TC-030757 → TD-TC-030757.step1.auth-only.json, TD-TC-030757.step2.completion.json<br>TC-030766 → TD-TC-030766.step1.auth-only.json, TD-TC-030766.step2.cancellation.json, TD-TC-030766.step3.cancellation.json<br>TC-030770 → TD-TC-030770.step1.auth-only.json, TD-TC-030770.step2.completion.json<br>TC-030789 → TD-TC-030789.step1.auth-only.json, TD-TC-030789.step2.cancellation.json<br>TC-030790 → TD-TC-030790.step1.auth-only.json, TD-TC-030790.step2.cancellation.json<br>TC-030791 → TD-TC-030791.step1.auth-only.json, TD-TC-030791.step2.completion.json<br>TC-030792 → TD-TC-030792.step1.auth-only.json, TD-TC-030792.step2.completion.json<br>TC-030801 → TD-TC-030801.step1.auth-only.json, TD-TC-030801.step2.cancellation.json, TD-TC-030801.step3.cancellation.json<br>TC-030805 → TD-TC-030805.step1.auth-only.json, TD-TC-030805.step2.completion.json<br>TC-030824 → TD-TC-030824.step1.auth-only.json, TD-TC-030824.step2.cancellation.json<br>TC-030825 → TD-TC-030825.step1.auth-only.json, TD-TC-030825.step2.cancellation.json<br>TC-030826 → TD-TC-030826.step1.auth-only.json, TD-TC-030826.step2.completion.json<br>TC-030827 → TD-TC-030827.step1.auth-only.json, TD-TC-030827.step2.completion.json<br>TC-030836 → TD-TC-030836.step1.auth-only.json, TD-TC-030836.step2.cancellation.json, TD-TC-030836.step3.cancellation.json<br>TC-030840 → TD-TC-030840.step1.auth-only.json, TD-TC-030840.step2.completion.json<br>TC-030847 → TD-TC-030847.step1.return.json, TD-TC-030847.step2.void-return.json<br>TC-030848 → TD-TC-030848.step1.return.json, TD-TC-030848.step2.void-return.json<br>TC-030850 → TD-TC-030850.step1.return.json, TD-TC-030850.step2.void-return.json, TD-TC-030850.step3.void-return.json<br>TC-030856 → TD-TC-030856.step1.return.json, TD-TC-030856.step2.void-return.json<br>TC-030857 → TD-TC-030857.step1.return.json, TD-TC-030857.step2.void-return.json<br>TC-030859 → TD-TC-030859.step1.return.json, TD-TC-030859.step2.void-return.json, TD-TC-030859.step3.void-return.json<br>TC-030865 → TD-TC-030865.step1.return.json, TD-TC-030865.step2.void-return.json<br>TC-030866 → TD-TC-030866.step1.return.json, TD-TC-030866.step2.void-return.json<br>TC-030868 → TD-TC-030868.step1.return.json, TD-TC-030868.step2.void-return.json, TD-TC-030868.step3.void-return.json<br>TC-030874 → TD-TC-030874.step1.return.json, TD-TC-030874.step2.void-return.json<br>TC-030875 → TD-TC-030875.step1.return.json, TD-TC-030875.step2.void-return.json<br>TC-030877 → TD-TC-030877.step1.return.json, TD-TC-030877.step2.void-return.json, TD-TC-030877.step3.void-return.json<br>TC-030907 → TD-TC-030907.step1.purchase.json, TD-TC-030907.step2.reversal.json, TD-TC-030907.step3.reversal.json<br>TC-030909 → TD-TC-030909.step1.purchase.json, TD-TC-030909.step2.reversal.json, TD-TC-030909.step3.reversal.json<br>TC-030911 → TD-TC-030911.step1.purchase.json, TD-TC-030911.step2.reversal.json, TD-TC-030911.step3.reversal.json<br>TC-030913 → TD-TC-030913.step1.purchase.json, TD-TC-030913.step2.reversal.json, TD-TC-030913.step3.reversal.json<br>TC-030932 → TD-TC-030932.json<br>TC-030933 → TD-TC-030933.json<br>TC-030934 → TD-TC-030934.json<br>TC-030936 → TD-TC-030936.json<br>TC-030938 → TD-TC-030938.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-030628.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030629** (BR46_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030629.step1.purchase.json`, `TD-TC-030629.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030629.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5564114576071779`**<br>• **Card Discretionary Block Data** = **`31011016758497705610`**<br>• **Encrypted PIN Block Data** = **`031F27BD0561E3D859F81C9D38361985006D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030629.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5564114576071779`**<br>• **Card Discretionary Block Data** = **`3101`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306291`**<br>• **Approval Number** = **`TA1ID3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030629.step1.purchase.json line 10](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-030933 → TD-TC-030933.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030933** (BR46_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-030933.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5532771308655184`**<br>• **Card Discretionary Block Data** = **`27121012907590266410`**<br>• **Encrypted PIN Block Data** = **`33DD8286B4D95F9E0CA8799C4D4D9329D2A2`**<br>• **Sequence Number** = **`309331`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-030933.json line 27](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-030627 → TD-TC-030627.json<br>TC-030633 → TD-TC-030633.json<br>TC-030634 → TD-TC-030634.step1.purchase.json, TD-TC-030634.step2.reversal.json<br>TC-030635 → TD-TC-030635.step1.purchase.json, TD-TC-030635.step2.timeout-reversal.json<br>TC-030638 → TD-TC-030638.step1.purchase.json, TD-TC-030638.step2.timeout-reversal.json<br>TC-030639 → TD-TC-030639.step1.purchase.json, TD-TC-030639.step2.timeout-reversal.json<br>TC-030640 → TD-TC-030640.step1.purchase.json, TD-TC-030640.step2.timeout-reversal.json, TD-TC-030640.step3.timeout-reversal.json, TD-TC-030640.step4.timeout-reversal.json<br>TC-030641 → TD-TC-030641.step1.purchase.json, TD-TC-030641.step2.reversal.json, TD-TC-030641.step3.totals.json<br>TC-030642 → TD-TC-030642.step1.purchase.json, TD-TC-030642.step2.totals.json<br>TC-030645 → TD-TC-030645.json<br>TC-030651 → TD-TC-030651.json<br>TC-030652 → TD-TC-030652.step1.purchase.json, TD-TC-030652.step2.reversal.json<br>TC-030653 → TD-TC-030653.step1.purchase.json, TD-TC-030653.step2.timeout-reversal.json<br>TC-030656 → TD-TC-030656.step1.purchase.json, TD-TC-030656.step2.timeout-reversal.json<br>TC-030657 → TD-TC-030657.step1.purchase.json, TD-TC-030657.step2.timeout-reversal.json<br>TC-030658 → TD-TC-030658.step1.purchase.json, TD-TC-030658.step2.timeout-reversal.json, TD-TC-030658.step3.timeout-reversal.json, TD-TC-030658.step4.timeout-reversal.json<br>TC-030659 → TD-TC-030659.step1.purchase.json, TD-TC-030659.step2.reversal.json, TD-TC-030659.step3.totals.json<br>TC-030660 → TD-TC-030660.step1.purchase.json, TD-TC-030660.step2.totals.json<br>TC-030663 → TD-TC-030663.json<br>TC-030669 → TD-TC-030669.json<br>TC-030670 → TD-TC-030670.step1.purchase.json, TD-TC-030670.step2.reversal.json<br>TC-030671 → TD-TC-030671.step1.purchase.json, TD-TC-030671.step2.timeout-reversal.json<br>TC-030674 → TD-TC-030674.step1.purchase.json, TD-TC-030674.step2.timeout-reversal.json<br>TC-030675 → TD-TC-030675.step1.purchase.json, TD-TC-030675.step2.timeout-reversal.json<br>TC-030676 → TD-TC-030676.step1.purchase.json, TD-TC-030676.step2.timeout-reversal.json, TD-TC-030676.step3.timeout-reversal.json, TD-TC-030676.step4.timeout-reversal.json<br>TC-030677 → TD-TC-030677.step1.purchase.json, TD-TC-030677.step2.reversal.json, TD-TC-030677.step3.totals.json<br>TC-030678 → TD-TC-030678.step1.purchase.json, TD-TC-030678.step2.totals.json<br>TC-030681 → TD-TC-030681.json<br>TC-030687 → TD-TC-030687.json<br>TC-030688 → TD-TC-030688.step1.purchase.json, TD-TC-030688.step2.reversal.json<br>TC-030689 → TD-TC-030689.step1.purchase.json, TD-TC-030689.step2.timeout-reversal.json<br>TC-030692 → TD-TC-030692.step1.purchase.json, TD-TC-030692.step2.timeout-reversal.json<br>TC-030693 → TD-TC-030693.step1.purchase.json, TD-TC-030693.step2.timeout-reversal.json<br>TC-030694 → TD-TC-030694.step1.purchase.json, TD-TC-030694.step2.timeout-reversal.json, TD-TC-030694.step3.timeout-reversal.json, TD-TC-030694.step4.timeout-reversal.json<br>TC-030695 → TD-TC-030695.step1.purchase.json, TD-TC-030695.step2.reversal.json, TD-TC-030695.step3.totals.json<br>TC-030696 → TD-TC-030696.step1.purchase.json, TD-TC-030696.step2.totals.json<br>TC-030699 → TD-TC-030699.step1.auth-only.json, TD-TC-030699.step2.cancellation.json<br>TC-030700 → TD-TC-030700.step1.auth-only.json, TD-TC-030700.step2.completion.json<br>TC-030701 → TD-TC-030701.json<br>TC-030703 → TD-TC-030703.json<br>TC-030704 → TD-TC-030704.json<br>TC-030705 → TD-TC-030705.json<br>TC-030706 → TD-TC-030706.json<br>TC-030707 → TD-TC-030707.json<br>TC-030709 → TD-TC-030709.json<br>TC-030710 → TD-TC-030710.json<br>TC-030711 → TD-TC-030711.json<br>TC-030712 → TD-TC-030712.json<br>TC-030719 → TD-TC-030719.json<br>TC-030721 → TD-TC-030721.step1.auth-only.json, TD-TC-030721.step2.cancellation.json<br>TC-030722 → TD-TC-030722.step1.auth-only.json, TD-TC-030722.step2.completion.json<br>TC-030723 → TD-TC-030723.step1.auth-only.json, TD-TC-030723.step2.completion.json, TD-TC-030723.step3.reversal.json<br>TC-030724 → TD-TC-030724.step1.auth-only.json, TD-TC-030724.step2.completion.json, TD-TC-030724.step3.timeout-reversal.json<br>TC-030725 → TD-TC-030725.step1.auth-only.json, TD-TC-030725.step2.completion.json<br>TC-030726 → TD-TC-030726.step1.auth-only.json, TD-TC-030726.step2.completion.json<br>TC-030728 → TD-TC-030728.step1.auth-only.json, TD-TC-030728.step2.cancellation.json, TD-TC-030728.step3.totals.json<br>TC-030729 → TD-TC-030729.step1.auth-only.json, TD-TC-030729.step2.completion.json, TD-TC-030729.step3.totals.json<br>TC-030730 → TD-TC-030730.step1.auth-only.json, TD-TC-030730.step2.totals.json<br>TC-030732 → TD-TC-030732.json<br>TC-030733 → TD-TC-030733.json<br>TC-030736 → TD-TC-030736.json<br>TC-030737 → TD-TC-030737.json<br>TC-030739 → TD-TC-030739.json<br>TC-030740 → TD-TC-030740.json<br>TC-030742 → TD-TC-030742.json<br>TC-030743 → TD-TC-030743.json<br>TC-030744 → TD-TC-030744.json<br>TC-030745 → TD-TC-030745.json<br>TC-030746 → TD-TC-030746.json<br>TC-030748 → TD-TC-030748.json<br>TC-030749 → TD-TC-030749.json<br>TC-030750 → TD-TC-030750.json<br>TC-030751 → TD-TC-030751.json<br>TC-030758 → TD-TC-030758.json<br>TC-030760 → TD-TC-030760.step1.auth-only.json, TD-TC-030760.step2.cancellation.json<br>TC-030761 → TD-TC-030761.step1.auth-only.json, TD-TC-030761.step2.completion.json<br>TC-030762 → TD-TC-030762.step1.auth-only.json, TD-TC-030762.step2.completion.json, TD-TC-030762.step3.reversal.json<br>TC-030763 → TD-TC-030763.step1.auth-only.json, TD-TC-030763.step2.completion.json, TD-TC-030763.step3.timeout-reversal.json<br>TC-030764 → TD-TC-030764.step1.auth-only.json, TD-TC-030764.step2.completion.json<br>TC-030765 → TD-TC-030765.step1.auth-only.json, TD-TC-030765.step2.completion.json<br>TC-030767 → TD-TC-030767.step1.auth-only.json, TD-TC-030767.step2.cancellation.json, TD-TC-030767.step3.totals.json<br>TC-030768 → TD-TC-030768.step1.auth-only.json, TD-TC-030768.step2.completion.json, TD-TC-030768.step3.totals.json<br>TC-030769 → TD-TC-030769.step1.auth-only.json, TD-TC-030769.step2.totals.json<br>TC-030771 → TD-TC-030771.json<br>TC-030772 → TD-TC-030772.json<br>TC-030775 → TD-TC-030775.json<br>TC-030777 → TD-TC-030777.json<br>TC-030778 → TD-TC-030778.json<br>TC-030779 → TD-TC-030779.json<br>TC-030780 → TD-TC-030780.json<br>TC-030781 → TD-TC-030781.json<br>TC-030783 → TD-TC-030783.json<br>TC-030784 → TD-TC-030784.json<br>TC-030785 → TD-TC-030785.json<br>TC-030786 → TD-TC-030786.json<br>TC-030793 → TD-TC-030793.json<br>TC-030795 → TD-TC-030795.step1.auth-only.json, TD-TC-030795.step2.cancellation.json<br>TC-030796 → TD-TC-030796.step1.auth-only.json, TD-TC-030796.step2.completion.json<br>TC-030797 → TD-TC-030797.step1.auth-only.json, TD-TC-030797.step2.completion.json, TD-TC-030797.step3.reversal.json<br>TC-030798 → TD-TC-030798.step1.auth-only.json, TD-TC-030798.step2.completion.json, TD-TC-030798.step3.timeout-reversal.json<br>TC-030799 → TD-TC-030799.step1.auth-only.json, TD-TC-030799.step2.completion.json<br>TC-030800 → TD-TC-030800.step1.auth-only.json, TD-TC-030800.step2.completion.json<br>TC-030802 → TD-TC-030802.step1.auth-only.json, TD-TC-030802.step2.cancellation.json, TD-TC-030802.step3.totals.json<br>TC-030803 → TD-TC-030803.step1.auth-only.json, TD-TC-030803.step2.completion.json, TD-TC-030803.step3.totals.json<br>TC-030804 → TD-TC-030804.step1.auth-only.json, TD-TC-030804.step2.totals.json<br>TC-030806 → TD-TC-030806.json<br>TC-030807 → TD-TC-030807.json<br>TC-030810 → TD-TC-030810.json<br>TC-030812 → TD-TC-030812.json<br>TC-030813 → TD-TC-030813.json<br>TC-030814 → TD-TC-030814.json<br>TC-030815 → TD-TC-030815.json<br>TC-030816 → TD-TC-030816.json<br>TC-030818 → TD-TC-030818.json<br>TC-030819 → TD-TC-030819.json<br>TC-030820 → TD-TC-030820.json<br>TC-030821 → TD-TC-030821.json<br>TC-030828 → TD-TC-030828.json<br>TC-030830 → TD-TC-030830.step1.auth-only.json, TD-TC-030830.step2.cancellation.json<br>TC-030831 → TD-TC-030831.step1.auth-only.json, TD-TC-030831.step2.completion.json<br>TC-030832 → TD-TC-030832.step1.auth-only.json, TD-TC-030832.step2.completion.json, TD-TC-030832.step3.reversal.json<br>TC-030833 → TD-TC-030833.step1.auth-only.json, TD-TC-030833.step2.completion.json, TD-TC-030833.step3.timeout-reversal.json<br>TC-030834 → TD-TC-030834.step1.auth-only.json, TD-TC-030834.step2.completion.json<br>TC-030835 → TD-TC-030835.step1.auth-only.json, TD-TC-030835.step2.completion.json<br>TC-030837 → TD-TC-030837.step1.auth-only.json, TD-TC-030837.step2.cancellation.json, TD-TC-030837.step3.totals.json<br>TC-030838 → TD-TC-030838.step1.auth-only.json, TD-TC-030838.step2.completion.json, TD-TC-030838.step3.totals.json<br>TC-030839 → TD-TC-030839.step1.auth-only.json, TD-TC-030839.step2.totals.json<br>TC-030841 → TD-TC-030841.json<br>TC-030842 → TD-TC-030842.json<br>TC-030845 → TD-TC-030845.step1.return.json, TD-TC-030845.step2.void-return.json<br>TC-030846 → TD-TC-030846.json<br>TC-030849 → TD-TC-030849.step1.return.json, TD-TC-030849.step2.void-return.json<br>TC-030851 → TD-TC-030851.step1.return.json, TD-TC-030851.step2.void-return.json, TD-TC-030851.step3.totals.json<br>TC-030852 → TD-TC-030852.step1.return.json, TD-TC-030852.step2.totals.json<br>TC-030855 → TD-TC-030855.json<br>TC-030858 → TD-TC-030858.step1.return.json, TD-TC-030858.step2.void-return.json<br>TC-030860 → TD-TC-030860.step1.return.json, TD-TC-030860.step2.void-return.json, TD-TC-030860.step3.totals.json<br>TC-030861 → TD-TC-030861.step1.return.json, TD-TC-030861.step2.totals.json<br>TC-030864 → TD-TC-030864.json<br>TC-030867 → TD-TC-030867.step1.return.json, TD-TC-030867.step2.void-return.json<br>TC-030869 → TD-TC-030869.step1.return.json, TD-TC-030869.step2.void-return.json, TD-TC-030869.step3.totals.json<br>TC-030870 → TD-TC-030870.step1.return.json, TD-TC-030870.step2.totals.json<br>TC-030873 → TD-TC-030873.json<br>TC-030876 → TD-TC-030876.step1.return.json, TD-TC-030876.step2.void-return.json<br>TC-030878 → TD-TC-030878.step1.return.json, TD-TC-030878.step2.void-return.json, TD-TC-030878.step3.totals.json<br>TC-030879 → TD-TC-030879.step1.return.json, TD-TC-030879.step2.totals.json<br>TC-030882 → TD-TC-030882.json<br>TC-030883 → TD-TC-030883.step1.balance-inquiry.json, TD-TC-030883.step2.totals.json<br>TC-030886 → TD-TC-030886.json<br>TC-030887 → TD-TC-030887.step1.balance-inquiry.json, TD-TC-030887.step2.totals.json<br>TC-030890 → TD-TC-030890.json<br>TC-030891 → TD-TC-030891.step1.balance-inquiry.json, TD-TC-030891.step2.totals.json<br>TC-030894 → TD-TC-030894.json<br>TC-030895 → TD-TC-030895.step1.balance-inquiry.json, TD-TC-030895.step2.totals.json<br>TC-030898 → TD-TC-030898.json<br>TC-030899 → TD-TC-030899.json<br>TC-030900 → TD-TC-030900.json<br>TC-030901 → TD-TC-030901.json<br>TC-030902 → TD-TC-030902.json<br>TC-030903 → TD-TC-030903.json<br>TC-030904 → TD-TC-030904.json<br>TC-030905 → TD-TC-030905.json<br>TC-030906 → TD-TC-030906.json<br>TC-030908 → TD-TC-030908.json<br>TC-030910 → TD-TC-030910.json<br>TC-030912 → TD-TC-030912.json<br>TC-030914 → TD-TC-030914.json<br>TC-030916 → TD-TC-030916.json<br>TC-030918 → TD-TC-030918.json<br>TC-030920 → TD-TC-030920.json<br>TC-030922 → TD-TC-030922.json<br>TC-030923 → TD-TC-030923.json<br>TC-030924 → TD-TC-030924.json<br>TC-030925 → TD-TC-030925.json<br>TC-030926 → TD-TC-030926.json<br>TC-030927 → TD-TC-030927.json<br>TC-030928 → TD-TC-030928.json<br>TC-030929 → TD-TC-030929.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-030626.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030627** (BR46_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030627.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5564100946939399`**<br>• **Card Discretionary Block Data** = **`32111018832632457810`**<br>• **Encrypted PIN Block Data** = **`F8B5C2EFB8EDBCD2B5A80F98A0B08FC74751`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030627.json line 10](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data/TD-TC-030627.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-030642 → TD-TC-030642.step1.purchase.json, TD-TC-030642.step2.totals.json<br>TC-030660 → TD-TC-030660.step1.purchase.json, TD-TC-030660.step2.totals.json<br>TC-030678 → TD-TC-030678.step1.purchase.json, TD-TC-030678.step2.totals.json<br>TC-030696 → TD-TC-030696.step1.purchase.json, TD-TC-030696.step2.totals.json<br>TC-030729 → TD-TC-030729.step1.auth-only.json, TD-TC-030729.step2.completion.json, TD-TC-030729.step3.totals.json<br>TC-030730 → TD-TC-030730.step1.auth-only.json, TD-TC-030730.step2.totals.json<br>TC-030768 → TD-TC-030768.step1.auth-only.json, TD-TC-030768.step2.completion.json, TD-TC-030768.step3.totals.json<br>TC-030769 → TD-TC-030769.step1.auth-only.json, TD-TC-030769.step2.totals.json<br>TC-030803 → TD-TC-030803.step1.auth-only.json, TD-TC-030803.step2.completion.json, TD-TC-030803.step3.totals.json<br>TC-030804 → TD-TC-030804.step1.auth-only.json, TD-TC-030804.step2.totals.json<br>TC-030838 → TD-TC-030838.step1.auth-only.json, TD-TC-030838.step2.completion.json, TD-TC-030838.step3.totals.json<br>TC-030839 → TD-TC-030839.step1.auth-only.json, TD-TC-030839.step2.totals.json<br>TC-030851 → TD-TC-030851.step1.return.json, TD-TC-030851.step2.void-return.json, TD-TC-030851.step3.totals.json<br>TC-030852 → TD-TC-030852.step1.return.json, TD-TC-030852.step2.totals.json<br>TC-030860 → TD-TC-030860.step1.return.json, TD-TC-030860.step2.void-return.json, TD-TC-030860.step3.totals.json<br>TC-030861 → TD-TC-030861.step1.return.json, TD-TC-030861.step2.totals.json<br>TC-030869 → TD-TC-030869.step1.return.json, TD-TC-030869.step2.void-return.json, TD-TC-030869.step3.totals.json<br>TC-030870 → TD-TC-030870.step1.return.json, TD-TC-030870.step2.totals.json<br>TC-030878 → TD-TC-030878.step1.return.json, TD-TC-030878.step2.void-return.json, TD-TC-030878.step3.totals.json<br>TC-030879 → TD-TC-030879.step1.return.json, TD-TC-030879.step2.totals.json<br>TC-030883 → TD-TC-030883.step1.balance-inquiry.json, TD-TC-030883.step2.totals.json<br>TC-030887 → TD-TC-030887.step1.balance-inquiry.json, TD-TC-030887.step2.totals.json<br>TC-030891 → TD-TC-030891.step1.balance-inquiry.json, TD-TC-030891.step2.totals.json<br>TC-030895 → TD-TC-030895.step1.balance-inquiry.json, TD-TC-030895.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030642** (BR46_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-030642.step1.purchase.json`, `TD-TC-030642.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030642.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568178306290930`**<br>• **Card Discretionary Block Data** = **`29091013440158997010`**<br>• **Encrypted PIN Block Data** = **`BECE5D4BF03D3536720EAA102ED503424307`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306421`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030642.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MH5XBXTJ`**<br>• **Software Version** = **`QMD2A2DT`**<br>• **Firmware Version** = **`DMM07NMM`**<br>• **Sequence Number** = **`306422`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-030642.step2.totals.json line 20](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-030634 → TD-TC-030634.step1.purchase.json, TD-TC-030634.step2.reversal.json<br>TC-030635 → TD-TC-030635.step1.purchase.json, TD-TC-030635.step2.timeout-reversal.json<br>TC-030636 → TD-TC-030636.step1.purchase.json, TD-TC-030636.step2.timeout-reversal.json, TD-TC-030636.step3.timeout-reversal.json<br>TC-030638 → TD-TC-030638.step1.purchase.json, TD-TC-030638.step2.timeout-reversal.json<br>TC-030639 → TD-TC-030639.step1.purchase.json, TD-TC-030639.step2.timeout-reversal.json<br>TC-030640 → TD-TC-030640.step1.purchase.json, TD-TC-030640.step2.timeout-reversal.json, TD-TC-030640.step3.timeout-reversal.json, TD-TC-030640.step4.timeout-reversal.json<br>TC-030641 → TD-TC-030641.step1.purchase.json, TD-TC-030641.step2.reversal.json, TD-TC-030641.step3.totals.json<br>TC-030652 → TD-TC-030652.step1.purchase.json, TD-TC-030652.step2.reversal.json<br>TC-030653 → TD-TC-030653.step1.purchase.json, TD-TC-030653.step2.timeout-reversal.json<br>TC-030654 → TD-TC-030654.step1.purchase.json, TD-TC-030654.step2.timeout-reversal.json, TD-TC-030654.step3.timeout-reversal.json<br>TC-030656 → TD-TC-030656.step1.purchase.json, TD-TC-030656.step2.timeout-reversal.json<br>TC-030657 → TD-TC-030657.step1.purchase.json, TD-TC-030657.step2.timeout-reversal.json<br>TC-030658 → TD-TC-030658.step1.purchase.json, TD-TC-030658.step2.timeout-reversal.json, TD-TC-030658.step3.timeout-reversal.json, TD-TC-030658.step4.timeout-reversal.json<br>TC-030659 → TD-TC-030659.step1.purchase.json, TD-TC-030659.step2.reversal.json, TD-TC-030659.step3.totals.json<br>TC-030670 → TD-TC-030670.step1.purchase.json, TD-TC-030670.step2.reversal.json<br>TC-030671 → TD-TC-030671.step1.purchase.json, TD-TC-030671.step2.timeout-reversal.json<br>TC-030672 → TD-TC-030672.step1.purchase.json, TD-TC-030672.step2.timeout-reversal.json, TD-TC-030672.step3.timeout-reversal.json<br>TC-030674 → TD-TC-030674.step1.purchase.json, TD-TC-030674.step2.timeout-reversal.json<br>TC-030675 → TD-TC-030675.step1.purchase.json, TD-TC-030675.step2.timeout-reversal.json<br>TC-030676 → TD-TC-030676.step1.purchase.json, TD-TC-030676.step2.timeout-reversal.json, TD-TC-030676.step3.timeout-reversal.json, TD-TC-030676.step4.timeout-reversal.json<br>TC-030677 → TD-TC-030677.step1.purchase.json, TD-TC-030677.step2.reversal.json, TD-TC-030677.step3.totals.json<br>TC-030688 → TD-TC-030688.step1.purchase.json, TD-TC-030688.step2.reversal.json<br>TC-030689 → TD-TC-030689.step1.purchase.json, TD-TC-030689.step2.timeout-reversal.json<br>TC-030690 → TD-TC-030690.step1.purchase.json, TD-TC-030690.step2.timeout-reversal.json, TD-TC-030690.step3.timeout-reversal.json<br>TC-030692 → TD-TC-030692.step1.purchase.json, TD-TC-030692.step2.timeout-reversal.json<br>TC-030693 → TD-TC-030693.step1.purchase.json, TD-TC-030693.step2.timeout-reversal.json<br>TC-030694 → TD-TC-030694.step1.purchase.json, TD-TC-030694.step2.timeout-reversal.json, TD-TC-030694.step3.timeout-reversal.json, TD-TC-030694.step4.timeout-reversal.json<br>TC-030695 → TD-TC-030695.step1.purchase.json, TD-TC-030695.step2.reversal.json, TD-TC-030695.step3.totals.json<br>TC-030699 → TD-TC-030699.step1.auth-only.json, TD-TC-030699.step2.cancellation.json<br>TC-030721 → TD-TC-030721.step1.auth-only.json, TD-TC-030721.step2.cancellation.json<br>TC-030723 → TD-TC-030723.step1.auth-only.json, TD-TC-030723.step2.completion.json, TD-TC-030723.step3.reversal.json<br>TC-030724 → TD-TC-030724.step1.auth-only.json, TD-TC-030724.step2.completion.json, TD-TC-030724.step3.timeout-reversal.json<br>TC-030727 → TD-TC-030727.step1.auth-only.json, TD-TC-030727.step2.cancellation.json, TD-TC-030727.step3.cancellation.json<br>TC-030728 → TD-TC-030728.step1.auth-only.json, TD-TC-030728.step2.cancellation.json, TD-TC-030728.step3.totals.json<br>TC-030739 → TD-TC-030739.json<br>TC-030760 → TD-TC-030760.step1.auth-only.json, TD-TC-030760.step2.cancellation.json<br>TC-030762 → TD-TC-030762.step1.auth-only.json, TD-TC-030762.step2.completion.json, TD-TC-030762.step3.reversal.json<br>TC-030763 → TD-TC-030763.step1.auth-only.json, TD-TC-030763.step2.completion.json, TD-TC-030763.step3.timeout-reversal.json<br>TC-030766 → TD-TC-030766.step1.auth-only.json, TD-TC-030766.step2.cancellation.json, TD-TC-030766.step3.cancellation.json<br>TC-030767 → TD-TC-030767.step1.auth-only.json, TD-TC-030767.step2.cancellation.json, TD-TC-030767.step3.totals.json<br>TC-030795 → TD-TC-030795.step1.auth-only.json, TD-TC-030795.step2.cancellation.json<br>TC-030797 → TD-TC-030797.step1.auth-only.json, TD-TC-030797.step2.completion.json, TD-TC-030797.step3.reversal.json<br>TC-030798 → TD-TC-030798.step1.auth-only.json, TD-TC-030798.step2.completion.json, TD-TC-030798.step3.timeout-reversal.json<br>TC-030801 → TD-TC-030801.step1.auth-only.json, TD-TC-030801.step2.cancellation.json, TD-TC-030801.step3.cancellation.json<br>TC-030802 → TD-TC-030802.step1.auth-only.json, TD-TC-030802.step2.cancellation.json, TD-TC-030802.step3.totals.json<br>TC-030830 → TD-TC-030830.step1.auth-only.json, TD-TC-030830.step2.cancellation.json<br>TC-030832 → TD-TC-030832.step1.auth-only.json, TD-TC-030832.step2.completion.json, TD-TC-030832.step3.reversal.json<br>TC-030833 → TD-TC-030833.step1.auth-only.json, TD-TC-030833.step2.completion.json, TD-TC-030833.step3.timeout-reversal.json<br>TC-030836 → TD-TC-030836.step1.auth-only.json, TD-TC-030836.step2.cancellation.json, TD-TC-030836.step3.cancellation.json<br>TC-030837 → TD-TC-030837.step1.auth-only.json, TD-TC-030837.step2.cancellation.json, TD-TC-030837.step3.totals.json<br>TC-030845 → TD-TC-030845.step1.return.json, TD-TC-030845.step2.void-return.json<br>TC-030846 → TD-TC-030846.json<br>TC-030847 → TD-TC-030847.step1.return.json, TD-TC-030847.step2.void-return.json<br>TC-030848 → TD-TC-030848.step1.return.json, TD-TC-030848.step2.void-return.json<br>TC-030849 → TD-TC-030849.step1.return.json, TD-TC-030849.step2.void-return.json<br>TC-030850 → TD-TC-030850.step1.return.json, TD-TC-030850.step2.void-return.json, TD-TC-030850.step3.void-return.json<br>TC-030851 → TD-TC-030851.step1.return.json, TD-TC-030851.step2.void-return.json, TD-TC-030851.step3.totals.json<br>TC-030852 → TD-TC-030852.step1.return.json, TD-TC-030852.step2.totals.json<br>TC-030855 → TD-TC-030855.json<br>TC-030856 → TD-TC-030856.step1.return.json, TD-TC-030856.step2.void-return.json<br>TC-030857 → TD-TC-030857.step1.return.json, TD-TC-030857.step2.void-return.json<br>TC-030858 → TD-TC-030858.step1.return.json, TD-TC-030858.step2.void-return.json<br>TC-030859 → TD-TC-030859.step1.return.json, TD-TC-030859.step2.void-return.json, TD-TC-030859.step3.void-return.json<br>TC-030860 → TD-TC-030860.step1.return.json, TD-TC-030860.step2.void-return.json, TD-TC-030860.step3.totals.json<br>TC-030861 → TD-TC-030861.step1.return.json, TD-TC-030861.step2.totals.json<br>TC-030864 → TD-TC-030864.json<br>TC-030865 → TD-TC-030865.step1.return.json, TD-TC-030865.step2.void-return.json<br>TC-030866 → TD-TC-030866.step1.return.json, TD-TC-030866.step2.void-return.json<br>TC-030867 → TD-TC-030867.step1.return.json, TD-TC-030867.step2.void-return.json<br>TC-030868 → TD-TC-030868.step1.return.json, TD-TC-030868.step2.void-return.json, TD-TC-030868.step3.void-return.json<br>TC-030869 → TD-TC-030869.step1.return.json, TD-TC-030869.step2.void-return.json, TD-TC-030869.step3.totals.json<br>TC-030870 → TD-TC-030870.step1.return.json, TD-TC-030870.step2.totals.json<br>TC-030873 → TD-TC-030873.json<br>TC-030874 → TD-TC-030874.step1.return.json, TD-TC-030874.step2.void-return.json<br>TC-030875 → TD-TC-030875.step1.return.json, TD-TC-030875.step2.void-return.json<br>TC-030876 → TD-TC-030876.step1.return.json, TD-TC-030876.step2.void-return.json<br>TC-030877 → TD-TC-030877.step1.return.json, TD-TC-030877.step2.void-return.json, TD-TC-030877.step3.void-return.json<br>TC-030878 → TD-TC-030878.step1.return.json, TD-TC-030878.step2.void-return.json, TD-TC-030878.step3.totals.json<br>TC-030879 → TD-TC-030879.step1.return.json, TD-TC-030879.step2.totals.json<br>TC-030882 → TD-TC-030882.json<br>TC-030883 → TD-TC-030883.step1.balance-inquiry.json, TD-TC-030883.step2.totals.json<br>TC-030886 → TD-TC-030886.json<br>TC-030887 → TD-TC-030887.step1.balance-inquiry.json, TD-TC-030887.step2.totals.json<br>TC-030890 → TD-TC-030890.json<br>TC-030891 → TD-TC-030891.step1.balance-inquiry.json, TD-TC-030891.step2.totals.json<br>TC-030894 → TD-TC-030894.json<br>TC-030895 → TD-TC-030895.step1.balance-inquiry.json, TD-TC-030895.step2.totals.json<br>TC-030907 → TD-TC-030907.step1.purchase.json, TD-TC-030907.step2.reversal.json, TD-TC-030907.step3.reversal.json<br>TC-030909 → TD-TC-030909.step1.purchase.json, TD-TC-030909.step2.reversal.json, TD-TC-030909.step3.reversal.json<br>TC-030911 → TD-TC-030911.step1.purchase.json, TD-TC-030911.step2.reversal.json, TD-TC-030911.step3.reversal.json<br>TC-030913 → TD-TC-030913.step1.purchase.json, TD-TC-030913.step2.reversal.json, TD-TC-030913.step3.reversal.json<br>TC-030922 → TD-TC-030922.json<br>TC-030923 → TD-TC-030923.json<br>TC-030924 → TD-TC-030924.json<br>TC-030925 → TD-TC-030925.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030626.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030634** (BR46_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-030634.step1.purchase.json`, `TD-TC-030634.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030634.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532472473292628`**<br>• **Card Discretionary Block Data** = **`31081019075030980610`**<br>• **Encrypted PIN Block Data** = **`4BB3970E5EAAC76C99940D9A45825643D830`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030634.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532472473292628`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306341`**<br>• **Approval Number** = **`EPYCWO`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-030701 → TD-TC-030701.json<br>TC-030709 → TD-TC-030709.json<br>TC-030719 → TD-TC-030719.json<br>TC-030740 → TD-TC-030740.json<br>TC-030748 → TD-TC-030748.json<br>TC-030758 → TD-TC-030758.json<br>TC-030775 → TD-TC-030775.json<br>TC-030783 → TD-TC-030783.json<br>TC-030793 → TD-TC-030793.json<br>TC-030810 → TD-TC-030810.json<br>TC-030818 → TD-TC-030818.json<br>TC-030828 → TD-TC-030828.json<br>TC-030932 → TD-TC-030932.json<br>TC-030933 → TD-TC-030933.json<br>TC-030934 → TD-TC-030934.json<br>TC-030936 → TD-TC-030936.json<br>TC-030938 → TD-TC-030938.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030701** (BR46_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-030701.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5565774542478538`**<br>• **Card Discretionary Block Data** = **`29071019417964839910`**<br>• **Encrypted PIN Block Data** = **`7038FA32BF0BFF863BAA1D60BBA455D6B4BD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`307011`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-030738`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened TD-TC-030738.json and the test case; no compendium rule states that a Mail/Phone Reversal is unsupported for this debit card or that the host declines it - BUYPASS must confirm the premise.<br><br>**Action:** a decline justified by an ATL105 rule<br><br>**Recorded review:** `1def6606`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030738** (BR46_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) → declined<br>**File:** `TD-TC-030738.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `C011 Mail/Phone Reversal on Bank of America Direct Debit, expected Response Code 1` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened TD-TC-030738.json and the test case; no compendium rule states that a Mail/Phone Reversal is unsupported for this debit card or that the host declines it - BUYPASS must confirm the premise. ⚠️<br><br>**Step 4: Action.** a decline justified by an ATL105 rule

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-030626`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened test case TC-030626 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `c6b55d78`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030626** (BR46_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-030626.step1.purchase.json`, `TD-TC-030626.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened test case TC-030626 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-030729`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): Opened TD-TC-030729 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion.<br><br>**Action:** to confirm whether the Authorization Only leaves an AO bucket after its completion<br><br>**Recorded review:** `7c7e74aa`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030729** (BR46_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-030729.step1.auth-only.json`, `TD-TC-030729.step2.completion.json`, `TD-TC-030729.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 totals → Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `DB only; no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TD-TC-030729 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion. ⚠️<br><br>**Step 4: Action.** to confirm whether the Authorization Only leaves an AO bucket after its completion

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-030852`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): Opened TD-TC-030852 step1 (return 7011, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts.<br><br>**Action:** negative amount (-1500), whose representation ATL105 does not define<br><br>**Recorded review:** `4dab1488`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030852** (BR46_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-030852.step1.return.json`, `TD-TC-030852.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 totals → Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-030852 step1 (return 7011, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts. ⚠️<br><br>**Step 4: Action.** negative amount (-1500), whose representation ATL105 does not define

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-030632 → TD-TC-030632.step1.purchase.json, TD-TC-030632.step2.timeout-reversal.json<br>TC-030647 → TD-TC-030647.step1.purchase.json, TD-TC-030647.step2.reversal.json<br>TC-030650 → TD-TC-030650.step1.purchase.json, TD-TC-030650.step2.timeout-reversal.json<br>TC-030665 → TD-TC-030665.step1.purchase.json, TD-TC-030665.step2.reversal.json<br>TC-030668 → TD-TC-030668.step1.purchase.json, TD-TC-030668.step2.timeout-reversal.json<br>TC-030683 → TD-TC-030683.step1.purchase.json, TD-TC-030683.step2.reversal.json<br>TC-030686 → TD-TC-030686.step1.purchase.json, TD-TC-030686.step2.timeout-reversal.json<br>TC-030716 → TD-TC-030716.step1.auth-only.json, TD-TC-030716.step2.cancellation.json<br>TC-030718 → TD-TC-030718.step1.auth-only.json, TD-TC-030718.step2.completion.json<br>TC-030755 → TD-TC-030755.step1.auth-only.json, TD-TC-030755.step2.cancellation.json<br>TC-030757 → TD-TC-030757.step1.auth-only.json, TD-TC-030757.step2.completion.json<br>TC-030790 → TD-TC-030790.step1.auth-only.json, TD-TC-030790.step2.cancellation.json<br>TC-030792 → TD-TC-030792.step1.auth-only.json, TD-TC-030792.step2.completion.json<br>TC-030825 → TD-TC-030825.step1.auth-only.json, TD-TC-030825.step2.cancellation.json<br>TC-030827 → TD-TC-030827.step1.auth-only.json, TD-TC-030827.step2.completion.json<br>TC-030848 → TD-TC-030848.step1.return.json, TD-TC-030848.step2.void-return.json<br>TC-030857 → TD-TC-030857.step1.return.json, TD-TC-030857.step2.void-return.json<br>TC-030866 → TD-TC-030866.step1.return.json, TD-TC-030866.step2.void-return.json<br>TC-030875 → TD-TC-030875.step1.return.json, TD-TC-030875.step2.void-return.json<br>TC-030934 → TD-TC-030934.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030632** (BR46_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030632.step1.purchase.json`, `TD-TC-030632.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-030632.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-030628`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened TD-TC-030628 step1/step2; 011 is a valid Appendix E debit card type (compendium p.274) and Bank of America Direct is a Debit authorizer (Appendix C-2, PDF p.505); with a PIN block this is PIN debit, so 020 Credit is not required and the second-rule finding is a false positive.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `bcfb99de`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030628** (BR46_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030628.step1.purchase.json`, `TD-TC-030628.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 (Card Type 011 Debit checking) with an Encrypted PIN Block` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened TD-TC-030628 step1/step2; 011 is a valid Appendix E debit card type (compendium p.274) and Bank of America Direct is a Debit authorizer (Appendix C-2, PDF p.505); with a PIN block this is PIN debit, so 020 Credit is not required and the second-rule finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-030626`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened TD-TC-030626 step1/step2; 011 is a valid Appendix E debit card type and Bank of America Direct is a Debit authorizer (Appendix C-2, PDF p.505), so the PIN-debit purchase correctly uses 0011, not 020 Credit.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `5cf09f4c`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030626** (BR46_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-030626.step1.purchase.json`, `TD-TC-030626.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 (Card Type 011 Debit checking) with an Encrypted PIN Block` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-030626 step1/step2; 011 is a valid Appendix E debit card type and Bank of America Direct is a Debit authorizer (Appendix C-2, PDF p.505), so the PIN-debit purchase correctly uses 0011, not 020 Credit.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-030629`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened TD-TC-030629 step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br><br>**Conclusion:** a second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `48a7df03`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_debit/Bank_of_America_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030629** (BR46_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030629.step1.purchase.json`, `TD-TC-030629.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-030629 step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
