# Run Set 30-11-2026: Defect Sheet (NYCE Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/nyce_debit/test_cases/test_cases.jsonl>) (412 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/nyce_debit/test_data>) (714 files)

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

**Main:** `atl105-full-generated-f5ecd1d761`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `nyce_debit:main:20261130-222508-061309` (status `finalized`)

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

**Main:** [NYCE_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md>) · easy-read: [NYCE_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md>)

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

9-14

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

15-18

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (5 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

9-14

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

15-18

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `nyce_debit@20261130-222508-061309`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**18 TCs** (Main)<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json<br>TC-023130 → TD-TC-023130.step1.auth-only.json, TD-TC-023130.step2.totals.json<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023176 → TD-TC-023176.step1.auth-only.json, TD-TC-023176.step2.totals.json<br>TC-023211 → TD-TC-023211.step1.auth-only.json, TD-TC-023211.step2.completion.json, TD-TC-023211.step3.totals.json<br>TC-023212 → TD-TC-023212.step1.auth-only.json, TD-TC-023212.step2.totals.json<br>TC-023246 → TD-TC-023246.step1.auth-only.json, TD-TC-023246.step2.completion.json, TD-TC-023246.step3.totals.json<br>TC-023247 → TD-TC-023247.step1.auth-only.json, TD-TC-023247.step2.totals.json<br>TC-023281 → TD-TC-023281.step1.auth-only.json, TD-TC-023281.step2.completion.json, TD-TC-023281.step3.totals.json<br>TC-023282 → TD-TC-023282.step1.auth-only.json, TD-TC-023282.step2.totals.json<br>TC-023316 → TD-TC-023316.step1.auth-only.json, TD-TC-023316.step2.completion.json, TD-TC-023316.step3.totals.json<br>TC-023317 → TD-TC-023317.step1.auth-only.json, TD-TC-023317.step2.totals.json<br>TC-023330 → TD-TC-023330.step1.return.json, TD-TC-023330.step2.void-return.json, TD-TC-023330.step3.totals.json<br>TC-023339 → TD-TC-023339.step1.return.json, TD-TC-023339.step2.void-return.json, TD-TC-023339.step3.totals.json<br>TC-023348 → TD-TC-023348.step1.return.json, TD-TC-023348.step2.void-return.json, TD-TC-023348.step3.totals.json<br>TC-023356 → TD-TC-023356.step1.return.json, TD-TC-023356.step2.void-return.json, TD-TC-023356.step3.totals.json<br>TC-023364 → TD-TC-023364.step1.return.json, TD-TC-023364.step2.void-return.json, TD-TC-023364.step3.totals.json<br>TC-023372 → TD-TC-023372.step1.return.json, TD-TC-023372.step2.void-return.json, TD-TC-023372.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-023129.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562154629473681`**<br>• **Card Discretionary Block Data** = **`30032012292030289210`**<br>• **Encrypted PIN Block Data** = **`ABE553DB52027A7A211103D0812F9CD4A13C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`231291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023129.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562154629473681`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`231291`**<br>• **Approval Number** = **`VBK4DJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-023129.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`W9MPCJQC`**<br>• **Software Version** = **`SPMT1ZYY`**<br>• **Firmware Version** = **`EYS952XB`**<br>• **Sequence Number** = **`231292`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture<br><br>**Check by hand:** step 3, [TD-TC-023129.step3.totals.json line 5](<../../../../30_11_11_full_run/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-022995 → TD-TC-022995.step1.purchase.json, TD-TC-022995.step2.reversal.json<br>TC-022996 → TD-TC-022996.step1.purchase.json, TD-TC-022996.step2.timeout-reversal.json<br>TC-022997 → TD-TC-022997.step1.purchase.json, TD-TC-022997.step2.timeout-reversal.json<br>TC-022998 → TD-TC-022998.step1.purchase.json, TD-TC-022998.step2.timeout-reversal.json<br>TC-023002 → TD-TC-023002.step1.purchase.json, TD-TC-023002.step2.timeout-reversal.json, TD-TC-023002.step3.timeout-reversal.json<br>TC-023003 → TD-TC-023003.step1.purchase.json, TD-TC-023003.step2.timeout-reversal.json<br>TC-023012 → TD-TC-023012.step1.purchase.json, TD-TC-023012.step2.reversal.json<br>TC-023013 → TD-TC-023013.step1.purchase.json, TD-TC-023013.step2.reversal.json<br>TC-023014 → TD-TC-023014.step1.purchase.json, TD-TC-023014.step2.timeout-reversal.json<br>TC-023015 → TD-TC-023015.step1.purchase.json, TD-TC-023015.step2.timeout-reversal.json<br>TC-023016 → TD-TC-023016.step1.purchase.json, TD-TC-023016.step2.timeout-reversal.json<br>TC-023020 → TD-TC-023020.step1.purchase.json, TD-TC-023020.step2.timeout-reversal.json, TD-TC-023020.step3.timeout-reversal.json<br>TC-023021 → TD-TC-023021.step1.purchase.json, TD-TC-023021.step2.timeout-reversal.json<br>TC-023030 → TD-TC-023030.step1.purchase.json, TD-TC-023030.step2.reversal.json<br>TC-023031 → TD-TC-023031.step1.purchase.json, TD-TC-023031.step2.reversal.json<br>TC-023032 → TD-TC-023032.step1.purchase.json, TD-TC-023032.step2.timeout-reversal.json<br>TC-023033 → TD-TC-023033.step1.purchase.json, TD-TC-023033.step2.timeout-reversal.json<br>TC-023034 → TD-TC-023034.step1.purchase.json, TD-TC-023034.step2.timeout-reversal.json<br>TC-023038 → TD-TC-023038.step1.purchase.json, TD-TC-023038.step2.timeout-reversal.json, TD-TC-023038.step3.timeout-reversal.json<br>TC-023039 → TD-TC-023039.step1.purchase.json, TD-TC-023039.step2.timeout-reversal.json<br>TC-023047 → TD-TC-023047.step1.purchase.json, TD-TC-023047.step2.reversal.json<br>TC-023048 → TD-TC-023048.step1.purchase.json, TD-TC-023048.step2.reversal.json<br>TC-023049 → TD-TC-023049.step1.purchase.json, TD-TC-023049.step2.timeout-reversal.json<br>TC-023050 → TD-TC-023050.step1.purchase.json, TD-TC-023050.step2.timeout-reversal.json<br>TC-023051 → TD-TC-023051.step1.purchase.json, TD-TC-023051.step2.timeout-reversal.json<br>TC-023055 → TD-TC-023055.step1.purchase.json, TD-TC-023055.step2.timeout-reversal.json, TD-TC-023055.step3.timeout-reversal.json<br>TC-023056 → TD-TC-023056.step1.purchase.json, TD-TC-023056.step2.timeout-reversal.json<br>TC-023064 → TD-TC-023064.step1.purchase.json, TD-TC-023064.step2.reversal.json<br>TC-023065 → TD-TC-023065.step1.purchase.json, TD-TC-023065.step2.reversal.json<br>TC-023066 → TD-TC-023066.step1.purchase.json, TD-TC-023066.step2.timeout-reversal.json<br>TC-023067 → TD-TC-023067.step1.purchase.json, TD-TC-023067.step2.timeout-reversal.json<br>TC-023068 → TD-TC-023068.step1.purchase.json, TD-TC-023068.step2.timeout-reversal.json<br>TC-023072 → TD-TC-023072.step1.purchase.json, TD-TC-023072.step2.timeout-reversal.json, TD-TC-023072.step3.timeout-reversal.json<br>TC-023073 → TD-TC-023073.step1.purchase.json, TD-TC-023073.step2.timeout-reversal.json<br>TC-023081 → TD-TC-023081.step1.purchase.json, TD-TC-023081.step2.reversal.json<br>TC-023082 → TD-TC-023082.step1.purchase.json, TD-TC-023082.step2.reversal.json<br>TC-023083 → TD-TC-023083.step1.purchase.json, TD-TC-023083.step2.timeout-reversal.json<br>TC-023084 → TD-TC-023084.step1.purchase.json, TD-TC-023084.step2.timeout-reversal.json<br>TC-023085 → TD-TC-023085.step1.purchase.json, TD-TC-023085.step2.timeout-reversal.json<br>TC-023089 → TD-TC-023089.step1.purchase.json, TD-TC-023089.step2.timeout-reversal.json, TD-TC-023089.step3.timeout-reversal.json<br>TC-023090 → TD-TC-023090.step1.purchase.json, TD-TC-023090.step2.timeout-reversal.json<br>TC-023114 → TD-TC-023114.step1.auth-only.json, TD-TC-023114.step2.cancellation.json<br>TC-023115 → TD-TC-023115.step1.auth-only.json, TD-TC-023115.step2.cancellation.json<br>TC-023116 → TD-TC-023116.step1.auth-only.json, TD-TC-023116.step2.completion.json<br>TC-023117 → TD-TC-023117.step1.auth-only.json, TD-TC-023117.step2.completion.json<br>TC-023127 → TD-TC-023127.step1.auth-only.json, TD-TC-023127.step2.cancellation.json, TD-TC-023127.step3.cancellation.json<br>TC-023135 → TD-TC-023135.step1.auth-only.json, TD-TC-023135.step2.completion.json<br>TC-023142 → TD-TC-023142.json<br>TC-023159 → TD-TC-023159.step1.auth-only.json, TD-TC-023159.step2.cancellation.json<br>TC-023160 → TD-TC-023160.step1.auth-only.json, TD-TC-023160.step2.cancellation.json<br>TC-023161 → TD-TC-023161.step1.auth-only.json, TD-TC-023161.step2.completion.json<br>TC-023162 → TD-TC-023162.step1.auth-only.json, TD-TC-023162.step2.completion.json<br>TC-023173 → TD-TC-023173.step1.auth-only.json, TD-TC-023173.step2.cancellation.json, TD-TC-023173.step3.cancellation.json<br>TC-023179 → TD-TC-023179.step1.auth-only.json, TD-TC-023179.step2.completion.json<br>TC-023198 → TD-TC-023198.step1.auth-only.json, TD-TC-023198.step2.cancellation.json<br>TC-023199 → TD-TC-023199.step1.auth-only.json, TD-TC-023199.step2.cancellation.json<br>TC-023200 → TD-TC-023200.step1.auth-only.json, TD-TC-023200.step2.completion.json<br>TC-023201 → TD-TC-023201.step1.auth-only.json, TD-TC-023201.step2.completion.json<br>TC-023209 → TD-TC-023209.step1.auth-only.json, TD-TC-023209.step2.cancellation.json, TD-TC-023209.step3.cancellation.json<br>TC-023214 → TD-TC-023214.step1.auth-only.json, TD-TC-023214.step2.completion.json<br>TC-023233 → TD-TC-023233.step1.auth-only.json, TD-TC-023233.step2.cancellation.json<br>TC-023234 → TD-TC-023234.step1.auth-only.json, TD-TC-023234.step2.cancellation.json<br>TC-023235 → TD-TC-023235.step1.auth-only.json, TD-TC-023235.step2.completion.json<br>TC-023236 → TD-TC-023236.step1.auth-only.json, TD-TC-023236.step2.completion.json<br>TC-023244 → TD-TC-023244.step1.auth-only.json, TD-TC-023244.step2.cancellation.json, TD-TC-023244.step3.cancellation.json<br>TC-023249 → TD-TC-023249.step1.auth-only.json, TD-TC-023249.step2.completion.json<br>TC-023268 → TD-TC-023268.step1.auth-only.json, TD-TC-023268.step2.cancellation.json<br>TC-023269 → TD-TC-023269.step1.auth-only.json, TD-TC-023269.step2.cancellation.json<br>TC-023270 → TD-TC-023270.step1.auth-only.json, TD-TC-023270.step2.completion.json<br>TC-023271 → TD-TC-023271.step1.auth-only.json, TD-TC-023271.step2.completion.json<br>TC-023279 → TD-TC-023279.step1.auth-only.json, TD-TC-023279.step2.cancellation.json, TD-TC-023279.step3.cancellation.json<br>TC-023284 → TD-TC-023284.step1.auth-only.json, TD-TC-023284.step2.completion.json<br>TC-023303 → TD-TC-023303.step1.auth-only.json, TD-TC-023303.step2.cancellation.json<br>TC-023304 → TD-TC-023304.step1.auth-only.json, TD-TC-023304.step2.cancellation.json<br>TC-023305 → TD-TC-023305.step1.auth-only.json, TD-TC-023305.step2.completion.json<br>TC-023306 → TD-TC-023306.step1.auth-only.json, TD-TC-023306.step2.completion.json<br>TC-023314 → TD-TC-023314.step1.auth-only.json, TD-TC-023314.step2.cancellation.json, TD-TC-023314.step3.cancellation.json<br>TC-023319 → TD-TC-023319.step1.auth-only.json, TD-TC-023319.step2.completion.json<br>TC-023326 → TD-TC-023326.step1.return.json, TD-TC-023326.step2.void-return.json<br>TC-023327 → TD-TC-023327.step1.return.json, TD-TC-023327.step2.void-return.json<br>TC-023329 → TD-TC-023329.step1.return.json, TD-TC-023329.step2.void-return.json, TD-TC-023329.step3.void-return.json<br>TC-023335 → TD-TC-023335.step1.return.json, TD-TC-023335.step2.void-return.json<br>TC-023336 → TD-TC-023336.step1.return.json, TD-TC-023336.step2.void-return.json<br>TC-023338 → TD-TC-023338.step1.return.json, TD-TC-023338.step2.void-return.json, TD-TC-023338.step3.void-return.json<br>TC-023344 → TD-TC-023344.step1.return.json, TD-TC-023344.step2.void-return.json<br>TC-023345 → TD-TC-023345.step1.return.json, TD-TC-023345.step2.void-return.json<br>TC-023347 → TD-TC-023347.step1.return.json, TD-TC-023347.step2.void-return.json, TD-TC-023347.step3.void-return.json<br>TC-023352 → TD-TC-023352.step1.return.json, TD-TC-023352.step2.void-return.json<br>TC-023353 → TD-TC-023353.step1.return.json, TD-TC-023353.step2.void-return.json<br>TC-023355 → TD-TC-023355.step1.return.json, TD-TC-023355.step2.void-return.json, TD-TC-023355.step3.void-return.json<br>TC-023360 → TD-TC-023360.step1.return.json, TD-TC-023360.step2.void-return.json<br>TC-023361 → TD-TC-023361.step1.return.json, TD-TC-023361.step2.void-return.json<br>TC-023363 → TD-TC-023363.step1.return.json, TD-TC-023363.step2.void-return.json, TD-TC-023363.step3.void-return.json<br>TC-023368 → TD-TC-023368.step1.return.json, TD-TC-023368.step2.void-return.json<br>TC-023369 → TD-TC-023369.step1.return.json, TD-TC-023369.step2.void-return.json<br>TC-023371 → TD-TC-023371.step1.return.json, TD-TC-023371.step2.void-return.json, TD-TC-023371.step3.void-return.json<br>TC-023408 → TD-TC-023408.step1.purchase.json, TD-TC-023408.step2.reversal.json, TD-TC-023408.step3.reversal.json<br>TC-023410 → TD-TC-023410.step1.purchase.json, TD-TC-023410.step2.reversal.json, TD-TC-023410.step3.reversal.json<br>TC-023412 → TD-TC-023412.step1.purchase.json, TD-TC-023412.step2.reversal.json, TD-TC-023412.step3.reversal.json<br>TC-023414 → TD-TC-023414.step1.purchase.json, TD-TC-023414.step2.reversal.json, TD-TC-023414.step3.reversal.json<br>TC-023416 → TD-TC-023416.step1.purchase.json, TD-TC-023416.step2.reversal.json, TD-TC-023416.step3.reversal.json<br>TC-023418 → TD-TC-023418.step1.purchase.json, TD-TC-023418.step2.reversal.json, TD-TC-023418.step3.reversal.json<br>TC-023445 → TD-TC-023445.json<br>TC-023447 → TD-TC-023447.json<br>TC-023448 → TD-TC-023448.json<br>TC-023449 → TD-TC-023449.json<br>TC-023450 → TD-TC-023450.json<br>TC-023452 → TD-TC-023452.json<br>TC-023453 → TD-TC-023453.json<br>TC-023454 → TD-TC-023454.json<br>TC-023455 → TD-TC-023455.json<br>TC-023458 → TD-TC-023458.json<br>TC-023459 → TD-TC-023459.json<br>TC-023460 → TD-TC-023460.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-022994.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022995** (BR26_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-022995.step1.purchase.json`, `TD-TC-022995.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-022995.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560848184980475`**<br>• **Card Discretionary Block Data** = **`32012018150274101010`**<br>• **Encrypted PIN Block Data** = **`13A5E960F39DE65ECAE155D443C0EE31A7B3`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`229951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022995.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560848184980475`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`229951`**<br>• **Approval Number** = **`ZXLNGT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-022995.step1.purchase.json line 10](<../../../../30_11_11_full_run/nyce_debit/test_data/TD-TC-022995.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-023447 → TD-TC-023447.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023447** (BR26_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-023447.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Encrypted PIN Block Data** = **`22FDA26D2C8CA5200017452F01F7970FC99B`**<br>• **Sequence Number** = **`234471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-023447.json line 15](<../../../../30_11_11_full_run/nyce_debit/test_data/TD-TC-023447.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**295 TCs** (Main)<br>TC-022993 → TD-TC-022993.json<br>TC-022999 → TD-TC-022999.json<br>TC-023000 → TD-TC-023000.step1.purchase.json, TD-TC-023000.step2.reversal.json<br>TC-023001 → TD-TC-023001.step1.purchase.json, TD-TC-023001.step2.timeout-reversal.json<br>TC-023004 → TD-TC-023004.step1.purchase.json, TD-TC-023004.step2.timeout-reversal.json<br>TC-023005 → TD-TC-023005.step1.purchase.json, TD-TC-023005.step2.timeout-reversal.json<br>TC-023006 → TD-TC-023006.step1.purchase.json, TD-TC-023006.step2.timeout-reversal.json, TD-TC-023006.step3.timeout-reversal.json, TD-TC-023006.step4.timeout-reversal.json<br>TC-023007 → TD-TC-023007.step1.purchase.json, TD-TC-023007.step2.reversal.json, TD-TC-023007.step3.totals.json<br>TC-023008 → TD-TC-023008.step1.purchase.json, TD-TC-023008.step2.totals.json<br>TC-023009 → TD-TC-023009.json<br>TC-023011 → TD-TC-023011.json<br>TC-023017 → TD-TC-023017.json<br>TC-023018 → TD-TC-023018.step1.purchase.json, TD-TC-023018.step2.reversal.json<br>TC-023019 → TD-TC-023019.step1.purchase.json, TD-TC-023019.step2.timeout-reversal.json<br>TC-023022 → TD-TC-023022.step1.purchase.json, TD-TC-023022.step2.timeout-reversal.json<br>TC-023023 → TD-TC-023023.step1.purchase.json, TD-TC-023023.step2.timeout-reversal.json<br>TC-023024 → TD-TC-023024.step1.purchase.json, TD-TC-023024.step2.timeout-reversal.json, TD-TC-023024.step3.timeout-reversal.json, TD-TC-023024.step4.timeout-reversal.json<br>TC-023025 → TD-TC-023025.step1.purchase.json, TD-TC-023025.step2.reversal.json, TD-TC-023025.step3.totals.json<br>TC-023026 → TD-TC-023026.step1.purchase.json, TD-TC-023026.step2.totals.json<br>TC-023027 → TD-TC-023027.json<br>TC-023029 → TD-TC-023029.json<br>TC-023035 → TD-TC-023035.json<br>TC-023036 → TD-TC-023036.step1.purchase.json, TD-TC-023036.step2.reversal.json<br>TC-023037 → TD-TC-023037.step1.purchase.json, TD-TC-023037.step2.timeout-reversal.json<br>TC-023040 → TD-TC-023040.step1.purchase.json, TD-TC-023040.step2.timeout-reversal.json<br>TC-023041 → TD-TC-023041.step1.purchase.json, TD-TC-023041.step2.timeout-reversal.json<br>TC-023042 → TD-TC-023042.step1.purchase.json, TD-TC-023042.step2.timeout-reversal.json, TD-TC-023042.step3.timeout-reversal.json, TD-TC-023042.step4.timeout-reversal.json<br>TC-023043 → TD-TC-023043.step1.purchase.json, TD-TC-023043.step2.reversal.json, TD-TC-023043.step3.totals.json<br>TC-023044 → TD-TC-023044.step1.purchase.json, TD-TC-023044.step2.totals.json<br>TC-023046 → TD-TC-023046.json<br>TC-023052 → TD-TC-023052.json<br>TC-023053 → TD-TC-023053.step1.purchase.json, TD-TC-023053.step2.reversal.json<br>TC-023054 → TD-TC-023054.step1.purchase.json, TD-TC-023054.step2.timeout-reversal.json<br>TC-023057 → TD-TC-023057.step1.purchase.json, TD-TC-023057.step2.timeout-reversal.json<br>TC-023058 → TD-TC-023058.step1.purchase.json, TD-TC-023058.step2.timeout-reversal.json<br>TC-023059 → TD-TC-023059.step1.purchase.json, TD-TC-023059.step2.timeout-reversal.json, TD-TC-023059.step3.timeout-reversal.json, TD-TC-023059.step4.timeout-reversal.json<br>TC-023060 → TD-TC-023060.step1.purchase.json, TD-TC-023060.step2.reversal.json, TD-TC-023060.step3.totals.json<br>TC-023061 → TD-TC-023061.step1.purchase.json, TD-TC-023061.step2.totals.json<br>TC-023063 → TD-TC-023063.json<br>TC-023069 → TD-TC-023069.json<br>TC-023070 → TD-TC-023070.step1.purchase.json, TD-TC-023070.step2.reversal.json<br>TC-023071 → TD-TC-023071.step1.purchase.json, TD-TC-023071.step2.timeout-reversal.json<br>TC-023074 → TD-TC-023074.step1.purchase.json, TD-TC-023074.step2.timeout-reversal.json<br>TC-023075 → TD-TC-023075.step1.purchase.json, TD-TC-023075.step2.timeout-reversal.json<br>TC-023076 → TD-TC-023076.step1.purchase.json, TD-TC-023076.step2.timeout-reversal.json, TD-TC-023076.step3.timeout-reversal.json, TD-TC-023076.step4.timeout-reversal.json<br>TC-023077 → TD-TC-023077.step1.purchase.json, TD-TC-023077.step2.reversal.json, TD-TC-023077.step3.totals.json<br>TC-023078 → TD-TC-023078.step1.purchase.json, TD-TC-023078.step2.totals.json<br>TC-023080 → TD-TC-023080.json<br>TC-023086 → TD-TC-023086.json<br>TC-023087 → TD-TC-023087.step1.purchase.json, TD-TC-023087.step2.reversal.json<br>TC-023088 → TD-TC-023088.step1.purchase.json, TD-TC-023088.step2.timeout-reversal.json<br>TC-023091 → TD-TC-023091.step1.purchase.json, TD-TC-023091.step2.timeout-reversal.json<br>TC-023092 → TD-TC-023092.step1.purchase.json, TD-TC-023092.step2.timeout-reversal.json<br>TC-023093 → TD-TC-023093.step1.purchase.json, TD-TC-023093.step2.timeout-reversal.json, TD-TC-023093.step3.timeout-reversal.json, TD-TC-023093.step4.timeout-reversal.json<br>TC-023094 → TD-TC-023094.step1.purchase.json, TD-TC-023094.step2.reversal.json, TD-TC-023094.step3.totals.json<br>TC-023095 → TD-TC-023095.step1.purchase.json, TD-TC-023095.step2.totals.json<br>TC-023097 → TD-TC-023097.step1.auth-only.json, TD-TC-023097.step2.cancellation.json<br>TC-023098 → TD-TC-023098.step1.auth-only.json, TD-TC-023098.step2.completion.json<br>TC-023099 → TD-TC-023099.json<br>TC-023100 → TD-TC-023100.json<br>TC-023101 → TD-TC-023101.json<br>TC-023102 → TD-TC-023102.json<br>TC-023103 → TD-TC-023103.json<br>TC-023104 → TD-TC-023104.json<br>TC-023105 → TD-TC-023105.json<br>TC-023106 → TD-TC-023106.json<br>TC-023107 → TD-TC-023107.json<br>TC-023108 → TD-TC-023108.json<br>TC-023109 → TD-TC-023109.json<br>TC-023110 → TD-TC-023110.json<br>TC-023111 → TD-TC-023111.json<br>TC-023112 → TD-TC-023112.json<br>TC-023113 → TD-TC-023113.json<br>TC-023118 → TD-TC-023118.json<br>TC-023119 → TD-TC-023119.step1.auth-only.json, TD-TC-023119.step2.cancellation.json<br>TC-023120 → TD-TC-023120.step1.auth-only.json, TD-TC-023120.step2.completion.json<br>TC-023121 → TD-TC-023121.step1.auth-only.json, TD-TC-023121.step2.completion.json, TD-TC-023121.step3.reversal.json<br>TC-023122 → TD-TC-023122.step1.auth-only.json, TD-TC-023122.step2.completion.json, TD-TC-023122.step3.timeout-reversal.json<br>TC-023123 → TD-TC-023123.step1.auth-only.json, TD-TC-023123.step2.completion.json<br>TC-023124 → TD-TC-023124.step1.auth-only.json, TD-TC-023124.step2.completion.json<br>TC-023125 → TD-TC-023125.step1.auth-only.json, TD-TC-023125.step2.completion.json<br>TC-023126 → TD-TC-023126.step1.auth-only.json, TD-TC-023126.step2.completion.json<br>TC-023128 → TD-TC-023128.step1.auth-only.json, TD-TC-023128.step2.cancellation.json, TD-TC-023128.step3.totals.json<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json<br>TC-023130 → TD-TC-023130.step1.auth-only.json, TD-TC-023130.step2.totals.json<br>TC-023131 → TD-TC-023131.json<br>TC-023132 → TD-TC-023132.json<br>TC-023133 → TD-TC-023133.json<br>TC-023134 → TD-TC-023134.json<br>TC-023136 → TD-TC-023136.json<br>TC-023137 → TD-TC-023137.json<br>TC-023139 → TD-TC-023139.json<br>TC-023140 → TD-TC-023140.json<br>TC-023141 → TD-TC-023141.json<br>TC-023143 → TD-TC-023143.json<br>TC-023144 → TD-TC-023144.json<br>TC-023145 → TD-TC-023145.json<br>TC-023146 → TD-TC-023146.json<br>TC-023147 → TD-TC-023147.json<br>TC-023148 → TD-TC-023148.json<br>TC-023149 → TD-TC-023149.json<br>TC-023150 → TD-TC-023150.json<br>TC-023151 → TD-TC-023151.json<br>TC-023152 → TD-TC-023152.json<br>TC-023153 → TD-TC-023153.json<br>TC-023154 → TD-TC-023154.json<br>TC-023155 → TD-TC-023155.json<br>TC-023156 → TD-TC-023156.json<br>TC-023157 → TD-TC-023157.json<br>TC-023158 → TD-TC-023158.json<br>TC-023163 → TD-TC-023163.json<br>TC-023164 → TD-TC-023164.json<br>TC-023165 → TD-TC-023165.step1.auth-only.json, TD-TC-023165.step2.cancellation.json<br>TC-023166 → TD-TC-023166.step1.auth-only.json, TD-TC-023166.step2.completion.json<br>TC-023167 → TD-TC-023167.step1.auth-only.json, TD-TC-023167.step2.completion.json, TD-TC-023167.step3.reversal.json<br>TC-023168 → TD-TC-023168.step1.auth-only.json, TD-TC-023168.step2.completion.json, TD-TC-023168.step3.timeout-reversal.json<br>TC-023169 → TD-TC-023169.step1.auth-only.json, TD-TC-023169.step2.completion.json<br>TC-023170 → TD-TC-023170.step1.auth-only.json, TD-TC-023170.step2.completion.json<br>TC-023171 → TD-TC-023171.step1.auth-only.json, TD-TC-023171.step2.completion.json<br>TC-023172 → TD-TC-023172.step1.auth-only.json, TD-TC-023172.step2.completion.json<br>TC-023174 → TD-TC-023174.step1.auth-only.json, TD-TC-023174.step2.cancellation.json, TD-TC-023174.step3.totals.json<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023176 → TD-TC-023176.step1.auth-only.json, TD-TC-023176.step2.totals.json<br>TC-023177 → TD-TC-023177.json<br>TC-023178 → TD-TC-023178.json<br>TC-023180 → TD-TC-023180.json<br>TC-023181 → TD-TC-023181.json<br>TC-023183 → TD-TC-023183.json<br>TC-023184 → TD-TC-023184.json<br>TC-023186 → TD-TC-023186.json<br>TC-023187 → TD-TC-023187.json<br>TC-023188 → TD-TC-023188.json<br>TC-023189 → TD-TC-023189.json<br>TC-023190 → TD-TC-023190.json<br>TC-023192 → TD-TC-023192.json<br>TC-023193 → TD-TC-023193.json<br>TC-023194 → TD-TC-023194.json<br>TC-023195 → TD-TC-023195.json<br>TC-023202 → TD-TC-023202.json<br>TC-023203 → TD-TC-023203.step1.auth-only.json, TD-TC-023203.step2.cancellation.json<br>TC-023204 → TD-TC-023204.step1.auth-only.json, TD-TC-023204.step2.completion.json<br>TC-023205 → TD-TC-023205.step1.auth-only.json, TD-TC-023205.step2.completion.json, TD-TC-023205.step3.reversal.json<br>TC-023206 → TD-TC-023206.step1.auth-only.json, TD-TC-023206.step2.completion.json, TD-TC-023206.step3.timeout-reversal.json<br>TC-023207 → TD-TC-023207.step1.auth-only.json, TD-TC-023207.step2.completion.json<br>TC-023208 → TD-TC-023208.step1.auth-only.json, TD-TC-023208.step2.completion.json<br>TC-023210 → TD-TC-023210.step1.auth-only.json, TD-TC-023210.step2.cancellation.json, TD-TC-023210.step3.totals.json<br>TC-023211 → TD-TC-023211.step1.auth-only.json, TD-TC-023211.step2.completion.json, TD-TC-023211.step3.totals.json<br>TC-023212 → TD-TC-023212.step1.auth-only.json, TD-TC-023212.step2.totals.json<br>TC-023215 → TD-TC-023215.json<br>TC-023216 → TD-TC-023216.json<br>TC-023219 → TD-TC-023219.json<br>TC-023221 → TD-TC-023221.json<br>TC-023222 → TD-TC-023222.json<br>TC-023223 → TD-TC-023223.json<br>TC-023224 → TD-TC-023224.json<br>TC-023225 → TD-TC-023225.json<br>TC-023227 → TD-TC-023227.json<br>TC-023228 → TD-TC-023228.json<br>TC-023229 → TD-TC-023229.json<br>TC-023230 → TD-TC-023230.json<br>TC-023237 → TD-TC-023237.json<br>TC-023238 → TD-TC-023238.step1.auth-only.json, TD-TC-023238.step2.cancellation.json<br>TC-023239 → TD-TC-023239.step1.auth-only.json, TD-TC-023239.step2.completion.json<br>TC-023240 → TD-TC-023240.step1.auth-only.json, TD-TC-023240.step2.completion.json, TD-TC-023240.step3.reversal.json<br>TC-023241 → TD-TC-023241.step1.auth-only.json, TD-TC-023241.step2.completion.json, TD-TC-023241.step3.timeout-reversal.json<br>TC-023242 → TD-TC-023242.step1.auth-only.json, TD-TC-023242.step2.completion.json<br>TC-023243 → TD-TC-023243.step1.auth-only.json, TD-TC-023243.step2.completion.json<br>TC-023245 → TD-TC-023245.step1.auth-only.json, TD-TC-023245.step2.cancellation.json, TD-TC-023245.step3.totals.json<br>TC-023246 → TD-TC-023246.step1.auth-only.json, TD-TC-023246.step2.completion.json, TD-TC-023246.step3.totals.json<br>TC-023247 → TD-TC-023247.step1.auth-only.json, TD-TC-023247.step2.totals.json<br>TC-023250 → TD-TC-023250.json<br>TC-023251 → TD-TC-023251.json<br>TC-023254 → TD-TC-023254.json<br>TC-023256 → TD-TC-023256.json<br>TC-023257 → TD-TC-023257.json<br>TC-023258 → TD-TC-023258.json<br>TC-023259 → TD-TC-023259.json<br>TC-023260 → TD-TC-023260.json<br>TC-023262 → TD-TC-023262.json<br>TC-023263 → TD-TC-023263.json<br>TC-023264 → TD-TC-023264.json<br>TC-023265 → TD-TC-023265.json<br>TC-023272 → TD-TC-023272.json<br>TC-023273 → TD-TC-023273.step1.auth-only.json, TD-TC-023273.step2.cancellation.json<br>TC-023274 → TD-TC-023274.step1.auth-only.json, TD-TC-023274.step2.completion.json<br>TC-023275 → TD-TC-023275.step1.auth-only.json, TD-TC-023275.step2.completion.json, TD-TC-023275.step3.reversal.json<br>TC-023276 → TD-TC-023276.step1.auth-only.json, TD-TC-023276.step2.completion.json, TD-TC-023276.step3.timeout-reversal.json<br>TC-023277 → TD-TC-023277.step1.auth-only.json, TD-TC-023277.step2.completion.json<br>TC-023278 → TD-TC-023278.step1.auth-only.json, TD-TC-023278.step2.completion.json<br>TC-023280 → TD-TC-023280.step1.auth-only.json, TD-TC-023280.step2.cancellation.json, TD-TC-023280.step3.totals.json<br>TC-023281 → TD-TC-023281.step1.auth-only.json, TD-TC-023281.step2.completion.json, TD-TC-023281.step3.totals.json<br>TC-023282 → TD-TC-023282.step1.auth-only.json, TD-TC-023282.step2.totals.json<br>TC-023285 → TD-TC-023285.json<br>TC-023286 → TD-TC-023286.json<br>TC-023289 → TD-TC-023289.json<br>TC-023291 → TD-TC-023291.json<br>TC-023292 → TD-TC-023292.json<br>TC-023293 → TD-TC-023293.json<br>TC-023294 → TD-TC-023294.json<br>TC-023295 → TD-TC-023295.json<br>TC-023297 → TD-TC-023297.json<br>TC-023298 → TD-TC-023298.json<br>TC-023299 → TD-TC-023299.json<br>TC-023300 → TD-TC-023300.json<br>TC-023307 → TD-TC-023307.json<br>TC-023308 → TD-TC-023308.step1.auth-only.json, TD-TC-023308.step2.cancellation.json<br>TC-023309 → TD-TC-023309.step1.auth-only.json, TD-TC-023309.step2.completion.json<br>TC-023310 → TD-TC-023310.step1.auth-only.json, TD-TC-023310.step2.completion.json, TD-TC-023310.step3.reversal.json<br>TC-023311 → TD-TC-023311.step1.auth-only.json, TD-TC-023311.step2.completion.json, TD-TC-023311.step3.timeout-reversal.json<br>TC-023312 → TD-TC-023312.step1.auth-only.json, TD-TC-023312.step2.completion.json<br>TC-023313 → TD-TC-023313.step1.auth-only.json, TD-TC-023313.step2.completion.json<br>TC-023315 → TD-TC-023315.step1.auth-only.json, TD-TC-023315.step2.cancellation.json, TD-TC-023315.step3.totals.json<br>TC-023316 → TD-TC-023316.step1.auth-only.json, TD-TC-023316.step2.completion.json, TD-TC-023316.step3.totals.json<br>TC-023317 → TD-TC-023317.step1.auth-only.json, TD-TC-023317.step2.totals.json<br>TC-023320 → TD-TC-023320.json<br>TC-023321 → TD-TC-023321.json<br>TC-023324 → TD-TC-023324.step1.return.json, TD-TC-023324.step2.void-return.json<br>TC-023325 → TD-TC-023325.json<br>TC-023328 → TD-TC-023328.step1.return.json, TD-TC-023328.step2.void-return.json<br>TC-023330 → TD-TC-023330.step1.return.json, TD-TC-023330.step2.void-return.json, TD-TC-023330.step3.totals.json<br>TC-023331 → TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json<br>TC-023332 → TD-TC-023332.json<br>TC-023334 → TD-TC-023334.json<br>TC-023337 → TD-TC-023337.step1.return.json, TD-TC-023337.step2.void-return.json<br>TC-023339 → TD-TC-023339.step1.return.json, TD-TC-023339.step2.void-return.json, TD-TC-023339.step3.totals.json<br>TC-023340 → TD-TC-023340.step1.return.json, TD-TC-023340.step2.totals.json<br>TC-023341 → TD-TC-023341.json<br>TC-023343 → TD-TC-023343.json<br>TC-023346 → TD-TC-023346.step1.return.json, TD-TC-023346.step2.void-return.json<br>TC-023348 → TD-TC-023348.step1.return.json, TD-TC-023348.step2.void-return.json, TD-TC-023348.step3.totals.json<br>TC-023349 → TD-TC-023349.step1.return.json, TD-TC-023349.step2.totals.json<br>TC-023351 → TD-TC-023351.json<br>TC-023354 → TD-TC-023354.step1.return.json, TD-TC-023354.step2.void-return.json<br>TC-023356 → TD-TC-023356.step1.return.json, TD-TC-023356.step2.void-return.json, TD-TC-023356.step3.totals.json<br>TC-023357 → TD-TC-023357.step1.return.json, TD-TC-023357.step2.totals.json<br>TC-023359 → TD-TC-023359.json<br>TC-023362 → TD-TC-023362.step1.return.json, TD-TC-023362.step2.void-return.json<br>TC-023364 → TD-TC-023364.step1.return.json, TD-TC-023364.step2.void-return.json, TD-TC-023364.step3.totals.json<br>TC-023365 → TD-TC-023365.step1.return.json, TD-TC-023365.step2.totals.json<br>TC-023367 → TD-TC-023367.json<br>TC-023370 → TD-TC-023370.step1.return.json, TD-TC-023370.step2.void-return.json<br>TC-023372 → TD-TC-023372.step1.return.json, TD-TC-023372.step2.void-return.json, TD-TC-023372.step3.totals.json<br>TC-023373 → TD-TC-023373.step1.return.json, TD-TC-023373.step2.totals.json<br>TC-023375 → TD-TC-023375.json<br>TC-023376 → TD-TC-023376.step1.balance-inquiry.json, TD-TC-023376.step2.totals.json<br>TC-023377 → TD-TC-023377.json<br>TC-023379 → TD-TC-023379.json<br>TC-023380 → TD-TC-023380.step1.balance-inquiry.json, TD-TC-023380.step2.totals.json<br>TC-023381 → TD-TC-023381.json<br>TC-023383 → TD-TC-023383.json<br>TC-023384 → TD-TC-023384.step1.balance-inquiry.json, TD-TC-023384.step2.totals.json<br>TC-023386 → TD-TC-023386.json<br>TC-023387 → TD-TC-023387.step1.balance-inquiry.json, TD-TC-023387.step2.totals.json<br>TC-023389 → TD-TC-023389.json<br>TC-023390 → TD-TC-023390.step1.balance-inquiry.json, TD-TC-023390.step2.totals.json<br>TC-023392 → TD-TC-023392.json<br>TC-023393 → TD-TC-023393.step1.balance-inquiry.json, TD-TC-023393.step2.totals.json<br>TC-023395 → TD-TC-023395.json<br>TC-023396 → TD-TC-023396.json<br>TC-023397 → TD-TC-023397.json<br>TC-023398 → TD-TC-023398.json<br>TC-023399 → TD-TC-023399.json<br>TC-023400 → TD-TC-023400.json<br>TC-023401 → TD-TC-023401.json<br>TC-023402 → TD-TC-023402.json<br>TC-023403 → TD-TC-023403.json<br>TC-023404 → TD-TC-023404.json<br>TC-023405 → TD-TC-023405.json<br>TC-023406 → TD-TC-023406.json<br>TC-023407 → TD-TC-023407.json<br>TC-023409 → TD-TC-023409.json<br>TC-023411 → TD-TC-023411.json<br>TC-023413 → TD-TC-023413.json<br>TC-023415 → TD-TC-023415.json<br>TC-023417 → TD-TC-023417.json<br>TC-023419 → TD-TC-023419.json<br>TC-023420 → TD-TC-023420.json<br>TC-023422 → TD-TC-023422.json<br>TC-023423 → TD-TC-023423.json<br>TC-023425 → TD-TC-023425.json<br>TC-023427 → TD-TC-023427.json<br>TC-023429 → TD-TC-023429.json<br>TC-023431 → TD-TC-023431.json<br>TC-023433 → TD-TC-023433.json<br>TC-023434 → TD-TC-023434.json<br>TC-023435 → TD-TC-023435.json<br>TC-023436 → TD-TC-023436.json<br>TC-023437 → TD-TC-023437.json<br>TC-023438 → TD-TC-023438.json<br>TC-023439 → TD-TC-023439.json<br>TC-023440 → TD-TC-023440.json<br>TC-023441 → TD-TC-023441.json<br>TC-023442 → TD-TC-023442.json<br>TC-023443 → TD-TC-023443.json<br>TC-023444 → TD-TC-023444.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-022992.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022993** (BR26_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022993.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533482214755741`**<br>• **Card Discretionary Block Data** = **`27012011651507494210`**<br>• **Encrypted PIN Block Data** = **`77C2D059DF239A960318C62637048EC75869`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`229931`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-022993.json line 10](<../../../../30_11_11_full_run/nyce_debit/test_data/TD-TC-022993.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-023008 → TD-TC-023008.step1.purchase.json, TD-TC-023008.step2.totals.json<br>TC-023026 → TD-TC-023026.step1.purchase.json, TD-TC-023026.step2.totals.json<br>TC-023044 → TD-TC-023044.step1.purchase.json, TD-TC-023044.step2.totals.json<br>TC-023061 → TD-TC-023061.step1.purchase.json, TD-TC-023061.step2.totals.json<br>TC-023078 → TD-TC-023078.step1.purchase.json, TD-TC-023078.step2.totals.json<br>TC-023095 → TD-TC-023095.step1.purchase.json, TD-TC-023095.step2.totals.json<br>TC-023129 → TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completion.json, TD-TC-023129.step3.totals.json<br>TC-023130 → TD-TC-023130.step1.auth-only.json, TD-TC-023130.step2.totals.json<br>TC-023175 → TD-TC-023175.step1.auth-only.json, TD-TC-023175.step2.completion.json, TD-TC-023175.step3.totals.json<br>TC-023176 → TD-TC-023176.step1.auth-only.json, TD-TC-023176.step2.totals.json<br>TC-023211 → TD-TC-023211.step1.auth-only.json, TD-TC-023211.step2.completion.json, TD-TC-023211.step3.totals.json<br>TC-023212 → TD-TC-023212.step1.auth-only.json, TD-TC-023212.step2.totals.json<br>TC-023246 → TD-TC-023246.step1.auth-only.json, TD-TC-023246.step2.completion.json, TD-TC-023246.step3.totals.json<br>TC-023247 → TD-TC-023247.step1.auth-only.json, TD-TC-023247.step2.totals.json<br>TC-023281 → TD-TC-023281.step1.auth-only.json, TD-TC-023281.step2.completion.json, TD-TC-023281.step3.totals.json<br>TC-023282 → TD-TC-023282.step1.auth-only.json, TD-TC-023282.step2.totals.json<br>TC-023316 → TD-TC-023316.step1.auth-only.json, TD-TC-023316.step2.completion.json, TD-TC-023316.step3.totals.json<br>TC-023317 → TD-TC-023317.step1.auth-only.json, TD-TC-023317.step2.totals.json<br>TC-023330 → TD-TC-023330.step1.return.json, TD-TC-023330.step2.void-return.json, TD-TC-023330.step3.totals.json<br>TC-023331 → TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json<br>TC-023339 → TD-TC-023339.step1.return.json, TD-TC-023339.step2.void-return.json, TD-TC-023339.step3.totals.json<br>TC-023340 → TD-TC-023340.step1.return.json, TD-TC-023340.step2.totals.json<br>TC-023348 → TD-TC-023348.step1.return.json, TD-TC-023348.step2.void-return.json, TD-TC-023348.step3.totals.json<br>TC-023349 → TD-TC-023349.step1.return.json, TD-TC-023349.step2.totals.json<br>TC-023356 → TD-TC-023356.step1.return.json, TD-TC-023356.step2.void-return.json, TD-TC-023356.step3.totals.json<br>TC-023357 → TD-TC-023357.step1.return.json, TD-TC-023357.step2.totals.json<br>TC-023364 → TD-TC-023364.step1.return.json, TD-TC-023364.step2.void-return.json, TD-TC-023364.step3.totals.json<br>TC-023365 → TD-TC-023365.step1.return.json, TD-TC-023365.step2.totals.json<br>TC-023372 → TD-TC-023372.step1.return.json, TD-TC-023372.step2.void-return.json, TD-TC-023372.step3.totals.json<br>TC-023373 → TD-TC-023373.step1.return.json, TD-TC-023373.step2.totals.json<br>TC-023376 → TD-TC-023376.step1.balance-inquiry.json, TD-TC-023376.step2.totals.json<br>TC-023380 → TD-TC-023380.step1.balance-inquiry.json, TD-TC-023380.step2.totals.json<br>TC-023384 → TD-TC-023384.step1.balance-inquiry.json, TD-TC-023384.step2.totals.json<br>TC-023387 → TD-TC-023387.step1.balance-inquiry.json, TD-TC-023387.step2.totals.json<br>TC-023390 → TD-TC-023390.step1.balance-inquiry.json, TD-TC-023390.step2.totals.json<br>TC-023393 → TD-TC-023393.step1.balance-inquiry.json, TD-TC-023393.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023008** (BR26_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-023008.step1.purchase.json`, `TD-TC-023008.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-023008.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533501001511544`**<br>• **Card Discretionary Block Data** = **`31042018556782228110`**<br>• **Encrypted PIN Block Data** = **`243168DFA9E239FABEBEC989B5F6D156826E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`230081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023008.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`CUM66LPJ`**<br>• **Software Version** = **`KAOIP23H`**<br>• **Firmware Version** = **`7GJ2GDM1`**<br>• **Sequence Number** = **`230082`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-023008.step2.totals.json line 20](<../../../../30_11_11_full_run/nyce_debit/test_data/TD-TC-023008.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**145 TCs** (Main)<br>TC-023000 → TD-TC-023000.step1.purchase.json, TD-TC-023000.step2.reversal.json<br>TC-023001 → TD-TC-023001.step1.purchase.json, TD-TC-023001.step2.timeout-reversal.json<br>TC-023002 → TD-TC-023002.step1.purchase.json, TD-TC-023002.step2.timeout-reversal.json, TD-TC-023002.step3.timeout-reversal.json<br>TC-023004 → TD-TC-023004.step1.purchase.json, TD-TC-023004.step2.timeout-reversal.json<br>TC-023005 → TD-TC-023005.step1.purchase.json, TD-TC-023005.step2.timeout-reversal.json<br>TC-023006 → TD-TC-023006.step1.purchase.json, TD-TC-023006.step2.timeout-reversal.json, TD-TC-023006.step3.timeout-reversal.json, TD-TC-023006.step4.timeout-reversal.json<br>TC-023007 → TD-TC-023007.step1.purchase.json, TD-TC-023007.step2.reversal.json, TD-TC-023007.step3.totals.json<br>TC-023018 → TD-TC-023018.step1.purchase.json, TD-TC-023018.step2.reversal.json<br>TC-023019 → TD-TC-023019.step1.purchase.json, TD-TC-023019.step2.timeout-reversal.json<br>TC-023020 → TD-TC-023020.step1.purchase.json, TD-TC-023020.step2.timeout-reversal.json, TD-TC-023020.step3.timeout-reversal.json<br>TC-023022 → TD-TC-023022.step1.purchase.json, TD-TC-023022.step2.timeout-reversal.json<br>TC-023023 → TD-TC-023023.step1.purchase.json, TD-TC-023023.step2.timeout-reversal.json<br>TC-023024 → TD-TC-023024.step1.purchase.json, TD-TC-023024.step2.timeout-reversal.json, TD-TC-023024.step3.timeout-reversal.json, TD-TC-023024.step4.timeout-reversal.json<br>TC-023025 → TD-TC-023025.step1.purchase.json, TD-TC-023025.step2.reversal.json, TD-TC-023025.step3.totals.json<br>TC-023036 → TD-TC-023036.step1.purchase.json, TD-TC-023036.step2.reversal.json<br>TC-023037 → TD-TC-023037.step1.purchase.json, TD-TC-023037.step2.timeout-reversal.json<br>TC-023038 → TD-TC-023038.step1.purchase.json, TD-TC-023038.step2.timeout-reversal.json, TD-TC-023038.step3.timeout-reversal.json<br>TC-023040 → TD-TC-023040.step1.purchase.json, TD-TC-023040.step2.timeout-reversal.json<br>TC-023041 → TD-TC-023041.step1.purchase.json, TD-TC-023041.step2.timeout-reversal.json<br>TC-023042 → TD-TC-023042.step1.purchase.json, TD-TC-023042.step2.timeout-reversal.json, TD-TC-023042.step3.timeout-reversal.json, TD-TC-023042.step4.timeout-reversal.json<br>TC-023043 → TD-TC-023043.step1.purchase.json, TD-TC-023043.step2.reversal.json, TD-TC-023043.step3.totals.json<br>TC-023053 → TD-TC-023053.step1.purchase.json, TD-TC-023053.step2.reversal.json<br>TC-023054 → TD-TC-023054.step1.purchase.json, TD-TC-023054.step2.timeout-reversal.json<br>TC-023055 → TD-TC-023055.step1.purchase.json, TD-TC-023055.step2.timeout-reversal.json, TD-TC-023055.step3.timeout-reversal.json<br>TC-023057 → TD-TC-023057.step1.purchase.json, TD-TC-023057.step2.timeout-reversal.json<br>TC-023058 → TD-TC-023058.step1.purchase.json, TD-TC-023058.step2.timeout-reversal.json<br>TC-023059 → TD-TC-023059.step1.purchase.json, TD-TC-023059.step2.timeout-reversal.json, TD-TC-023059.step3.timeout-reversal.json, TD-TC-023059.step4.timeout-reversal.json<br>TC-023060 → TD-TC-023060.step1.purchase.json, TD-TC-023060.step2.reversal.json, TD-TC-023060.step3.totals.json<br>TC-023070 → TD-TC-023070.step1.purchase.json, TD-TC-023070.step2.reversal.json<br>TC-023071 → TD-TC-023071.step1.purchase.json, TD-TC-023071.step2.timeout-reversal.json<br>TC-023072 → TD-TC-023072.step1.purchase.json, TD-TC-023072.step2.timeout-reversal.json, TD-TC-023072.step3.timeout-reversal.json<br>TC-023074 → TD-TC-023074.step1.purchase.json, TD-TC-023074.step2.timeout-reversal.json<br>TC-023075 → TD-TC-023075.step1.purchase.json, TD-TC-023075.step2.timeout-reversal.json<br>TC-023076 → TD-TC-023076.step1.purchase.json, TD-TC-023076.step2.timeout-reversal.json, TD-TC-023076.step3.timeout-reversal.json, TD-TC-023076.step4.timeout-reversal.json<br>TC-023077 → TD-TC-023077.step1.purchase.json, TD-TC-023077.step2.reversal.json, TD-TC-023077.step3.totals.json<br>TC-023087 → TD-TC-023087.step1.purchase.json, TD-TC-023087.step2.reversal.json<br>TC-023088 → TD-TC-023088.step1.purchase.json, TD-TC-023088.step2.timeout-reversal.json<br>TC-023089 → TD-TC-023089.step1.purchase.json, TD-TC-023089.step2.timeout-reversal.json, TD-TC-023089.step3.timeout-reversal.json<br>TC-023091 → TD-TC-023091.step1.purchase.json, TD-TC-023091.step2.timeout-reversal.json<br>TC-023092 → TD-TC-023092.step1.purchase.json, TD-TC-023092.step2.timeout-reversal.json<br>TC-023093 → TD-TC-023093.step1.purchase.json, TD-TC-023093.step2.timeout-reversal.json, TD-TC-023093.step3.timeout-reversal.json, TD-TC-023093.step4.timeout-reversal.json<br>TC-023094 → TD-TC-023094.step1.purchase.json, TD-TC-023094.step2.reversal.json, TD-TC-023094.step3.totals.json<br>TC-023097 → TD-TC-023097.step1.auth-only.json, TD-TC-023097.step2.cancellation.json<br>TC-023119 → TD-TC-023119.step1.auth-only.json, TD-TC-023119.step2.cancellation.json<br>TC-023121 → TD-TC-023121.step1.auth-only.json, TD-TC-023121.step2.completion.json, TD-TC-023121.step3.reversal.json<br>TC-023122 → TD-TC-023122.step1.auth-only.json, TD-TC-023122.step2.completion.json, TD-TC-023122.step3.timeout-reversal.json<br>TC-023127 → TD-TC-023127.step1.auth-only.json, TD-TC-023127.step2.cancellation.json, TD-TC-023127.step3.cancellation.json<br>TC-023128 → TD-TC-023128.step1.auth-only.json, TD-TC-023128.step2.cancellation.json, TD-TC-023128.step3.totals.json<br>TC-023143 → TD-TC-023143.json<br>TC-023165 → TD-TC-023165.step1.auth-only.json, TD-TC-023165.step2.cancellation.json<br>TC-023167 → TD-TC-023167.step1.auth-only.json, TD-TC-023167.step2.completion.json, TD-TC-023167.step3.reversal.json<br>TC-023168 → TD-TC-023168.step1.auth-only.json, TD-TC-023168.step2.completion.json, TD-TC-023168.step3.timeout-reversal.json<br>TC-023173 → TD-TC-023173.step1.auth-only.json, TD-TC-023173.step2.cancellation.json, TD-TC-023173.step3.cancellation.json<br>TC-023174 → TD-TC-023174.step1.auth-only.json, TD-TC-023174.step2.cancellation.json, TD-TC-023174.step3.totals.json<br>TC-023203 → TD-TC-023203.step1.auth-only.json, TD-TC-023203.step2.cancellation.json<br>TC-023205 → TD-TC-023205.step1.auth-only.json, TD-TC-023205.step2.completion.json, TD-TC-023205.step3.reversal.json<br>TC-023206 → TD-TC-023206.step1.auth-only.json, TD-TC-023206.step2.completion.json, TD-TC-023206.step3.timeout-reversal.json<br>TC-023209 → TD-TC-023209.step1.auth-only.json, TD-TC-023209.step2.cancellation.json, TD-TC-023209.step3.cancellation.json<br>TC-023210 → TD-TC-023210.step1.auth-only.json, TD-TC-023210.step2.cancellation.json, TD-TC-023210.step3.totals.json<br>TC-023238 → TD-TC-023238.step1.auth-only.json, TD-TC-023238.step2.cancellation.json<br>TC-023240 → TD-TC-023240.step1.auth-only.json, TD-TC-023240.step2.completion.json, TD-TC-023240.step3.reversal.json<br>TC-023241 → TD-TC-023241.step1.auth-only.json, TD-TC-023241.step2.completion.json, TD-TC-023241.step3.timeout-reversal.json<br>TC-023244 → TD-TC-023244.step1.auth-only.json, TD-TC-023244.step2.cancellation.json, TD-TC-023244.step3.cancellation.json<br>TC-023245 → TD-TC-023245.step1.auth-only.json, TD-TC-023245.step2.cancellation.json, TD-TC-023245.step3.totals.json<br>TC-023273 → TD-TC-023273.step1.auth-only.json, TD-TC-023273.step2.cancellation.json<br>TC-023275 → TD-TC-023275.step1.auth-only.json, TD-TC-023275.step2.completion.json, TD-TC-023275.step3.reversal.json<br>TC-023276 → TD-TC-023276.step1.auth-only.json, TD-TC-023276.step2.completion.json, TD-TC-023276.step3.timeout-reversal.json<br>TC-023279 → TD-TC-023279.step1.auth-only.json, TD-TC-023279.step2.cancellation.json, TD-TC-023279.step3.cancellation.json<br>TC-023280 → TD-TC-023280.step1.auth-only.json, TD-TC-023280.step2.cancellation.json, TD-TC-023280.step3.totals.json<br>TC-023308 → TD-TC-023308.step1.auth-only.json, TD-TC-023308.step2.cancellation.json<br>TC-023310 → TD-TC-023310.step1.auth-only.json, TD-TC-023310.step2.completion.json, TD-TC-023310.step3.reversal.json<br>TC-023311 → TD-TC-023311.step1.auth-only.json, TD-TC-023311.step2.completion.json, TD-TC-023311.step3.timeout-reversal.json<br>TC-023314 → TD-TC-023314.step1.auth-only.json, TD-TC-023314.step2.cancellation.json, TD-TC-023314.step3.cancellation.json<br>TC-023315 → TD-TC-023315.step1.auth-only.json, TD-TC-023315.step2.cancellation.json, TD-TC-023315.step3.totals.json<br>TC-023324 → TD-TC-023324.step1.return.json, TD-TC-023324.step2.void-return.json<br>TC-023325 → TD-TC-023325.json<br>TC-023326 → TD-TC-023326.step1.return.json, TD-TC-023326.step2.void-return.json<br>TC-023327 → TD-TC-023327.step1.return.json, TD-TC-023327.step2.void-return.json<br>TC-023328 → TD-TC-023328.step1.return.json, TD-TC-023328.step2.void-return.json<br>TC-023329 → TD-TC-023329.step1.return.json, TD-TC-023329.step2.void-return.json, TD-TC-023329.step3.void-return.json<br>TC-023330 → TD-TC-023330.step1.return.json, TD-TC-023330.step2.void-return.json, TD-TC-023330.step3.totals.json<br>TC-023331 → TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json<br>TC-023332 → TD-TC-023332.json<br>TC-023334 → TD-TC-023334.json<br>TC-023335 → TD-TC-023335.step1.return.json, TD-TC-023335.step2.void-return.json<br>TC-023336 → TD-TC-023336.step1.return.json, TD-TC-023336.step2.void-return.json<br>TC-023337 → TD-TC-023337.step1.return.json, TD-TC-023337.step2.void-return.json<br>TC-023338 → TD-TC-023338.step1.return.json, TD-TC-023338.step2.void-return.json, TD-TC-023338.step3.void-return.json<br>TC-023339 → TD-TC-023339.step1.return.json, TD-TC-023339.step2.void-return.json, TD-TC-023339.step3.totals.json<br>TC-023340 → TD-TC-023340.step1.return.json, TD-TC-023340.step2.totals.json<br>TC-023341 → TD-TC-023341.json<br>TC-023343 → TD-TC-023343.json<br>TC-023344 → TD-TC-023344.step1.return.json, TD-TC-023344.step2.void-return.json<br>TC-023345 → TD-TC-023345.step1.return.json, TD-TC-023345.step2.void-return.json<br>TC-023346 → TD-TC-023346.step1.return.json, TD-TC-023346.step2.void-return.json<br>TC-023347 → TD-TC-023347.step1.return.json, TD-TC-023347.step2.void-return.json, TD-TC-023347.step3.void-return.json<br>TC-023348 → TD-TC-023348.step1.return.json, TD-TC-023348.step2.void-return.json, TD-TC-023348.step3.totals.json<br>TC-023349 → TD-TC-023349.step1.return.json, TD-TC-023349.step2.totals.json<br>TC-023351 → TD-TC-023351.json<br>TC-023352 → TD-TC-023352.step1.return.json, TD-TC-023352.step2.void-return.json<br>TC-023353 → TD-TC-023353.step1.return.json, TD-TC-023353.step2.void-return.json<br>TC-023354 → TD-TC-023354.step1.return.json, TD-TC-023354.step2.void-return.json<br>TC-023355 → TD-TC-023355.step1.return.json, TD-TC-023355.step2.void-return.json, TD-TC-023355.step3.void-return.json<br>TC-023356 → TD-TC-023356.step1.return.json, TD-TC-023356.step2.void-return.json, TD-TC-023356.step3.totals.json<br>TC-023357 → TD-TC-023357.step1.return.json, TD-TC-023357.step2.totals.json<br>TC-023359 → TD-TC-023359.json<br>TC-023360 → TD-TC-023360.step1.return.json, TD-TC-023360.step2.void-return.json<br>TC-023361 → TD-TC-023361.step1.return.json, TD-TC-023361.step2.void-return.json<br>TC-023362 → TD-TC-023362.step1.return.json, TD-TC-023362.step2.void-return.json<br>TC-023363 → TD-TC-023363.step1.return.json, TD-TC-023363.step2.void-return.json, TD-TC-023363.step3.void-return.json<br>TC-023364 → TD-TC-023364.step1.return.json, TD-TC-023364.step2.void-return.json, TD-TC-023364.step3.totals.json<br>TC-023365 → TD-TC-023365.step1.return.json, TD-TC-023365.step2.totals.json<br>TC-023367 → TD-TC-023367.json<br>TC-023368 → TD-TC-023368.step1.return.json, TD-TC-023368.step2.void-return.json<br>TC-023369 → TD-TC-023369.step1.return.json, TD-TC-023369.step2.void-return.json<br>TC-023370 → TD-TC-023370.step1.return.json, TD-TC-023370.step2.void-return.json<br>TC-023371 → TD-TC-023371.step1.return.json, TD-TC-023371.step2.void-return.json, TD-TC-023371.step3.void-return.json<br>TC-023372 → TD-TC-023372.step1.return.json, TD-TC-023372.step2.void-return.json, TD-TC-023372.step3.totals.json<br>TC-023373 → TD-TC-023373.step1.return.json, TD-TC-023373.step2.totals.json<br>TC-023375 → TD-TC-023375.json<br>TC-023376 → TD-TC-023376.step1.balance-inquiry.json, TD-TC-023376.step2.totals.json<br>TC-023377 → TD-TC-023377.json<br>TC-023379 → TD-TC-023379.json<br>TC-023380 → TD-TC-023380.step1.balance-inquiry.json, TD-TC-023380.step2.totals.json<br>TC-023381 → TD-TC-023381.json<br>TC-023383 → TD-TC-023383.json<br>TC-023384 → TD-TC-023384.step1.balance-inquiry.json, TD-TC-023384.step2.totals.json<br>TC-023386 → TD-TC-023386.json<br>TC-023387 → TD-TC-023387.step1.balance-inquiry.json, TD-TC-023387.step2.totals.json<br>TC-023389 → TD-TC-023389.json<br>TC-023390 → TD-TC-023390.step1.balance-inquiry.json, TD-TC-023390.step2.totals.json<br>TC-023392 → TD-TC-023392.json<br>TC-023393 → TD-TC-023393.step1.balance-inquiry.json, TD-TC-023393.step2.totals.json<br>TC-023408 → TD-TC-023408.step1.purchase.json, TD-TC-023408.step2.reversal.json, TD-TC-023408.step3.reversal.json<br>TC-023410 → TD-TC-023410.step1.purchase.json, TD-TC-023410.step2.reversal.json, TD-TC-023410.step3.reversal.json<br>TC-023412 → TD-TC-023412.step1.purchase.json, TD-TC-023412.step2.reversal.json, TD-TC-023412.step3.reversal.json<br>TC-023414 → TD-TC-023414.step1.purchase.json, TD-TC-023414.step2.reversal.json, TD-TC-023414.step3.reversal.json<br>TC-023416 → TD-TC-023416.step1.purchase.json, TD-TC-023416.step2.reversal.json, TD-TC-023416.step3.reversal.json<br>TC-023418 → TD-TC-023418.step1.purchase.json, TD-TC-023418.step2.reversal.json, TD-TC-023418.step3.reversal.json<br>TC-023433 → TD-TC-023433.json<br>TC-023434 → TD-TC-023434.json<br>TC-023435 → TD-TC-023435.json<br>TC-023436 → TD-TC-023436.json<br>TC-023437 → TD-TC-023437.json<br>TC-023438 → TD-TC-023438.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-022992.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023000** (BR26_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-023000.step1.purchase.json`, `TD-TC-023000.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-023000.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560965292311565`**<br>• **Card Discretionary Block Data** = **`28122016567125363410`**<br>• **Encrypted PIN Block Data** = **`630508643E3521F17126B3F165BF56D1330F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`230001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023000.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560965292311565`**<br>• **Card Discretionary Block Data** = **`2812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`230001`**<br>• **Approval Number** = **`G4OC9Y`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/nyce_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-023100 → TD-TC-023100.json<br>TC-023107 → TD-TC-023107.json<br>TC-023108 → TD-TC-023108.json<br>TC-023118 → TD-TC-023118.json<br>TC-023145 → TD-TC-023145.json<br>TC-023152 → TD-TC-023152.json<br>TC-023153 → TD-TC-023153.json<br>TC-023163 → TD-TC-023163.json<br>TC-023184 → TD-TC-023184.json<br>TC-023192 → TD-TC-023192.json<br>TC-023202 → TD-TC-023202.json<br>TC-023219 → TD-TC-023219.json<br>TC-023227 → TD-TC-023227.json<br>TC-023237 → TD-TC-023237.json<br>TC-023254 → TD-TC-023254.json<br>TC-023262 → TD-TC-023262.json<br>TC-023272 → TD-TC-023272.json<br>TC-023289 → TD-TC-023289.json<br>TC-023297 → TD-TC-023297.json<br>TC-023307 → TD-TC-023307.json<br>TC-023445 → TD-TC-023445.json<br>TC-023447 → TD-TC-023447.json<br>TC-023448 → TD-TC-023448.json<br>TC-023449 → TD-TC-023449.json<br>TC-023450 → TD-TC-023450.json<br>TC-023452 → TD-TC-023452.json<br>TC-023453 → TD-TC-023453.json<br>TC-023454 → TD-TC-023454.json<br>TC-023455 → TD-TC-023455.json<br>TC-023458 → TD-TC-023458.json<br>TC-023459 → TD-TC-023459.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023100** (BR26_TS7_TC5)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023100.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5532340920045172`**<br>• **Card Discretionary Block Data** = **`31092011997473358510`**<br>• **Encrypted PIN Block Data** = **`7D4740AE4C447B25C5BDEAB7B2D5E7C9211A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`231001`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 103](<../../../../30_11_11_full_run/nyce_debit/test_cases/test_cases.jsonl#L103>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-023460 → TD-TC-023460.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023460** (BR26_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-023460.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562862322277106`**<br>• **Card Discretionary Block Data** = **`27122010458764398010`**<br>• **Encrypted PIN Block Data** = **`21E12BA023461FBE435824E1594A769521FD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 412](<../../../../30_11_11_full_run/nyce_debit/test_cases/test_cases.jsonl#L412>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-022999`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-022999.json: Table 082 = 4256 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request.<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `785d58f1`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022999** (BR26_TS1_TC10)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-022999.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `4256 on a single original request` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-022999.json: Table 082 = 4256 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-022992`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened the test case and its request: the reversal step states response_code value null and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `eeb32e10`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened the test case and its request: the reversal step states response_code value null and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-023129`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): Opened the EMV Authorization Only (Segment 130 present) and the completion: the completion carries the Approval Number and no Segment 130; no rule in the worklist decides this point.<br><br>**Action:** BUYPASS-confirmed chip-data requirement for this EMV completion<br><br>**Recorded review:** `50ade586`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the EMV Authorization Only (Segment 130 present) and the completion: the completion carries the Approval Number and no Segment 130; no rule in the worklist decides this point. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirement for this EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-023129`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C8 (30-11): Opened the three legs: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** Clarify AO bucket treatment after the completion<br><br>**Recorded review:** `2025c491`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023129** (BR26_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-023129.step1.auth-only.json`, `TD-TC-023129.step2.completion.json`, `TD-TC-023129.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only the DB bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the three legs: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-023331`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `dd98bab5`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023331** (BR26_TS13_TC9)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-023331.step1.return.json`, `TD-TC-023331.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-022995 → TD-TC-022995.step1.purchase.json, TD-TC-022995.step2.reversal.json<br>TC-022998 → TD-TC-022998.step1.purchase.json, TD-TC-022998.step2.timeout-reversal.json<br>TC-023013 → TD-TC-023013.step1.purchase.json, TD-TC-023013.step2.reversal.json<br>TC-023016 → TD-TC-023016.step1.purchase.json, TD-TC-023016.step2.timeout-reversal.json<br>TC-023031 → TD-TC-023031.step1.purchase.json, TD-TC-023031.step2.reversal.json<br>TC-023034 → TD-TC-023034.step1.purchase.json, TD-TC-023034.step2.timeout-reversal.json<br>TC-023048 → TD-TC-023048.step1.purchase.json, TD-TC-023048.step2.reversal.json<br>TC-023051 → TD-TC-023051.step1.purchase.json, TD-TC-023051.step2.timeout-reversal.json<br>TC-023065 → TD-TC-023065.step1.purchase.json, TD-TC-023065.step2.reversal.json<br>TC-023068 → TD-TC-023068.step1.purchase.json, TD-TC-023068.step2.timeout-reversal.json<br>TC-023082 → TD-TC-023082.step1.purchase.json, TD-TC-023082.step2.reversal.json<br>TC-023085 → TD-TC-023085.step1.purchase.json, TD-TC-023085.step2.timeout-reversal.json<br>TC-023115 → TD-TC-023115.step1.auth-only.json, TD-TC-023115.step2.cancellation.json<br>TC-023117 → TD-TC-023117.step1.auth-only.json, TD-TC-023117.step2.completion.json<br>TC-023160 → TD-TC-023160.step1.auth-only.json, TD-TC-023160.step2.cancellation.json<br>TC-023162 → TD-TC-023162.step1.auth-only.json, TD-TC-023162.step2.completion.json<br>TC-023199 → TD-TC-023199.step1.auth-only.json, TD-TC-023199.step2.cancellation.json<br>TC-023201 → TD-TC-023201.step1.auth-only.json, TD-TC-023201.step2.completion.json<br>TC-023234 → TD-TC-023234.step1.auth-only.json, TD-TC-023234.step2.cancellation.json<br>TC-023236 → TD-TC-023236.step1.auth-only.json, TD-TC-023236.step2.completion.json<br>TC-023269 → TD-TC-023269.step1.auth-only.json, TD-TC-023269.step2.cancellation.json<br>TC-023271 → TD-TC-023271.step1.auth-only.json, TD-TC-023271.step2.completion.json<br>TC-023304 → TD-TC-023304.step1.auth-only.json, TD-TC-023304.step2.cancellation.json<br>TC-023306 → TD-TC-023306.step1.auth-only.json, TD-TC-023306.step2.completion.json<br>TC-023327 → TD-TC-023327.step1.return.json, TD-TC-023327.step2.void-return.json<br>TC-023336 → TD-TC-023336.step1.return.json, TD-TC-023336.step2.void-return.json<br>TC-023345 → TD-TC-023345.step1.return.json, TD-TC-023345.step2.void-return.json<br>TC-023353 → TD-TC-023353.step1.return.json, TD-TC-023353.step2.void-return.json<br>TC-023361 → TD-TC-023361.step1.return.json, TD-TC-023361.step2.void-return.json<br>TC-023369 → TD-TC-023369.step1.return.json, TD-TC-023369.step2.void-return.json<br>TC-023452 → TD-TC-023452.json<br>TC-023453 → TD-TC-023453.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022995** (BR26_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-022995.step1.purchase.json`, `TD-TC-022995.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-022995.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-022994`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `9fc9348f`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022994** (BR26_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022994.step1.purchase.json`, `TD-TC-022994.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-023142`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened the test case and TD-TC-023142.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.2.2 (debit, PDF p.95) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `2127fff1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023142** (BR26_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) → declined<br>**File:** `TD-TC-023142.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the test case and TD-TC-023142.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.2.2 (debit, PDF p.95) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-022992`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply<br><br>**Recorded review:** `16ada811`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022992** (BR26_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-022992.step1.purchase.json`, `TD-TC-022992.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the request: Prompt Code 0011 = Transaction Type 0 + Card Type 011. 'code E-2b 011' gives 'Debit checking' (Appendix E, compendium p.274); the finding only says it is not 020 (Credit), which is wrong for this non-credit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) is valid for this brand; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-023451`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened TD-TC-023451.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent); the missing Terminal Identifier follows from that intended omission (precedent).<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>**Recorded review:** `2e13e6df`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_debit/NYCE_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023451** (BR26_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-023451.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 deliberately omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-023451.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent); the missing Terminal Identifier follows from that intended omission (precedent).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
</tbody>
</table>
