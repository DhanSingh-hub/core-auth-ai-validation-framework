# Run Set 30-11-2026: Defect Sheet (American Express Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/american_express_credit/test_cases/test_cases.jsonl>) (811 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/american_express_credit/test_data>) (1,404 files)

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

**Main:** `atl105-full-generated-90d9c61eb6`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `american_express_credit:main:20261130-221831-889215` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 810 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [American_Express_Credit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md>) · easy-read: [American_Express_Credit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md>)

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

12-28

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

29-34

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

12-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (6 results)

</td>
<td align="left" valign="top">

29-34

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

7 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `american_express_credit@20261130-221831-889215`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**28 TCs** (Main)<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json<br>TC-011984 → TD-TC-011984.step1.auth-only.json, TD-TC-011984.step2.totals.json<br>TC-012006 → TD-TC-012006.step1.auth-only.json, TD-TC-012006.step2.completion.json, TD-TC-012006.step3.totals.json<br>TC-012007 → TD-TC-012007.step1.auth-only.json, TD-TC-012007.step2.totals.json<br>TC-012029 → TD-TC-012029.step1.auth-only.json, TD-TC-012029.step2.completion.json, TD-TC-012029.step3.totals.json<br>TC-012030 → TD-TC-012030.step1.auth-only.json, TD-TC-012030.step2.totals.json<br>TC-012049 → TD-TC-012049.step1.auth-only.json, TD-TC-012049.step2.completion.json, TD-TC-012049.step3.totals.json<br>TC-012050 → TD-TC-012050.step1.auth-only.json, TD-TC-012050.step2.totals.json<br>TC-012069 → TD-TC-012069.step1.auth-only.json, TD-TC-012069.step2.completion.json, TD-TC-012069.step3.totals.json<br>TC-012070 → TD-TC-012070.step1.auth-only.json, TD-TC-012070.step2.totals.json<br>TC-012089 → TD-TC-012089.step1.auth-only.json, TD-TC-012089.step2.completion.json, TD-TC-012089.step3.totals.json<br>TC-012090 → TD-TC-012090.step1.auth-only.json, TD-TC-012090.step2.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012110 → TD-TC-012110.step1.auth-only.json, TD-TC-012110.step2.totals.json<br>TC-012129 → TD-TC-012129.step1.auth-only.json, TD-TC-012129.step2.completion.json, TD-TC-012129.step3.totals.json<br>TC-012130 → TD-TC-012130.step1.auth-only.json, TD-TC-012130.step2.totals.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012144 → TD-TC-012144.step1.moto-auth-only.json, TD-TC-012144.step2.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012171 → TD-TC-012171.step1.moto-auth-only.json, TD-TC-012171.step2.totals.json<br>TC-012180 → TD-TC-012180.step1.return.json, TD-TC-012180.step2.void-return.json, TD-TC-012180.step3.totals.json<br>TC-012189 → TD-TC-012189.step1.return.json, TD-TC-012189.step2.void-return.json, TD-TC-012189.step3.totals.json<br>TC-012198 → TD-TC-012198.step1.return.json, TD-TC-012198.step2.void-return.json, TD-TC-012198.step3.totals.json<br>TC-012207 → TD-TC-012207.step1.return.json, TD-TC-012207.step2.void-return.json, TD-TC-012207.step3.totals.json<br>TC-012215 → TD-TC-012215.step1.return.json, TD-TC-012215.step2.void-return.json, TD-TC-012215.step3.totals.json<br>TC-012223 → TD-TC-012223.step1.return.json, TD-TC-012223.step2.void-return.json, TD-TC-012223.step3.totals.json<br>TC-012231 → TD-TC-012231.step1.return.json, TD-TC-012231.step2.void-return.json, TD-TC-012231.step3.totals.json<br>TC-012239 → TD-TC-012239.step1.return.json, TD-TC-012239.step2.void-return.json, TD-TC-012239.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011983.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`346484592237332`**<br>• **Card Discretionary Block Data** = **`301220107023819`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`119831`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011983.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`346484592237332`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`119831`**<br>• **Approval Number** = **`3Y50XH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-011983.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`9CGZO45C`**<br>• **Software Version** = **`CZEEDJ9E`**<br>• **Firmware Version** = **`7SHM3LCM`**<br>• **Sequence Number** = **`119832`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`TE  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Check by hand:** step 3, [TD-TC-011983.step3.totals.json line 5](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-011629 → TD-TC-011629.step1.purchase.json, TD-TC-011629.step2.reversal.json<br>TC-011630 → TD-TC-011630.step1.purchase.json, TD-TC-011630.step2.timeout-reversal.json<br>TC-011631 → TD-TC-011631.step1.purchase.json, TD-TC-011631.step2.timeout-reversal.json<br>TC-011640 → TD-TC-011640.step1.purchase.json, TD-TC-011640.step2.timeout-reversal.json, TD-TC-011640.step3.timeout-reversal.json<br>TC-011641 → TD-TC-011641.step1.purchase.json, TD-TC-011641.step2.timeout-reversal.json<br>TC-011671 → TD-TC-011671.step1.purchase.json, TD-TC-011671.step2.reversal.json<br>TC-011672 → TD-TC-011672.step1.purchase.json, TD-TC-011672.step2.reversal.json<br>TC-011673 → TD-TC-011673.step1.purchase.json, TD-TC-011673.step2.timeout-reversal.json<br>TC-011674 → TD-TC-011674.step1.purchase.json, TD-TC-011674.step2.timeout-reversal.json<br>TC-011684 → TD-TC-011684.step1.purchase.json, TD-TC-011684.step2.timeout-reversal.json, TD-TC-011684.step3.timeout-reversal.json<br>TC-011685 → TD-TC-011685.step1.purchase.json, TD-TC-011685.step2.timeout-reversal.json<br>TC-011696 → TD-TC-011696.json<br>TC-011713 → TD-TC-011713.step1.purchase.json, TD-TC-011713.step2.reversal.json<br>TC-011714 → TD-TC-011714.step1.purchase.json, TD-TC-011714.step2.reversal.json<br>TC-011715 → TD-TC-011715.step1.purchase.json, TD-TC-011715.step2.timeout-reversal.json<br>TC-011716 → TD-TC-011716.step1.purchase.json, TD-TC-011716.step2.timeout-reversal.json<br>TC-011725 → TD-TC-011725.step1.purchase.json, TD-TC-011725.step2.timeout-reversal.json, TD-TC-011725.step3.timeout-reversal.json<br>TC-011726 → TD-TC-011726.step1.purchase.json, TD-TC-011726.step2.timeout-reversal.json<br>TC-011736 → TD-TC-011736.json<br>TC-011752 → TD-TC-011752.step1.purchase.json, TD-TC-011752.step2.reversal.json<br>TC-011753 → TD-TC-011753.step1.purchase.json, TD-TC-011753.step2.reversal.json<br>TC-011754 → TD-TC-011754.step1.purchase.json, TD-TC-011754.step2.timeout-reversal.json<br>TC-011755 → TD-TC-011755.step1.purchase.json, TD-TC-011755.step2.timeout-reversal.json<br>TC-011764 → TD-TC-011764.step1.purchase.json, TD-TC-011764.step2.timeout-reversal.json, TD-TC-011764.step3.timeout-reversal.json<br>TC-011765 → TD-TC-011765.step1.purchase.json, TD-TC-011765.step2.timeout-reversal.json<br>TC-011775 → TD-TC-011775.json<br>TC-011790 → TD-TC-011790.step1.purchase.json, TD-TC-011790.step2.reversal.json<br>TC-011791 → TD-TC-011791.step1.purchase.json, TD-TC-011791.step2.reversal.json<br>TC-011792 → TD-TC-011792.step1.purchase.json, TD-TC-011792.step2.timeout-reversal.json<br>TC-011793 → TD-TC-011793.step1.purchase.json, TD-TC-011793.step2.timeout-reversal.json<br>TC-011802 → TD-TC-011802.step1.purchase.json, TD-TC-011802.step2.timeout-reversal.json, TD-TC-011802.step3.timeout-reversal.json<br>TC-011803 → TD-TC-011803.step1.purchase.json, TD-TC-011803.step2.timeout-reversal.json<br>TC-011813 → TD-TC-011813.json<br>TC-011829 → TD-TC-011829.step1.purchase.json, TD-TC-011829.step2.reversal.json<br>TC-011830 → TD-TC-011830.step1.purchase.json, TD-TC-011830.step2.reversal.json<br>TC-011831 → TD-TC-011831.step1.purchase.json, TD-TC-011831.step2.timeout-reversal.json<br>TC-011832 → TD-TC-011832.step1.purchase.json, TD-TC-011832.step2.timeout-reversal.json<br>TC-011841 → TD-TC-011841.step1.purchase.json, TD-TC-011841.step2.timeout-reversal.json, TD-TC-011841.step3.timeout-reversal.json<br>TC-011842 → TD-TC-011842.step1.purchase.json, TD-TC-011842.step2.timeout-reversal.json<br>TC-011852 → TD-TC-011852.json<br>TC-011868 → TD-TC-011868.step1.purchase.json, TD-TC-011868.step2.reversal.json<br>TC-011869 → TD-TC-011869.step1.purchase.json, TD-TC-011869.step2.reversal.json<br>TC-011870 → TD-TC-011870.step1.purchase.json, TD-TC-011870.step2.timeout-reversal.json<br>TC-011871 → TD-TC-011871.step1.purchase.json, TD-TC-011871.step2.timeout-reversal.json<br>TC-011881 → TD-TC-011881.step1.purchase.json, TD-TC-011881.step2.timeout-reversal.json, TD-TC-011881.step3.timeout-reversal.json<br>TC-011882 → TD-TC-011882.step1.purchase.json, TD-TC-011882.step2.timeout-reversal.json<br>TC-011892 → TD-TC-011892.json<br>TC-011911 → TD-TC-011911.step1.purchase.json, TD-TC-011911.step2.reversal.json<br>TC-011912 → TD-TC-011912.step1.purchase.json, TD-TC-011912.step2.reversal.json<br>TC-011913 → TD-TC-011913.step1.purchase.json, TD-TC-011913.step2.timeout-reversal.json<br>TC-011914 → TD-TC-011914.step1.purchase.json, TD-TC-011914.step2.timeout-reversal.json<br>TC-011923 → TD-TC-011923.step1.purchase.json, TD-TC-011923.step2.timeout-reversal.json, TD-TC-011923.step3.timeout-reversal.json<br>TC-011924 → TD-TC-011924.step1.purchase.json, TD-TC-011924.step2.timeout-reversal.json<br>TC-011934 → TD-TC-011934.json<br>TC-011937 → TD-TC-011937.step1.moto-purchase.json, TD-TC-011937.step2.moto-reversal.json<br>TC-011938 → TD-TC-011938.step1.moto-purchase.json, TD-TC-011938.step2.moto-reversal.json<br>TC-011939 → TD-TC-011939.step1.moto-purchase.json, TD-TC-011939.step2.timeout-reversal.json<br>TC-011940 → TD-TC-011940.step1.moto-purchase.json, TD-TC-011940.step2.timeout-reversal.json<br>TC-011944 → TD-TC-011944.step1.moto-purchase.json, TD-TC-011944.step2.moto-reversal.json, TD-TC-011944.step3.moto-reversal.json<br>TC-011945 → TD-TC-011945.step1.moto-purchase.json, TD-TC-011945.step2.timeout-reversal.json, TD-TC-011945.step3.timeout-reversal.json<br>TC-011949 → TD-TC-011949.json<br>TC-011951 → TD-TC-011951.step1.moto-purchase.json, TD-TC-011951.step2.moto-reversal.json<br>TC-011952 → TD-TC-011952.step1.moto-purchase.json, TD-TC-011952.step2.moto-reversal.json<br>TC-011953 → TD-TC-011953.step1.moto-purchase.json, TD-TC-011953.step2.timeout-reversal.json<br>TC-011954 → TD-TC-011954.step1.moto-purchase.json, TD-TC-011954.step2.timeout-reversal.json<br>TC-011958 → TD-TC-011958.step1.moto-purchase.json, TD-TC-011958.step2.moto-reversal.json, TD-TC-011958.step3.moto-reversal.json<br>TC-011959 → TD-TC-011959.step1.moto-purchase.json, TD-TC-011959.step2.timeout-reversal.json, TD-TC-011959.step3.timeout-reversal.json<br>TC-011963 → TD-TC-011963.json<br>TC-011966 → TD-TC-011966.step1.auth-only.json, TD-TC-011966.step2.cancellation.json<br>TC-011967 → TD-TC-011967.step1.auth-only.json, TD-TC-011967.step2.cancellation.json<br>TC-011968 → TD-TC-011968.step1.auth-only.json, TD-TC-011968.step2.completion.json<br>TC-011969 → TD-TC-011969.step1.auth-only.json, TD-TC-011969.step2.completion.json<br>TC-011980 → TD-TC-011980.step1.auth-only.json, TD-TC-011980.step2.cancellation.json, TD-TC-011980.step3.cancellation.json<br>TC-011986 → TD-TC-011986.step1.auth-only.json, TD-TC-011986.step2.completion.json<br>TC-011987 → TD-TC-011987.json<br>TC-011989 → TD-TC-011989.step1.auth-only.json, TD-TC-011989.step2.cancellation.json<br>TC-011990 → TD-TC-011990.step1.auth-only.json, TD-TC-011990.step2.cancellation.json<br>TC-011991 → TD-TC-011991.step1.auth-only.json, TD-TC-011991.step2.completion.json<br>TC-011992 → TD-TC-011992.step1.auth-only.json, TD-TC-011992.step2.completion.json<br>TC-012003 → TD-TC-012003.step1.auth-only.json, TD-TC-012003.step2.cancellation.json, TD-TC-012003.step3.cancellation.json<br>TC-012009 → TD-TC-012009.step1.auth-only.json, TD-TC-012009.step2.completion.json<br>TC-012010 → TD-TC-012010.json<br>TC-012014 → TD-TC-012014.step1.auth-only.json, TD-TC-012014.step2.cancellation.json<br>TC-012015 → TD-TC-012015.step1.auth-only.json, TD-TC-012015.step2.cancellation.json<br>TC-012016 → TD-TC-012016.step1.auth-only.json, TD-TC-012016.step2.completion.json<br>TC-012017 → TD-TC-012017.step1.auth-only.json, TD-TC-012017.step2.completion.json<br>TC-012026 → TD-TC-012026.step1.auth-only.json, TD-TC-012026.step2.cancellation.json, TD-TC-012026.step3.cancellation.json<br>TC-012031 → TD-TC-012031.step1.auth-only.json, TD-TC-012031.step2.completion.json<br>TC-012032 → TD-TC-012032.json<br>TC-012034 → TD-TC-012034.step1.auth-only.json, TD-TC-012034.step2.cancellation.json<br>TC-012035 → TD-TC-012035.step1.auth-only.json, TD-TC-012035.step2.cancellation.json<br>TC-012036 → TD-TC-012036.step1.auth-only.json, TD-TC-012036.step2.completion.json<br>TC-012037 → TD-TC-012037.step1.auth-only.json, TD-TC-012037.step2.completion.json<br>TC-012046 → TD-TC-012046.step1.auth-only.json, TD-TC-012046.step2.cancellation.json, TD-TC-012046.step3.cancellation.json<br>TC-012051 → TD-TC-012051.step1.auth-only.json, TD-TC-012051.step2.completion.json<br>TC-012052 → TD-TC-012052.json<br>TC-012054 → TD-TC-012054.step1.auth-only.json, TD-TC-012054.step2.cancellation.json<br>TC-012055 → TD-TC-012055.step1.auth-only.json, TD-TC-012055.step2.cancellation.json<br>TC-012056 → TD-TC-012056.step1.auth-only.json, TD-TC-012056.step2.completion.json<br>TC-012057 → TD-TC-012057.step1.auth-only.json, TD-TC-012057.step2.completion.json<br>TC-012066 → TD-TC-012066.step1.auth-only.json, TD-TC-012066.step2.cancellation.json, TD-TC-012066.step3.cancellation.json<br>TC-012071 → TD-TC-012071.step1.auth-only.json, TD-TC-012071.step2.completion.json<br>TC-012072 → TD-TC-012072.json<br>TC-012074 → TD-TC-012074.step1.auth-only.json, TD-TC-012074.step2.cancellation.json<br>TC-012075 → TD-TC-012075.step1.auth-only.json, TD-TC-012075.step2.cancellation.json<br>TC-012076 → TD-TC-012076.step1.auth-only.json, TD-TC-012076.step2.completion.json<br>TC-012077 → TD-TC-012077.step1.auth-only.json, TD-TC-012077.step2.completion.json<br>TC-012086 → TD-TC-012086.step1.auth-only.json, TD-TC-012086.step2.cancellation.json, TD-TC-012086.step3.cancellation.json<br>TC-012091 → TD-TC-012091.step1.auth-only.json, TD-TC-012091.step2.completion.json<br>TC-012092 → TD-TC-012092.json<br>TC-012094 → TD-TC-012094.step1.auth-only.json, TD-TC-012094.step2.cancellation.json<br>TC-012095 → TD-TC-012095.step1.auth-only.json, TD-TC-012095.step2.cancellation.json<br>TC-012096 → TD-TC-012096.step1.auth-only.json, TD-TC-012096.step2.completion.json<br>TC-012097 → TD-TC-012097.step1.auth-only.json, TD-TC-012097.step2.completion.json<br>TC-012106 → TD-TC-012106.step1.auth-only.json, TD-TC-012106.step2.cancellation.json, TD-TC-012106.step3.cancellation.json<br>TC-012111 → TD-TC-012111.step1.auth-only.json, TD-TC-012111.step2.completion.json<br>TC-012112 → TD-TC-012112.json<br>TC-012114 → TD-TC-012114.step1.auth-only.json, TD-TC-012114.step2.cancellation.json<br>TC-012115 → TD-TC-012115.step1.auth-only.json, TD-TC-012115.step2.cancellation.json<br>TC-012116 → TD-TC-012116.step1.auth-only.json, TD-TC-012116.step2.completion.json<br>TC-012117 → TD-TC-012117.step1.auth-only.json, TD-TC-012117.step2.completion.json<br>TC-012126 → TD-TC-012126.step1.auth-only.json, TD-TC-012126.step2.cancellation.json, TD-TC-012126.step3.cancellation.json<br>TC-012131 → TD-TC-012131.step1.auth-only.json, TD-TC-012131.step2.completion.json<br>TC-012132 → TD-TC-012132.json<br>TC-012134 → TD-TC-012134.step1.moto-auth-only.json, TD-TC-012134.step2.cancellation.json<br>TC-012135 → TD-TC-012135.step1.moto-auth-only.json, TD-TC-012135.step2.cancellation.json<br>TC-012136 → TD-TC-012136.step1.moto-auth-only.json, TD-TC-012136.step2.completion.json<br>TC-012137 → TD-TC-012137.step1.moto-auth-only.json, TD-TC-012137.step2.completion.json<br>TC-012140 → TD-TC-012140.step1.moto-auth-only.json, TD-TC-012140.step2.cancellation.json, TD-TC-012140.step3.cancellation.json<br>TC-012145 → TD-TC-012145.step1.moto-auth-only.json, TD-TC-012145.step2.completion.json<br>TC-012146 → TD-TC-012146.json<br>TC-012154 → TD-TC-012154.json<br>TC-012155 → TD-TC-012155.json<br>TC-012156 → TD-TC-012156.json<br>TC-012157 → TD-TC-012157.json<br>TC-012158 → TD-TC-012158.json<br>TC-012159 → TD-TC-012159.json<br>TC-012161 → TD-TC-012161.step1.moto-auth-only.json, TD-TC-012161.step2.cancellation.json<br>TC-012162 → TD-TC-012162.step1.moto-auth-only.json, TD-TC-012162.step2.cancellation.json<br>TC-012163 → TD-TC-012163.step1.moto-auth-only.json, TD-TC-012163.step2.completion.json<br>TC-012164 → TD-TC-012164.step1.moto-auth-only.json, TD-TC-012164.step2.completion.json<br>TC-012167 → TD-TC-012167.step1.moto-auth-only.json, TD-TC-012167.step2.cancellation.json, TD-TC-012167.step3.cancellation.json<br>TC-012172 → TD-TC-012172.step1.moto-auth-only.json, TD-TC-012172.step2.completion.json<br>TC-012173 → TD-TC-012173.json<br>TC-012176 → TD-TC-012176.step1.return.json, TD-TC-012176.step2.void-return.json<br>TC-012177 → TD-TC-012177.step1.return.json, TD-TC-012177.step2.void-return.json<br>TC-012179 → TD-TC-012179.step1.return.json, TD-TC-012179.step2.void-return.json, TD-TC-012179.step3.void-return.json<br>TC-012183 → TD-TC-012183.json<br>TC-012185 → TD-TC-012185.step1.return.json, TD-TC-012185.step2.void-return.json<br>TC-012186 → TD-TC-012186.step1.return.json, TD-TC-012186.step2.void-return.json<br>TC-012188 → TD-TC-012188.step1.return.json, TD-TC-012188.step2.void-return.json, TD-TC-012188.step3.void-return.json<br>TC-012192 → TD-TC-012192.json<br>TC-012194 → TD-TC-012194.step1.return.json, TD-TC-012194.step2.void-return.json<br>TC-012195 → TD-TC-012195.step1.return.json, TD-TC-012195.step2.void-return.json<br>TC-012197 → TD-TC-012197.step1.return.json, TD-TC-012197.step2.void-return.json, TD-TC-012197.step3.void-return.json<br>TC-012200 → TD-TC-012200.json<br>TC-012203 → TD-TC-012203.step1.return.json, TD-TC-012203.step2.void-return.json<br>TC-012204 → TD-TC-012204.step1.return.json, TD-TC-012204.step2.void-return.json<br>TC-012206 → TD-TC-012206.step1.return.json, TD-TC-012206.step2.void-return.json, TD-TC-012206.step3.void-return.json<br>TC-012209 → TD-TC-012209.json<br>TC-012211 → TD-TC-012211.step1.return.json, TD-TC-012211.step2.void-return.json<br>TC-012212 → TD-TC-012212.step1.return.json, TD-TC-012212.step2.void-return.json<br>TC-012214 → TD-TC-012214.step1.return.json, TD-TC-012214.step2.void-return.json, TD-TC-012214.step3.void-return.json<br>TC-012217 → TD-TC-012217.json<br>TC-012219 → TD-TC-012219.step1.return.json, TD-TC-012219.step2.void-return.json<br>TC-012220 → TD-TC-012220.step1.return.json, TD-TC-012220.step2.void-return.json<br>TC-012222 → TD-TC-012222.step1.return.json, TD-TC-012222.step2.void-return.json, TD-TC-012222.step3.void-return.json<br>TC-012225 → TD-TC-012225.json<br>TC-012227 → TD-TC-012227.step1.return.json, TD-TC-012227.step2.void-return.json<br>TC-012228 → TD-TC-012228.step1.return.json, TD-TC-012228.step2.void-return.json<br>TC-012230 → TD-TC-012230.step1.return.json, TD-TC-012230.step2.void-return.json, TD-TC-012230.step3.void-return.json<br>TC-012233 → TD-TC-012233.json<br>TC-012235 → TD-TC-012235.step1.return.json, TD-TC-012235.step2.void-return.json<br>TC-012236 → TD-TC-012236.step1.return.json, TD-TC-012236.step2.void-return.json<br>TC-012238 → TD-TC-012238.step1.return.json, TD-TC-012238.step2.void-return.json, TD-TC-012238.step3.void-return.json<br>TC-012241 → TD-TC-012241.json<br>TC-012245 → TD-TC-012245.json<br>TC-012249 → TD-TC-012249.json<br>TC-012252 → TD-TC-012252.json<br>TC-012255 → TD-TC-012255.json<br>TC-012258 → TD-TC-012258.json<br>TC-012261 → TD-TC-012261.json<br>TC-012264 → TD-TC-012264.json<br>TC-012267 → TD-TC-012267.json<br>TC-012269 → TD-TC-012269.json<br>TC-012271 → TD-TC-012271.json<br>TC-012273 → TD-TC-012273.json<br>TC-012275 → TD-TC-012275.json<br>TC-012277 → TD-TC-012277.json<br>TC-012279 → TD-TC-012279.json<br>TC-012281 → TD-TC-012281.json<br>TC-012283 → TD-TC-012283.json<br>TC-012285 → TD-TC-012285.json<br>TC-012287 → TD-TC-012287.json<br>TC-012289 → TD-TC-012289.json<br>TC-012291 → TD-TC-012291.json<br>TC-012293 → TD-TC-012293.json<br>TC-012295 → TD-TC-012295.json<br>TC-012297 → TD-TC-012297.step1.purchase.json, TD-TC-012297.step2.reversal.json, TD-TC-012297.step3.reversal.json<br>TC-012299 → TD-TC-012299.json<br>TC-012301 → TD-TC-012301.step1.purchase.json, TD-TC-012301.step2.reversal.json, TD-TC-012301.step3.reversal.json<br>TC-012303 → TD-TC-012303.json<br>TC-012305 → TD-TC-012305.step1.purchase.json, TD-TC-012305.step2.reversal.json, TD-TC-012305.step3.reversal.json<br>TC-012306 → TD-TC-012306.json<br>TC-012308 → TD-TC-012308.step1.purchase.json, TD-TC-012308.step2.reversal.json, TD-TC-012308.step3.reversal.json<br>TC-012309 → TD-TC-012309.json<br>TC-012311 → TD-TC-012311.step1.purchase.json, TD-TC-012311.step2.reversal.json, TD-TC-012311.step3.reversal.json<br>TC-012312 → TD-TC-012312.json<br>TC-012314 → TD-TC-012314.step1.purchase.json, TD-TC-012314.step2.reversal.json, TD-TC-012314.step3.reversal.json<br>TC-012315 → TD-TC-012315.json<br>TC-012317 → TD-TC-012317.step1.purchase.json, TD-TC-012317.step2.reversal.json, TD-TC-012317.step3.reversal.json<br>TC-012318 → TD-TC-012318.json<br>TC-012320 → TD-TC-012320.json<br>TC-012322 → TD-TC-012322.json<br>TC-012324 → TD-TC-012324.json<br>TC-012326 → TD-TC-012326.json<br>TC-012328 → TD-TC-012328.json<br>TC-012330 → TD-TC-012330.json<br>TC-012332 → TD-TC-012332.json<br>TC-012342 → TD-TC-012342.step1.purchase.json, TD-TC-012342.step2.timeout-reversal.json, TD-TC-012342.step3.timeout-reversal.json<br>TC-012343 → TD-TC-012343.step1.purchase.json, TD-TC-012343.step2.timeout-reversal.json<br>TC-012345 → TD-TC-012345.json<br>TC-012348 → TD-TC-012348.step1.purchase.json, TD-TC-012348.step2.timeout-reversal.json, TD-TC-012348.step3.timeout-reversal.json<br>TC-012349 → TD-TC-012349.step1.purchase.json, TD-TC-012349.step2.timeout-reversal.json<br>TC-012351 → TD-TC-012351.json<br>TC-012354 → TD-TC-012354.step1.purchase.json, TD-TC-012354.step2.timeout-reversal.json, TD-TC-012354.step3.timeout-reversal.json<br>TC-012355 → TD-TC-012355.step1.purchase.json, TD-TC-012355.step2.timeout-reversal.json<br>TC-012356 → TD-TC-012356.json<br>TC-012359 → TD-TC-012359.step1.purchase.json, TD-TC-012359.step2.timeout-reversal.json, TD-TC-012359.step3.timeout-reversal.json<br>TC-012360 → TD-TC-012360.step1.purchase.json, TD-TC-012360.step2.timeout-reversal.json<br>TC-012361 → TD-TC-012361.json<br>TC-012364 → TD-TC-012364.step1.purchase.json, TD-TC-012364.step2.timeout-reversal.json, TD-TC-012364.step3.timeout-reversal.json<br>TC-012365 → TD-TC-012365.step1.purchase.json, TD-TC-012365.step2.timeout-reversal.json<br>TC-012366 → TD-TC-012366.json<br>TC-012377 → TD-TC-012377.step1.auth-only.json, TD-TC-012377.step2.cancellation.json, TD-TC-012377.step3.cancellation.json<br>TC-012378 → TD-TC-012378.json<br>TC-012389 → TD-TC-012389.step1.auth-only.json, TD-TC-012389.step2.cancellation.json, TD-TC-012389.step3.cancellation.json<br>TC-012390 → TD-TC-012390.json<br>TC-012401 → TD-TC-012401.step1.auth-only.json, TD-TC-012401.step2.cancellation.json, TD-TC-012401.step3.cancellation.json<br>TC-012402 → TD-TC-012402.json<br>TC-012411 → TD-TC-012411.step1.auth-only.json, TD-TC-012411.step2.cancellation.json, TD-TC-012411.step3.cancellation.json<br>TC-012412 → TD-TC-012412.json<br>TC-012421 → TD-TC-012421.step1.auth-only.json, TD-TC-012421.step2.cancellation.json, TD-TC-012421.step3.cancellation.json<br>TC-012422 → TD-TC-012422.json<br>TC-012426 → TD-TC-012426.step1.purchase.json, TD-TC-012426.step2.timeout-reversal.json, TD-TC-012426.step3.timeout-reversal.json<br>TC-012427 → TD-TC-012427.step1.purchase.json, TD-TC-012427.step2.timeout-reversal.json<br>TC-012432 → TD-TC-012432.step1.purchase.json, TD-TC-012432.step2.timeout-reversal.json, TD-TC-012432.step3.timeout-reversal.json<br>TC-012433 → TD-TC-012433.step1.purchase.json, TD-TC-012433.step2.timeout-reversal.json<br>TC-012437 → TD-TC-012437.step1.purchase.json, TD-TC-012437.step2.timeout-reversal.json, TD-TC-012437.step3.timeout-reversal.json<br>TC-012438 → TD-TC-012438.step1.purchase.json, TD-TC-012438.step2.timeout-reversal.json<br>TC-012441 → TD-TC-012441.step1.purchase.json, TD-TC-012441.step2.timeout-reversal.json, TD-TC-012441.step3.timeout-reversal.json<br>TC-012442 → TD-TC-012442.step1.purchase.json, TD-TC-012442.step2.timeout-reversal.json<br>TC-012445 → TD-TC-012445.step1.purchase.json, TD-TC-012445.step2.timeout-reversal.json, TD-TC-012445.step3.timeout-reversal.json<br>TC-012446 → TD-TC-012446.step1.purchase.json, TD-TC-012446.step2.timeout-reversal.json<br>TC-012447 → TD-TC-012447.json<br>TC-012448 → TD-TC-012448.json<br>TC-012449 → TD-TC-012449.json<br>TC-012451 → TD-TC-012451.json<br>TC-012452 → TD-TC-012452.json<br>TC-012453 → TD-TC-012453.json<br>TC-012454 → TD-TC-012454.json<br>TC-012455 → TD-TC-012455.json<br>TC-012457 → TD-TC-012457.json<br>TC-012458 → TD-TC-012458.json<br>TC-012459 → TD-TC-012459.json<br>TC-012460 → TD-TC-012460.json<br>TC-012461 → TD-TC-012461.json<br>TC-012462 → TD-TC-012462.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Account Number is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '347795612490950' has BIN 347795, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-011654.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011629** (BR1_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-011629.step1.purchase.json`, `TD-TC-011629.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011629.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`347795612490950`** ⚠️<br>• **Card Discretionary Block Data** = **`270320113648549`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011629.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`347795612490950`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116291`**<br>• **Approval Number** = **`W884WA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '347795612490950' has BIN 347795, which is not in the MasterCard range. ⚠️<br>• **Actual** = `347795612490950` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-011629.step1.purchase.json line 14](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011629.step1.purchase.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-011868 → TD-TC-011868.step1.purchase.json, TD-TC-011868.step2.reversal.json<br>TC-011869 → TD-TC-011869.step1.purchase.json, TD-TC-011869.step2.reversal.json<br>TC-011870 → TD-TC-011870.step1.purchase.json, TD-TC-011870.step2.timeout-reversal.json<br>TC-011871 → TD-TC-011871.step1.purchase.json, TD-TC-011871.step2.timeout-reversal.json<br>TC-011881 → TD-TC-011881.step1.purchase.json, TD-TC-011881.step2.timeout-reversal.json, TD-TC-011881.step3.timeout-reversal.json<br>TC-011882 → TD-TC-011882.step1.purchase.json, TD-TC-011882.step2.timeout-reversal.json<br>TC-011892 → TD-TC-011892.json<br>TC-011951 → TD-TC-011951.step1.moto-purchase.json, TD-TC-011951.step2.moto-reversal.json<br>TC-011952 → TD-TC-011952.step1.moto-purchase.json, TD-TC-011952.step2.moto-reversal.json<br>TC-011953 → TD-TC-011953.step1.moto-purchase.json, TD-TC-011953.step2.timeout-reversal.json<br>TC-011954 → TD-TC-011954.step1.moto-purchase.json, TD-TC-011954.step2.timeout-reversal.json<br>TC-011958 → TD-TC-011958.step1.moto-purchase.json, TD-TC-011958.step2.moto-reversal.json, TD-TC-011958.step3.moto-reversal.json<br>TC-011959 → TD-TC-011959.step1.moto-purchase.json, TD-TC-011959.step2.timeout-reversal.json, TD-TC-011959.step3.timeout-reversal.json<br>TC-011963 → TD-TC-011963.json<br>TC-012094 → TD-TC-012094.step1.auth-only.json, TD-TC-012094.step2.cancellation.json<br>TC-012095 → TD-TC-012095.step1.auth-only.json, TD-TC-012095.step2.cancellation.json<br>TC-012096 → TD-TC-012096.step1.auth-only.json, TD-TC-012096.step2.completion.json<br>TC-012097 → TD-TC-012097.step1.auth-only.json, TD-TC-012097.step2.completion.json<br>TC-012106 → TD-TC-012106.step1.auth-only.json, TD-TC-012106.step2.cancellation.json, TD-TC-012106.step3.cancellation.json<br>TC-012111 → TD-TC-012111.step1.auth-only.json, TD-TC-012111.step2.completion.json<br>TC-012112 → TD-TC-012112.json<br>TC-012161 → TD-TC-012161.step1.moto-auth-only.json, TD-TC-012161.step2.cancellation.json<br>TC-012162 → TD-TC-012162.step1.moto-auth-only.json, TD-TC-012162.step2.cancellation.json<br>TC-012163 → TD-TC-012163.step1.moto-auth-only.json, TD-TC-012163.step2.completion.json<br>TC-012164 → TD-TC-012164.step1.moto-auth-only.json, TD-TC-012164.step2.completion.json<br>TC-012167 → TD-TC-012167.step1.moto-auth-only.json, TD-TC-012167.step2.cancellation.json, TD-TC-012167.step3.cancellation.json<br>TC-012172 → TD-TC-012172.step1.moto-auth-only.json, TD-TC-012172.step2.completion.json<br>TC-012173 → TD-TC-012173.json<br>TC-012227 → TD-TC-012227.step1.return.json, TD-TC-012227.step2.void-return.json<br>TC-012228 → TD-TC-012228.step1.return.json, TD-TC-012228.step2.void-return.json<br>TC-012230 → TD-TC-012230.step1.return.json, TD-TC-012230.step2.void-return.json, TD-TC-012230.step3.void-return.json<br>TC-012233 → TD-TC-012233.json<br>TC-012264 → TD-TC-012264.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011868** (BR1_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011868.step1.purchase.json`, `TD-TC-011868.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011868.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`071`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`342231529774190`**<br>• **Card Discretionary Block Data** = **`0430`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`118681`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-011868.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`342231529774190`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LQCNZS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-011868.step1.purchase.json line 27](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-012459 → TD-TC-012459.json<br>TC-012460 → TD-TC-012460.json<br>TC-012463 → TD-TC-012463.json<br>TC-012464 → TD-TC-012464.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-012458.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012459** (BR1_TS173_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined"*<br>**Goal:** Required field Prompt Code sent empty<br>**File:** `TD-TC-012459.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `069`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br>• **Account Number** = **`340127095519013`**<br>• **Card Discretionary Block Data** = **`1029`** ⚠️<br>• **Pump Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 5: EMV Request Data Segment (Segment 130), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1029` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-012459.json line 12](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-012459.json#L12>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**536 TCs** (Main)<br>TC-011614 → TD-TC-011614.json<br>TC-011615 → TD-TC-011615.json<br>TC-011616 → TD-TC-011616.json<br>TC-011617 → TD-TC-011617.json<br>TC-011618 → TD-TC-011618.json<br>TC-011619 → TD-TC-011619.json<br>TC-011620 → TD-TC-011620.json<br>TC-011621 → TD-TC-011621.json<br>TC-011622 → TD-TC-011622.json<br>TC-011623 → TD-TC-011623.json<br>TC-011624 → TD-TC-011624.json<br>TC-011625 → TD-TC-011625.json<br>TC-011626 → TD-TC-011626.json<br>TC-011627 → TD-TC-011627.json<br>TC-011632 → TD-TC-011632.json<br>TC-011633 → TD-TC-011633.json<br>TC-011634 → TD-TC-011634.json<br>TC-011635 → TD-TC-011635.json<br>TC-011636 → TD-TC-011636.step1.purchase.json, TD-TC-011636.step2.reversal.json<br>TC-011637 → TD-TC-011637.step1.purchase.json, TD-TC-011637.step2.timeout-reversal.json<br>TC-011638 → TD-TC-011638.step1.purchase.json, TD-TC-011638.step2.void.json<br>TC-011639 → TD-TC-011639.step1.purchase.json, TD-TC-011639.step2.split-tender.json<br>TC-011642 → TD-TC-011642.step1.purchase.json, TD-TC-011642.step2.timeout-reversal.json<br>TC-011643 → TD-TC-011643.step1.purchase.json, TD-TC-011643.step2.timeout-reversal.json<br>TC-011644 → TD-TC-011644.step1.purchase.json, TD-TC-011644.step2.timeout-reversal.json<br>TC-011645 → TD-TC-011645.step1.purchase.json, TD-TC-011645.step2.timeout-reversal.json, TD-TC-011645.step3.timeout-reversal.json, TD-TC-011645.step4.timeout-reversal.json<br>TC-011646 → TD-TC-011646.step1.purchase.json, TD-TC-011646.step2.reversal.json, TD-TC-011646.step3.totals.json<br>TC-011647 → TD-TC-011647.step1.purchase.json, TD-TC-011647.step2.totals.json<br>TC-011648 → TD-TC-011648.json<br>TC-011649 → TD-TC-011649.json<br>TC-011650 → TD-TC-011650.json<br>TC-011651 → TD-TC-011651.json<br>TC-011652 → TD-TC-011652.json<br>TC-011653 → TD-TC-011653.json<br>TC-011655 → TD-TC-011655.json<br>TC-011656 → TD-TC-011656.json<br>TC-011657 → TD-TC-011657.json<br>TC-011658 → TD-TC-011658.json<br>TC-011659 → TD-TC-011659.json<br>TC-011660 → TD-TC-011660.json<br>TC-011661 → TD-TC-011661.json<br>TC-011662 → TD-TC-011662.json<br>TC-011663 → TD-TC-011663.json<br>TC-011664 → TD-TC-011664.json<br>TC-011665 → TD-TC-011665.json<br>TC-011666 → TD-TC-011666.json<br>TC-011667 → TD-TC-011667.json<br>TC-011668 → TD-TC-011668.json<br>TC-011669 → TD-TC-011669.json<br>TC-011670 → TD-TC-011670.json<br>TC-011675 → TD-TC-011675.json<br>TC-011676 → TD-TC-011676.json<br>TC-011677 → TD-TC-011677.json<br>TC-011678 → TD-TC-011678.json<br>TC-011679 → TD-TC-011679.json<br>TC-011680 → TD-TC-011680.step1.purchase.json, TD-TC-011680.step2.reversal.json<br>TC-011681 → TD-TC-011681.step1.purchase.json, TD-TC-011681.step2.timeout-reversal.json<br>TC-011682 → TD-TC-011682.step1.purchase.json, TD-TC-011682.step2.void.json<br>TC-011683 → TD-TC-011683.step1.purchase.json, TD-TC-011683.step2.split-tender.json<br>TC-011686 → TD-TC-011686.step1.purchase.json, TD-TC-011686.step2.timeout-reversal.json<br>TC-011687 → TD-TC-011687.step1.purchase.json, TD-TC-011687.step2.timeout-reversal.json<br>TC-011688 → TD-TC-011688.step1.purchase.json, TD-TC-011688.step2.timeout-reversal.json<br>TC-011689 → TD-TC-011689.step1.purchase.json, TD-TC-011689.step2.timeout-reversal.json, TD-TC-011689.step3.timeout-reversal.json, TD-TC-011689.step4.timeout-reversal.json<br>TC-011690 → TD-TC-011690.step1.purchase.json, TD-TC-011690.step2.reversal.json, TD-TC-011690.step3.totals.json<br>TC-011691 → TD-TC-011691.step1.purchase.json, TD-TC-011691.step2.totals.json<br>TC-011692 → TD-TC-011692.json<br>TC-011693 → TD-TC-011693.json<br>TC-011694 → TD-TC-011694.json<br>TC-011695 → TD-TC-011695.json<br>TC-011697 → TD-TC-011697.json<br>TC-011698 → TD-TC-011698.step1.purchase.json, TD-TC-011698.step2.reversal.json<br>TC-011699 → TD-TC-011699.json<br>TC-011701 → TD-TC-011701.json<br>TC-011702 → TD-TC-011702.json<br>TC-011703 → TD-TC-011703.json<br>TC-011704 → TD-TC-011704.json<br>TC-011706 → TD-TC-011706.json<br>TC-011707 → TD-TC-011707.json<br>TC-011708 → TD-TC-011708.json<br>TC-011709 → TD-TC-011709.json<br>TC-011717 → TD-TC-011717.json<br>TC-011719 → TD-TC-011719.json<br>TC-011720 → TD-TC-011720.json<br>TC-011721 → TD-TC-011721.step1.purchase.json, TD-TC-011721.step2.reversal.json<br>TC-011722 → TD-TC-011722.step1.purchase.json, TD-TC-011722.step2.timeout-reversal.json<br>TC-011723 → TD-TC-011723.step1.purchase.json, TD-TC-011723.step2.void.json<br>TC-011724 → TD-TC-011724.step1.purchase.json, TD-TC-011724.step2.split-tender.json<br>TC-011727 → TD-TC-011727.step1.purchase.json, TD-TC-011727.step2.timeout-reversal.json<br>TC-011728 → TD-TC-011728.step1.purchase.json, TD-TC-011728.step2.timeout-reversal.json<br>TC-011729 → TD-TC-011729.step1.purchase.json, TD-TC-011729.step2.timeout-reversal.json<br>TC-011730 → TD-TC-011730.step1.purchase.json, TD-TC-011730.step2.timeout-reversal.json, TD-TC-011730.step3.timeout-reversal.json, TD-TC-011730.step4.timeout-reversal.json<br>TC-011731 → TD-TC-011731.step1.purchase.json, TD-TC-011731.step2.reversal.json, TD-TC-011731.step3.totals.json<br>TC-011732 → TD-TC-011732.step1.purchase.json, TD-TC-011732.step2.totals.json<br>TC-011733 → TD-TC-011733.json<br>TC-011734 → TD-TC-011734.json<br>TC-011735 → TD-TC-011735.json<br>TC-011737 → TD-TC-011737.json<br>TC-011738 → TD-TC-011738.json<br>TC-011740 → TD-TC-011740.json<br>TC-011741 → TD-TC-011741.json<br>TC-011742 → TD-TC-011742.json<br>TC-011743 → TD-TC-011743.json<br>TC-011745 → TD-TC-011745.json<br>TC-011746 → TD-TC-011746.json<br>TC-011747 → TD-TC-011747.json<br>TC-011748 → TD-TC-011748.json<br>TC-011756 → TD-TC-011756.json<br>TC-011758 → TD-TC-011758.json<br>TC-011759 → TD-TC-011759.json<br>TC-011760 → TD-TC-011760.step1.purchase.json, TD-TC-011760.step2.reversal.json<br>TC-011761 → TD-TC-011761.step1.purchase.json, TD-TC-011761.step2.timeout-reversal.json<br>TC-011762 → TD-TC-011762.step1.purchase.json, TD-TC-011762.step2.void.json<br>TC-011763 → TD-TC-011763.step1.purchase.json, TD-TC-011763.step2.split-tender.json<br>TC-011766 → TD-TC-011766.step1.purchase.json, TD-TC-011766.step2.timeout-reversal.json<br>TC-011767 → TD-TC-011767.step1.purchase.json, TD-TC-011767.step2.timeout-reversal.json<br>TC-011768 → TD-TC-011768.step1.purchase.json, TD-TC-011768.step2.timeout-reversal.json<br>TC-011769 → TD-TC-011769.step1.purchase.json, TD-TC-011769.step2.timeout-reversal.json, TD-TC-011769.step3.timeout-reversal.json, TD-TC-011769.step4.timeout-reversal.json<br>TC-011770 → TD-TC-011770.step1.purchase.json, TD-TC-011770.step2.reversal.json, TD-TC-011770.step3.totals.json<br>TC-011771 → TD-TC-011771.step1.purchase.json, TD-TC-011771.step2.totals.json<br>TC-011772 → TD-TC-011772.json<br>TC-011773 → TD-TC-011773.json<br>TC-011774 → TD-TC-011774.json<br>TC-011776 → TD-TC-011776.json<br>TC-011778 → TD-TC-011778.json<br>TC-011779 → TD-TC-011779.json<br>TC-011780 → TD-TC-011780.json<br>TC-011781 → TD-TC-011781.json<br>TC-011783 → TD-TC-011783.json<br>TC-011784 → TD-TC-011784.json<br>TC-011785 → TD-TC-011785.json<br>TC-011786 → TD-TC-011786.json<br>TC-011794 → TD-TC-011794.json<br>TC-011796 → TD-TC-011796.json<br>TC-011798 → TD-TC-011798.step1.purchase.json, TD-TC-011798.step2.reversal.json<br>TC-011799 → TD-TC-011799.step1.purchase.json, TD-TC-011799.step2.timeout-reversal.json<br>TC-011800 → TD-TC-011800.step1.purchase.json, TD-TC-011800.step2.void.json<br>TC-011801 → TD-TC-011801.step1.purchase.json, TD-TC-011801.step2.split-tender.json<br>TC-011804 → TD-TC-011804.step1.purchase.json, TD-TC-011804.step2.timeout-reversal.json<br>TC-011805 → TD-TC-011805.step1.purchase.json, TD-TC-011805.step2.timeout-reversal.json<br>TC-011806 → TD-TC-011806.step1.purchase.json, TD-TC-011806.step2.timeout-reversal.json<br>TC-011807 → TD-TC-011807.step1.purchase.json, TD-TC-011807.step2.timeout-reversal.json, TD-TC-011807.step3.timeout-reversal.json, TD-TC-011807.step4.timeout-reversal.json<br>TC-011808 → TD-TC-011808.step1.purchase.json, TD-TC-011808.step2.reversal.json, TD-TC-011808.step3.totals.json<br>TC-011809 → TD-TC-011809.step1.purchase.json, TD-TC-011809.step2.totals.json<br>TC-011810 → TD-TC-011810.json<br>TC-011811 → TD-TC-011811.json<br>TC-011812 → TD-TC-011812.json<br>TC-011814 → TD-TC-011814.json<br>TC-011815 → TD-TC-011815.json<br>TC-011817 → TD-TC-011817.json<br>TC-011818 → TD-TC-011818.json<br>TC-011819 → TD-TC-011819.json<br>TC-011820 → TD-TC-011820.json<br>TC-011822 → TD-TC-011822.json<br>TC-011823 → TD-TC-011823.json<br>TC-011824 → TD-TC-011824.json<br>TC-011825 → TD-TC-011825.json<br>TC-011833 → TD-TC-011833.json<br>TC-011835 → TD-TC-011835.json<br>TC-011837 → TD-TC-011837.step1.purchase.json, TD-TC-011837.step2.reversal.json<br>TC-011838 → TD-TC-011838.step1.purchase.json, TD-TC-011838.step2.timeout-reversal.json<br>TC-011839 → TD-TC-011839.step1.purchase.json, TD-TC-011839.step2.void.json<br>TC-011840 → TD-TC-011840.step1.purchase.json, TD-TC-011840.step2.split-tender.json<br>TC-011843 → TD-TC-011843.step1.purchase.json, TD-TC-011843.step2.timeout-reversal.json<br>TC-011844 → TD-TC-011844.step1.purchase.json, TD-TC-011844.step2.timeout-reversal.json<br>TC-011845 → TD-TC-011845.step1.purchase.json, TD-TC-011845.step2.timeout-reversal.json<br>TC-011846 → TD-TC-011846.step1.purchase.json, TD-TC-011846.step2.timeout-reversal.json, TD-TC-011846.step3.timeout-reversal.json, TD-TC-011846.step4.timeout-reversal.json<br>TC-011847 → TD-TC-011847.step1.purchase.json, TD-TC-011847.step2.reversal.json, TD-TC-011847.step3.totals.json<br>TC-011848 → TD-TC-011848.step1.purchase.json, TD-TC-011848.step2.totals.json<br>TC-011849 → TD-TC-011849.json<br>TC-011850 → TD-TC-011850.json<br>TC-011851 → TD-TC-011851.json<br>TC-011853 → TD-TC-011853.json<br>TC-011854 → TD-TC-011854.json<br>TC-011856 → TD-TC-011856.json<br>TC-011857 → TD-TC-011857.json<br>TC-011858 → TD-TC-011858.json<br>TC-011859 → TD-TC-011859.json<br>TC-011861 → TD-TC-011861.json<br>TC-011862 → TD-TC-011862.json<br>TC-011863 → TD-TC-011863.json<br>TC-011864 → TD-TC-011864.json<br>TC-011872 → TD-TC-011872.json<br>TC-011873 → TD-TC-011873.json<br>TC-011874 → TD-TC-011874.json<br>TC-011875 → TD-TC-011875.json<br>TC-011876 → TD-TC-011876.json<br>TC-011877 → TD-TC-011877.step1.purchase.json, TD-TC-011877.step2.reversal.json<br>TC-011878 → TD-TC-011878.step1.purchase.json, TD-TC-011878.step2.timeout-reversal.json<br>TC-011879 → TD-TC-011879.step1.purchase.json, TD-TC-011879.step2.void.json<br>TC-011880 → TD-TC-011880.step1.purchase.json, TD-TC-011880.step2.split-tender.json<br>TC-011883 → TD-TC-011883.step1.purchase.json, TD-TC-011883.step2.timeout-reversal.json<br>TC-011884 → TD-TC-011884.step1.purchase.json, TD-TC-011884.step2.timeout-reversal.json<br>TC-011885 → TD-TC-011885.step1.purchase.json, TD-TC-011885.step2.timeout-reversal.json<br>TC-011886 → TD-TC-011886.step1.purchase.json, TD-TC-011886.step2.timeout-reversal.json, TD-TC-011886.step3.timeout-reversal.json, TD-TC-011886.step4.timeout-reversal.json<br>TC-011887 → TD-TC-011887.step1.purchase.json, TD-TC-011887.step2.reversal.json, TD-TC-011887.step3.totals.json<br>TC-011888 → TD-TC-011888.step1.purchase.json, TD-TC-011888.step2.totals.json<br>TC-011889 → TD-TC-011889.json<br>TC-011890 → TD-TC-011890.json<br>TC-011893 → TD-TC-011893.json<br>TC-011894 → TD-TC-011894.json<br>TC-011895 → TD-TC-011895.json<br>TC-011897 → TD-TC-011897.json<br>TC-011899 → TD-TC-011899.json<br>TC-011900 → TD-TC-011900.json<br>TC-011901 → TD-TC-011901.json<br>TC-011902 → TD-TC-011902.json<br>TC-011904 → TD-TC-011904.json<br>TC-011905 → TD-TC-011905.json<br>TC-011906 → TD-TC-011906.json<br>TC-011907 → TD-TC-011907.json<br>TC-011915 → TD-TC-011915.json<br>TC-011917 → TD-TC-011917.json<br>TC-011919 → TD-TC-011919.step1.purchase.json, TD-TC-011919.step2.reversal.json<br>TC-011920 → TD-TC-011920.step1.purchase.json, TD-TC-011920.step2.timeout-reversal.json<br>TC-011921 → TD-TC-011921.step1.purchase.json, TD-TC-011921.step2.void.json<br>TC-011922 → TD-TC-011922.step1.purchase.json, TD-TC-011922.step2.split-tender.json<br>TC-011925 → TD-TC-011925.step1.purchase.json, TD-TC-011925.step2.timeout-reversal.json<br>TC-011926 → TD-TC-011926.step1.purchase.json, TD-TC-011926.step2.timeout-reversal.json<br>TC-011927 → TD-TC-011927.step1.purchase.json, TD-TC-011927.step2.timeout-reversal.json<br>TC-011928 → TD-TC-011928.step1.purchase.json, TD-TC-011928.step2.timeout-reversal.json, TD-TC-011928.step3.timeout-reversal.json, TD-TC-011928.step4.timeout-reversal.json<br>TC-011929 → TD-TC-011929.step1.purchase.json, TD-TC-011929.step2.reversal.json, TD-TC-011929.step3.totals.json<br>TC-011930 → TD-TC-011930.step1.purchase.json, TD-TC-011930.step2.totals.json<br>TC-011931 → TD-TC-011931.json<br>TC-011932 → TD-TC-011932.json<br>TC-011933 → TD-TC-011933.json<br>TC-011935 → TD-TC-011935.step1.moto-purchase.json, TD-TC-011935.step2.moto-reversal.json<br>TC-011936 → TD-TC-011936.json<br>TC-011941 → TD-TC-011941.json<br>TC-011942 → TD-TC-011942.step1.moto-purchase.json, TD-TC-011942.step2.moto-reversal.json<br>TC-011943 → TD-TC-011943.step1.moto-purchase.json, TD-TC-011943.step2.timeout-reversal.json<br>TC-011946 → TD-TC-011946.step1.moto-purchase.json, TD-TC-011946.step2.timeout-reversal.json<br>TC-011947 → TD-TC-011947.step1.moto-purchase.json, TD-TC-011947.step2.moto-reversal.json, TD-TC-011947.step3.totals.json<br>TC-011948 → TD-TC-011948.step1.moto-purchase.json, TD-TC-011948.step2.totals.json<br>TC-011950 → TD-TC-011950.json<br>TC-011955 → TD-TC-011955.json<br>TC-011956 → TD-TC-011956.step1.moto-purchase.json, TD-TC-011956.step2.moto-reversal.json<br>TC-011957 → TD-TC-011957.step1.moto-purchase.json, TD-TC-011957.step2.timeout-reversal.json<br>TC-011960 → TD-TC-011960.step1.moto-purchase.json, TD-TC-011960.step2.timeout-reversal.json<br>TC-011961 → TD-TC-011961.step1.moto-purchase.json, TD-TC-011961.step2.moto-reversal.json, TD-TC-011961.step3.totals.json<br>TC-011962 → TD-TC-011962.step1.moto-purchase.json, TD-TC-011962.step2.totals.json<br>TC-011964 → TD-TC-011964.json<br>TC-011965 → TD-TC-011965.json<br>TC-011970 → TD-TC-011970.step1.auth-only.json, TD-TC-011970.step2.cancellation.json<br>TC-011971 → TD-TC-011971.step1.auth-only.json, TD-TC-011971.step2.completion.json<br>TC-011972 → TD-TC-011972.step1.auth-only.json, TD-TC-011972.step2.completion.json, TD-TC-011972.step3.reversal.json<br>TC-011973 → TD-TC-011973.step1.auth-only.json, TD-TC-011973.step2.completion.json, TD-TC-011973.step3.timeout-reversal.json<br>TC-011974 → TD-TC-011974.step1.auth-only.json, TD-TC-011974.step2.completion.json<br>TC-011975 → TD-TC-011975.step1.auth-only.json, TD-TC-011975.step2.completion.json<br>TC-011976 → TD-TC-011976.step1.auth-only.json, TD-TC-011976.step2.cancellation.json<br>TC-011977 → TD-TC-011977.step1.auth-only.json, TD-TC-011977.step2.split-tender.json<br>TC-011978 → TD-TC-011978.step1.auth-only.json, TD-TC-011978.step2.completion.json<br>TC-011979 → TD-TC-011979.step1.auth-only.json, TD-TC-011979.step2.completion.json<br>TC-011981 → TD-TC-011981.step1.auth-only.json, TD-TC-011981.step2.cancellation.json<br>TC-011982 → TD-TC-011982.step1.auth-only.json, TD-TC-011982.step2.cancellation.json, TD-TC-011982.step3.totals.json<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json<br>TC-011984 → TD-TC-011984.step1.auth-only.json, TD-TC-011984.step2.totals.json<br>TC-011985 → TD-TC-011985.json<br>TC-011988 → TD-TC-011988.json<br>TC-011993 → TD-TC-011993.step1.auth-only.json, TD-TC-011993.step2.cancellation.json<br>TC-011994 → TD-TC-011994.step1.auth-only.json, TD-TC-011994.step2.completion.json<br>TC-011995 → TD-TC-011995.step1.auth-only.json, TD-TC-011995.step2.completion.json, TD-TC-011995.step3.reversal.json<br>TC-011996 → TD-TC-011996.step1.auth-only.json, TD-TC-011996.step2.completion.json, TD-TC-011996.step3.timeout-reversal.json<br>TC-011997 → TD-TC-011997.step1.auth-only.json, TD-TC-011997.step2.completion.json<br>TC-011998 → TD-TC-011998.step1.auth-only.json, TD-TC-011998.step2.completion.json<br>TC-011999 → TD-TC-011999.step1.auth-only.json, TD-TC-011999.step2.cancellation.json<br>TC-012000 → TD-TC-012000.step1.auth-only.json, TD-TC-012000.step2.split-tender.json<br>TC-012001 → TD-TC-012001.step1.auth-only.json, TD-TC-012001.step2.completion.json<br>TC-012002 → TD-TC-012002.step1.auth-only.json, TD-TC-012002.step2.completion.json<br>TC-012004 → TD-TC-012004.step1.auth-only.json, TD-TC-012004.step2.cancellation.json<br>TC-012005 → TD-TC-012005.step1.auth-only.json, TD-TC-012005.step2.cancellation.json, TD-TC-012005.step3.totals.json<br>TC-012006 → TD-TC-012006.step1.auth-only.json, TD-TC-012006.step2.completion.json, TD-TC-012006.step3.totals.json<br>TC-012007 → TD-TC-012007.step1.auth-only.json, TD-TC-012007.step2.totals.json<br>TC-012008 → TD-TC-012008.json<br>TC-012011 → TD-TC-012011.step1.auth-only.json, TD-TC-012011.step2.cancellation.json<br>TC-012012 → TD-TC-012012.step1.auth-only.json, TD-TC-012012.step2.completion.json<br>TC-012013 → TD-TC-012013.json<br>TC-012018 → TD-TC-012018.step1.auth-only.json, TD-TC-012018.step2.cancellation.json<br>TC-012019 → TD-TC-012019.step1.auth-only.json, TD-TC-012019.step2.completion.json<br>TC-012020 → TD-TC-012020.step1.auth-only.json, TD-TC-012020.step2.completion.json, TD-TC-012020.step3.reversal.json<br>TC-012021 → TD-TC-012021.step1.auth-only.json, TD-TC-012021.step2.completion.json, TD-TC-012021.step3.timeout-reversal.json<br>TC-012022 → TD-TC-012022.step1.auth-only.json, TD-TC-012022.step2.completion.json<br>TC-012023 → TD-TC-012023.step1.auth-only.json, TD-TC-012023.step2.completion.json<br>TC-012024 → TD-TC-012024.step1.auth-only.json, TD-TC-012024.step2.cancellation.json<br>TC-012025 → TD-TC-012025.step1.auth-only.json, TD-TC-012025.step2.split-tender.json<br>TC-012027 → TD-TC-012027.step1.auth-only.json, TD-TC-012027.step2.cancellation.json<br>TC-012028 → TD-TC-012028.step1.auth-only.json, TD-TC-012028.step2.cancellation.json, TD-TC-012028.step3.totals.json<br>TC-012029 → TD-TC-012029.step1.auth-only.json, TD-TC-012029.step2.completion.json, TD-TC-012029.step3.totals.json<br>TC-012030 → TD-TC-012030.step1.auth-only.json, TD-TC-012030.step2.totals.json<br>TC-012033 → TD-TC-012033.json<br>TC-012038 → TD-TC-012038.step1.auth-only.json, TD-TC-012038.step2.cancellation.json<br>TC-012039 → TD-TC-012039.step1.auth-only.json, TD-TC-012039.step2.completion.json<br>TC-012040 → TD-TC-012040.step1.auth-only.json, TD-TC-012040.step2.completion.json, TD-TC-012040.step3.reversal.json<br>TC-012041 → TD-TC-012041.step1.auth-only.json, TD-TC-012041.step2.completion.json, TD-TC-012041.step3.timeout-reversal.json<br>TC-012042 → TD-TC-012042.step1.auth-only.json, TD-TC-012042.step2.completion.json<br>TC-012043 → TD-TC-012043.step1.auth-only.json, TD-TC-012043.step2.completion.json<br>TC-012044 → TD-TC-012044.step1.auth-only.json, TD-TC-012044.step2.cancellation.json<br>TC-012045 → TD-TC-012045.step1.auth-only.json, TD-TC-012045.step2.split-tender.json<br>TC-012047 → TD-TC-012047.step1.auth-only.json, TD-TC-012047.step2.cancellation.json<br>TC-012048 → TD-TC-012048.step1.auth-only.json, TD-TC-012048.step2.cancellation.json, TD-TC-012048.step3.totals.json<br>TC-012049 → TD-TC-012049.step1.auth-only.json, TD-TC-012049.step2.completion.json, TD-TC-012049.step3.totals.json<br>TC-012050 → TD-TC-012050.step1.auth-only.json, TD-TC-012050.step2.totals.json<br>TC-012053 → TD-TC-012053.json<br>TC-012058 → TD-TC-012058.step1.auth-only.json, TD-TC-012058.step2.cancellation.json<br>TC-012059 → TD-TC-012059.step1.auth-only.json, TD-TC-012059.step2.completion.json<br>TC-012060 → TD-TC-012060.step1.auth-only.json, TD-TC-012060.step2.completion.json, TD-TC-012060.step3.reversal.json<br>TC-012061 → TD-TC-012061.step1.auth-only.json, TD-TC-012061.step2.completion.json, TD-TC-012061.step3.timeout-reversal.json<br>TC-012062 → TD-TC-012062.step1.auth-only.json, TD-TC-012062.step2.completion.json<br>TC-012063 → TD-TC-012063.step1.auth-only.json, TD-TC-012063.step2.completion.json<br>TC-012064 → TD-TC-012064.step1.auth-only.json, TD-TC-012064.step2.cancellation.json<br>TC-012065 → TD-TC-012065.step1.auth-only.json, TD-TC-012065.step2.split-tender.json<br>TC-012067 → TD-TC-012067.step1.auth-only.json, TD-TC-012067.step2.cancellation.json<br>TC-012068 → TD-TC-012068.step1.auth-only.json, TD-TC-012068.step2.cancellation.json, TD-TC-012068.step3.totals.json<br>TC-012069 → TD-TC-012069.step1.auth-only.json, TD-TC-012069.step2.completion.json, TD-TC-012069.step3.totals.json<br>TC-012070 → TD-TC-012070.step1.auth-only.json, TD-TC-012070.step2.totals.json<br>TC-012073 → TD-TC-012073.json<br>TC-012078 → TD-TC-012078.step1.auth-only.json, TD-TC-012078.step2.cancellation.json<br>TC-012079 → TD-TC-012079.step1.auth-only.json, TD-TC-012079.step2.completion.json<br>TC-012080 → TD-TC-012080.step1.auth-only.json, TD-TC-012080.step2.completion.json, TD-TC-012080.step3.reversal.json<br>TC-012081 → TD-TC-012081.step1.auth-only.json, TD-TC-012081.step2.completion.json, TD-TC-012081.step3.timeout-reversal.json<br>TC-012082 → TD-TC-012082.step1.auth-only.json, TD-TC-012082.step2.completion.json<br>TC-012083 → TD-TC-012083.step1.auth-only.json, TD-TC-012083.step2.completion.json<br>TC-012084 → TD-TC-012084.step1.auth-only.json, TD-TC-012084.step2.cancellation.json<br>TC-012085 → TD-TC-012085.step1.auth-only.json, TD-TC-012085.step2.split-tender.json<br>TC-012087 → TD-TC-012087.step1.auth-only.json, TD-TC-012087.step2.cancellation.json<br>TC-012088 → TD-TC-012088.step1.auth-only.json, TD-TC-012088.step2.cancellation.json, TD-TC-012088.step3.totals.json<br>TC-012089 → TD-TC-012089.step1.auth-only.json, TD-TC-012089.step2.completion.json, TD-TC-012089.step3.totals.json<br>TC-012090 → TD-TC-012090.step1.auth-only.json, TD-TC-012090.step2.totals.json<br>TC-012093 → TD-TC-012093.json<br>TC-012098 → TD-TC-012098.step1.auth-only.json, TD-TC-012098.step2.cancellation.json<br>TC-012099 → TD-TC-012099.step1.auth-only.json, TD-TC-012099.step2.completion.json<br>TC-012100 → TD-TC-012100.step1.auth-only.json, TD-TC-012100.step2.completion.json, TD-TC-012100.step3.reversal.json<br>TC-012101 → TD-TC-012101.step1.auth-only.json, TD-TC-012101.step2.completion.json, TD-TC-012101.step3.timeout-reversal.json<br>TC-012102 → TD-TC-012102.step1.auth-only.json, TD-TC-012102.step2.completion.json<br>TC-012103 → TD-TC-012103.step1.auth-only.json, TD-TC-012103.step2.completion.json<br>TC-012104 → TD-TC-012104.step1.auth-only.json, TD-TC-012104.step2.cancellation.json<br>TC-012105 → TD-TC-012105.step1.auth-only.json, TD-TC-012105.step2.split-tender.json<br>TC-012107 → TD-TC-012107.step1.auth-only.json, TD-TC-012107.step2.cancellation.json<br>TC-012108 → TD-TC-012108.step1.auth-only.json, TD-TC-012108.step2.cancellation.json, TD-TC-012108.step3.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012110 → TD-TC-012110.step1.auth-only.json, TD-TC-012110.step2.totals.json<br>TC-012113 → TD-TC-012113.json<br>TC-012118 → TD-TC-012118.step1.auth-only.json, TD-TC-012118.step2.cancellation.json<br>TC-012119 → TD-TC-012119.step1.auth-only.json, TD-TC-012119.step2.completion.json<br>TC-012120 → TD-TC-012120.step1.auth-only.json, TD-TC-012120.step2.completion.json, TD-TC-012120.step3.reversal.json<br>TC-012121 → TD-TC-012121.step1.auth-only.json, TD-TC-012121.step2.completion.json, TD-TC-012121.step3.timeout-reversal.json<br>TC-012122 → TD-TC-012122.step1.auth-only.json, TD-TC-012122.step2.completion.json<br>TC-012123 → TD-TC-012123.step1.auth-only.json, TD-TC-012123.step2.completion.json<br>TC-012124 → TD-TC-012124.step1.auth-only.json, TD-TC-012124.step2.cancellation.json<br>TC-012125 → TD-TC-012125.step1.auth-only.json, TD-TC-012125.step2.split-tender.json<br>TC-012127 → TD-TC-012127.step1.auth-only.json, TD-TC-012127.step2.cancellation.json<br>TC-012128 → TD-TC-012128.step1.auth-only.json, TD-TC-012128.step2.cancellation.json, TD-TC-012128.step3.totals.json<br>TC-012129 → TD-TC-012129.step1.auth-only.json, TD-TC-012129.step2.completion.json, TD-TC-012129.step3.totals.json<br>TC-012130 → TD-TC-012130.step1.auth-only.json, TD-TC-012130.step2.totals.json<br>TC-012133 → TD-TC-012133.json<br>TC-012138 → TD-TC-012138.step1.moto-auth-only.json, TD-TC-012138.step2.cancellation.json<br>TC-012139 → TD-TC-012139.step1.moto-auth-only.json, TD-TC-012139.step2.completion.json<br>TC-012141 → TD-TC-012141.step1.moto-auth-only.json, TD-TC-012141.step2.cancellation.json<br>TC-012142 → TD-TC-012142.step1.moto-auth-only.json, TD-TC-012142.step2.cancellation.json, TD-TC-012142.step3.totals.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012144 → TD-TC-012144.step1.moto-auth-only.json, TD-TC-012144.step2.totals.json<br>TC-012148 → TD-TC-012148.json<br>TC-012149 → TD-TC-012149.json<br>TC-012150 → TD-TC-012150.json<br>TC-012151 → TD-TC-012151.json<br>TC-012152 → TD-TC-012152.json<br>TC-012153 → TD-TC-012153.json<br>TC-012160 → TD-TC-012160.json<br>TC-012165 → TD-TC-012165.step1.moto-auth-only.json, TD-TC-012165.step2.cancellation.json<br>TC-012166 → TD-TC-012166.step1.moto-auth-only.json, TD-TC-012166.step2.completion.json<br>TC-012168 → TD-TC-012168.step1.moto-auth-only.json, TD-TC-012168.step2.cancellation.json<br>TC-012169 → TD-TC-012169.step1.moto-auth-only.json, TD-TC-012169.step2.cancellation.json, TD-TC-012169.step3.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012171 → TD-TC-012171.step1.moto-auth-only.json, TD-TC-012171.step2.totals.json<br>TC-012174 → TD-TC-012174.json<br>TC-012175 → TD-TC-012175.json<br>TC-012178 → TD-TC-012178.step1.return.json, TD-TC-012178.step2.void-return.json<br>TC-012180 → TD-TC-012180.step1.return.json, TD-TC-012180.step2.void-return.json, TD-TC-012180.step3.totals.json<br>TC-012181 → TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json<br>TC-012182 → TD-TC-012182.json<br>TC-012184 → TD-TC-012184.json<br>TC-012187 → TD-TC-012187.step1.return.json, TD-TC-012187.step2.void-return.json<br>TC-012189 → TD-TC-012189.step1.return.json, TD-TC-012189.step2.void-return.json, TD-TC-012189.step3.totals.json<br>TC-012190 → TD-TC-012190.step1.return.json, TD-TC-012190.step2.totals.json<br>TC-012191 → TD-TC-012191.json<br>TC-012193 → TD-TC-012193.json<br>TC-012196 → TD-TC-012196.step1.return.json, TD-TC-012196.step2.void-return.json<br>TC-012198 → TD-TC-012198.step1.return.json, TD-TC-012198.step2.void-return.json, TD-TC-012198.step3.totals.json<br>TC-012199 → TD-TC-012199.step1.return.json, TD-TC-012199.step2.totals.json<br>TC-012201 → TD-TC-012201.step1.return.json, TD-TC-012201.step2.void-return.json<br>TC-012202 → TD-TC-012202.json<br>TC-012205 → TD-TC-012205.step1.return.json, TD-TC-012205.step2.void-return.json<br>TC-012207 → TD-TC-012207.step1.return.json, TD-TC-012207.step2.void-return.json, TD-TC-012207.step3.totals.json<br>TC-012208 → TD-TC-012208.step1.return.json, TD-TC-012208.step2.totals.json<br>TC-012210 → TD-TC-012210.json<br>TC-012213 → TD-TC-012213.step1.return.json, TD-TC-012213.step2.void-return.json<br>TC-012215 → TD-TC-012215.step1.return.json, TD-TC-012215.step2.void-return.json, TD-TC-012215.step3.totals.json<br>TC-012216 → TD-TC-012216.step1.return.json, TD-TC-012216.step2.totals.json<br>TC-012218 → TD-TC-012218.json<br>TC-012221 → TD-TC-012221.step1.return.json, TD-TC-012221.step2.void-return.json<br>TC-012223 → TD-TC-012223.step1.return.json, TD-TC-012223.step2.void-return.json, TD-TC-012223.step3.totals.json<br>… and 136 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '348632195076683' has BIN 348632, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-012147.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011614** (BR1_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-011614.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`** ⚠️<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '348632195076683' has BIN 348632, which is not in the MasterCard range. ⚠️<br>• **Actual** = `348632195076683` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-011614.json line 14](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011614.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**64 TCs** (Main)<br>TC-011854 → TD-TC-011854.json<br>TC-011856 → TD-TC-011856.json<br>TC-011857 → TD-TC-011857.json<br>TC-011858 → TD-TC-011858.json<br>TC-011859 → TD-TC-011859.json<br>TC-011861 → TD-TC-011861.json<br>TC-011862 → TD-TC-011862.json<br>TC-011863 → TD-TC-011863.json<br>TC-011864 → TD-TC-011864.json<br>TC-011872 → TD-TC-011872.json<br>TC-011873 → TD-TC-011873.json<br>TC-011874 → TD-TC-011874.json<br>TC-011875 → TD-TC-011875.json<br>TC-011876 → TD-TC-011876.json<br>TC-011877 → TD-TC-011877.step1.purchase.json, TD-TC-011877.step2.reversal.json<br>TC-011878 → TD-TC-011878.step1.purchase.json, TD-TC-011878.step2.timeout-reversal.json<br>TC-011879 → TD-TC-011879.step1.purchase.json, TD-TC-011879.step2.void.json<br>TC-011880 → TD-TC-011880.step1.purchase.json, TD-TC-011880.step2.split-tender.json<br>TC-011883 → TD-TC-011883.step1.purchase.json, TD-TC-011883.step2.timeout-reversal.json<br>TC-011884 → TD-TC-011884.step1.purchase.json, TD-TC-011884.step2.timeout-reversal.json<br>TC-011885 → TD-TC-011885.step1.purchase.json, TD-TC-011885.step2.timeout-reversal.json<br>TC-011886 → TD-TC-011886.step1.purchase.json, TD-TC-011886.step2.timeout-reversal.json, TD-TC-011886.step3.timeout-reversal.json, TD-TC-011886.step4.timeout-reversal.json<br>TC-011887 → TD-TC-011887.step1.purchase.json, TD-TC-011887.step2.reversal.json, TD-TC-011887.step3.totals.json<br>TC-011888 → TD-TC-011888.step1.purchase.json, TD-TC-011888.step2.totals.json<br>TC-011889 → TD-TC-011889.json<br>TC-011890 → TD-TC-011890.json<br>TC-011893 → TD-TC-011893.json<br>TC-011894 → TD-TC-011894.json<br>TC-011895 → TD-TC-011895.json<br>TC-011950 → TD-TC-011950.json<br>TC-011955 → TD-TC-011955.json<br>TC-011956 → TD-TC-011956.step1.moto-purchase.json, TD-TC-011956.step2.moto-reversal.json<br>TC-011957 → TD-TC-011957.step1.moto-purchase.json, TD-TC-011957.step2.timeout-reversal.json<br>TC-011960 → TD-TC-011960.step1.moto-purchase.json, TD-TC-011960.step2.timeout-reversal.json<br>TC-011961 → TD-TC-011961.step1.moto-purchase.json, TD-TC-011961.step2.moto-reversal.json, TD-TC-011961.step3.totals.json<br>TC-011962 → TD-TC-011962.step1.moto-purchase.json, TD-TC-011962.step2.totals.json<br>TC-011964 → TD-TC-011964.json<br>TC-012093 → TD-TC-012093.json<br>TC-012098 → TD-TC-012098.step1.auth-only.json, TD-TC-012098.step2.cancellation.json<br>TC-012099 → TD-TC-012099.step1.auth-only.json, TD-TC-012099.step2.completion.json<br>TC-012100 → TD-TC-012100.step1.auth-only.json, TD-TC-012100.step2.completion.json, TD-TC-012100.step3.reversal.json<br>TC-012101 → TD-TC-012101.step1.auth-only.json, TD-TC-012101.step2.completion.json, TD-TC-012101.step3.timeout-reversal.json<br>TC-012102 → TD-TC-012102.step1.auth-only.json, TD-TC-012102.step2.completion.json<br>TC-012103 → TD-TC-012103.step1.auth-only.json, TD-TC-012103.step2.completion.json<br>TC-012104 → TD-TC-012104.step1.auth-only.json, TD-TC-012104.step2.cancellation.json<br>TC-012105 → TD-TC-012105.step1.auth-only.json, TD-TC-012105.step2.split-tender.json<br>TC-012107 → TD-TC-012107.step1.auth-only.json, TD-TC-012107.step2.cancellation.json<br>TC-012108 → TD-TC-012108.step1.auth-only.json, TD-TC-012108.step2.cancellation.json, TD-TC-012108.step3.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012110 → TD-TC-012110.step1.auth-only.json, TD-TC-012110.step2.totals.json<br>TC-012160 → TD-TC-012160.json<br>TC-012165 → TD-TC-012165.step1.moto-auth-only.json, TD-TC-012165.step2.cancellation.json<br>TC-012166 → TD-TC-012166.step1.moto-auth-only.json, TD-TC-012166.step2.completion.json<br>TC-012168 → TD-TC-012168.step1.moto-auth-only.json, TD-TC-012168.step2.cancellation.json<br>TC-012169 → TD-TC-012169.step1.moto-auth-only.json, TD-TC-012169.step2.cancellation.json, TD-TC-012169.step3.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012171 → TD-TC-012171.step1.moto-auth-only.json, TD-TC-012171.step2.totals.json<br>TC-012174 → TD-TC-012174.json<br>TC-012226 → TD-TC-012226.json<br>TC-012229 → TD-TC-012229.step1.return.json, TD-TC-012229.step2.void-return.json<br>TC-012231 → TD-TC-012231.step1.return.json, TD-TC-012231.step2.void-return.json, TD-TC-012231.step3.totals.json<br>TC-012232 → TD-TC-012232.step1.return.json, TD-TC-012232.step2.totals.json<br>TC-012262 → TD-TC-012262.json<br>TC-012263 → TD-TC-012263.step1.balance-inquiry.json, TD-TC-012263.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `071`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`344785841368187`**<br>• **Card Discretionary Block Data** = **`0329`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`118541`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-011854.json line 27](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011854.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-011647 → TD-TC-011647.step1.purchase.json, TD-TC-011647.step2.totals.json<br>TC-011691 → TD-TC-011691.step1.purchase.json, TD-TC-011691.step2.totals.json<br>TC-011732 → TD-TC-011732.step1.purchase.json, TD-TC-011732.step2.totals.json<br>TC-011771 → TD-TC-011771.step1.purchase.json, TD-TC-011771.step2.totals.json<br>TC-011809 → TD-TC-011809.step1.purchase.json, TD-TC-011809.step2.totals.json<br>TC-011848 → TD-TC-011848.step1.purchase.json, TD-TC-011848.step2.totals.json<br>TC-011888 → TD-TC-011888.step1.purchase.json, TD-TC-011888.step2.totals.json<br>TC-011930 → TD-TC-011930.step1.purchase.json, TD-TC-011930.step2.totals.json<br>TC-011948 → TD-TC-011948.step1.moto-purchase.json, TD-TC-011948.step2.totals.json<br>TC-011962 → TD-TC-011962.step1.moto-purchase.json, TD-TC-011962.step2.totals.json<br>TC-011983 → TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completion.json, TD-TC-011983.step3.totals.json<br>TC-011984 → TD-TC-011984.step1.auth-only.json, TD-TC-011984.step2.totals.json<br>TC-012006 → TD-TC-012006.step1.auth-only.json, TD-TC-012006.step2.completion.json, TD-TC-012006.step3.totals.json<br>TC-012007 → TD-TC-012007.step1.auth-only.json, TD-TC-012007.step2.totals.json<br>TC-012029 → TD-TC-012029.step1.auth-only.json, TD-TC-012029.step2.completion.json, TD-TC-012029.step3.totals.json<br>TC-012030 → TD-TC-012030.step1.auth-only.json, TD-TC-012030.step2.totals.json<br>TC-012049 → TD-TC-012049.step1.auth-only.json, TD-TC-012049.step2.completion.json, TD-TC-012049.step3.totals.json<br>TC-012050 → TD-TC-012050.step1.auth-only.json, TD-TC-012050.step2.totals.json<br>TC-012069 → TD-TC-012069.step1.auth-only.json, TD-TC-012069.step2.completion.json, TD-TC-012069.step3.totals.json<br>TC-012070 → TD-TC-012070.step1.auth-only.json, TD-TC-012070.step2.totals.json<br>TC-012089 → TD-TC-012089.step1.auth-only.json, TD-TC-012089.step2.completion.json, TD-TC-012089.step3.totals.json<br>TC-012090 → TD-TC-012090.step1.auth-only.json, TD-TC-012090.step2.totals.json<br>TC-012109 → TD-TC-012109.step1.auth-only.json, TD-TC-012109.step2.completion.json, TD-TC-012109.step3.totals.json<br>TC-012110 → TD-TC-012110.step1.auth-only.json, TD-TC-012110.step2.totals.json<br>TC-012129 → TD-TC-012129.step1.auth-only.json, TD-TC-012129.step2.completion.json, TD-TC-012129.step3.totals.json<br>TC-012130 → TD-TC-012130.step1.auth-only.json, TD-TC-012130.step2.totals.json<br>TC-012143 → TD-TC-012143.step1.moto-auth-only.json, TD-TC-012143.step2.completion.json, TD-TC-012143.step3.totals.json<br>TC-012144 → TD-TC-012144.step1.moto-auth-only.json, TD-TC-012144.step2.totals.json<br>TC-012170 → TD-TC-012170.step1.moto-auth-only.json, TD-TC-012170.step2.completion.json, TD-TC-012170.step3.totals.json<br>TC-012171 → TD-TC-012171.step1.moto-auth-only.json, TD-TC-012171.step2.totals.json<br>TC-012180 → TD-TC-012180.step1.return.json, TD-TC-012180.step2.void-return.json, TD-TC-012180.step3.totals.json<br>TC-012181 → TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json<br>TC-012189 → TD-TC-012189.step1.return.json, TD-TC-012189.step2.void-return.json, TD-TC-012189.step3.totals.json<br>TC-012190 → TD-TC-012190.step1.return.json, TD-TC-012190.step2.totals.json<br>TC-012198 → TD-TC-012198.step1.return.json, TD-TC-012198.step2.void-return.json, TD-TC-012198.step3.totals.json<br>TC-012199 → TD-TC-012199.step1.return.json, TD-TC-012199.step2.totals.json<br>TC-012207 → TD-TC-012207.step1.return.json, TD-TC-012207.step2.void-return.json, TD-TC-012207.step3.totals.json<br>TC-012208 → TD-TC-012208.step1.return.json, TD-TC-012208.step2.totals.json<br>TC-012215 → TD-TC-012215.step1.return.json, TD-TC-012215.step2.void-return.json, TD-TC-012215.step3.totals.json<br>TC-012216 → TD-TC-012216.step1.return.json, TD-TC-012216.step2.totals.json<br>TC-012223 → TD-TC-012223.step1.return.json, TD-TC-012223.step2.void-return.json, TD-TC-012223.step3.totals.json<br>TC-012224 → TD-TC-012224.step1.return.json, TD-TC-012224.step2.totals.json<br>TC-012231 → TD-TC-012231.step1.return.json, TD-TC-012231.step2.void-return.json, TD-TC-012231.step3.totals.json<br>TC-012232 → TD-TC-012232.step1.return.json, TD-TC-012232.step2.totals.json<br>TC-012239 → TD-TC-012239.step1.return.json, TD-TC-012239.step2.void-return.json, TD-TC-012239.step3.totals.json<br>TC-012240 → TD-TC-012240.step1.return.json, TD-TC-012240.step2.totals.json<br>TC-012243 → TD-TC-012243.step1.balance-inquiry.json, TD-TC-012243.step2.totals.json<br>TC-012247 → TD-TC-012247.step1.balance-inquiry.json, TD-TC-012247.step2.totals.json<br>TC-012251 → TD-TC-012251.step1.balance-inquiry.json, TD-TC-012251.step2.totals.json<br>TC-012254 → TD-TC-012254.step1.balance-inquiry.json, TD-TC-012254.step2.totals.json<br>TC-012257 → TD-TC-012257.step1.balance-inquiry.json, TD-TC-012257.step2.totals.json<br>TC-012260 → TD-TC-012260.step1.balance-inquiry.json, TD-TC-012260.step2.totals.json<br>TC-012263 → TD-TC-012263.step1.balance-inquiry.json, TD-TC-012263.step2.totals.json<br>TC-012266 → TD-TC-012266.step1.balance-inquiry.json, TD-TC-012266.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'TE  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011647** (BR1_TS1_TC37)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-011647.step1.purchase.json`, `TD-TC-011647.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011647.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`347566328341146`**<br>• **Card Discretionary Block Data** = **`270620159334708`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116471`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011647.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`QDO3WYV9`**<br>• **Software Version** = **`5XAJ7QB5`**<br>• **Firmware Version** = **`CH96BYQI`**<br>• **Sequence Number** = **`116472`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`TE  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'TE  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `TE  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-011647.step2.totals.json line 20](<../../../../30_11_11_full_run/american_express_credit/test_data/TD-TC-011647.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**290 TCs** (Main)<br>TC-011637 → TD-TC-011637.step1.purchase.json, TD-TC-011637.step2.timeout-reversal.json<br>TC-011638 → TD-TC-011638.step1.purchase.json, TD-TC-011638.step2.void.json<br>TC-011640 → TD-TC-011640.step1.purchase.json, TD-TC-011640.step2.timeout-reversal.json, TD-TC-011640.step3.timeout-reversal.json<br>TC-011642 → TD-TC-011642.step1.purchase.json, TD-TC-011642.step2.timeout-reversal.json<br>TC-011643 → TD-TC-011643.step1.purchase.json, TD-TC-011643.step2.timeout-reversal.json<br>TC-011644 → TD-TC-011644.step1.purchase.json, TD-TC-011644.step2.timeout-reversal.json<br>TC-011645 → TD-TC-011645.step1.purchase.json, TD-TC-011645.step2.timeout-reversal.json, TD-TC-011645.step3.timeout-reversal.json, TD-TC-011645.step4.timeout-reversal.json<br>TC-011646 → TD-TC-011646.step1.purchase.json, TD-TC-011646.step2.reversal.json, TD-TC-011646.step3.totals.json<br>TC-011680 → TD-TC-011680.step1.purchase.json, TD-TC-011680.step2.reversal.json<br>TC-011681 → TD-TC-011681.step1.purchase.json, TD-TC-011681.step2.timeout-reversal.json<br>TC-011682 → TD-TC-011682.step1.purchase.json, TD-TC-011682.step2.void.json<br>TC-011684 → TD-TC-011684.step1.purchase.json, TD-TC-011684.step2.timeout-reversal.json, TD-TC-011684.step3.timeout-reversal.json<br>TC-011686 → TD-TC-011686.step1.purchase.json, TD-TC-011686.step2.timeout-reversal.json<br>TC-011687 → TD-TC-011687.step1.purchase.json, TD-TC-011687.step2.timeout-reversal.json<br>TC-011688 → TD-TC-011688.step1.purchase.json, TD-TC-011688.step2.timeout-reversal.json<br>TC-011689 → TD-TC-011689.step1.purchase.json, TD-TC-011689.step2.timeout-reversal.json, TD-TC-011689.step3.timeout-reversal.json, TD-TC-011689.step4.timeout-reversal.json<br>TC-011690 → TD-TC-011690.step1.purchase.json, TD-TC-011690.step2.reversal.json, TD-TC-011690.step3.totals.json<br>TC-011698 → TD-TC-011698.step1.purchase.json, TD-TC-011698.step2.reversal.json<br>TC-011721 → TD-TC-011721.step1.purchase.json, TD-TC-011721.step2.reversal.json<br>TC-011722 → TD-TC-011722.step1.purchase.json, TD-TC-011722.step2.timeout-reversal.json<br>TC-011723 → TD-TC-011723.step1.purchase.json, TD-TC-011723.step2.void.json<br>TC-011725 → TD-TC-011725.step1.purchase.json, TD-TC-011725.step2.timeout-reversal.json, TD-TC-011725.step3.timeout-reversal.json<br>TC-011727 → TD-TC-011727.step1.purchase.json, TD-TC-011727.step2.timeout-reversal.json<br>TC-011728 → TD-TC-011728.step1.purchase.json, TD-TC-011728.step2.timeout-reversal.json<br>TC-011729 → TD-TC-011729.step1.purchase.json, TD-TC-011729.step2.timeout-reversal.json<br>TC-011730 → TD-TC-011730.step1.purchase.json, TD-TC-011730.step2.timeout-reversal.json, TD-TC-011730.step3.timeout-reversal.json, TD-TC-011730.step4.timeout-reversal.json<br>TC-011731 → TD-TC-011731.step1.purchase.json, TD-TC-011731.step2.reversal.json, TD-TC-011731.step3.totals.json<br>TC-011737 → TD-TC-011737.json<br>TC-011760 → TD-TC-011760.step1.purchase.json, TD-TC-011760.step2.reversal.json<br>TC-011761 → TD-TC-011761.step1.purchase.json, TD-TC-011761.step2.timeout-reversal.json<br>TC-011762 → TD-TC-011762.step1.purchase.json, TD-TC-011762.step2.void.json<br>TC-011764 → TD-TC-011764.step1.purchase.json, TD-TC-011764.step2.timeout-reversal.json, TD-TC-011764.step3.timeout-reversal.json<br>TC-011766 → TD-TC-011766.step1.purchase.json, TD-TC-011766.step2.timeout-reversal.json<br>TC-011767 → TD-TC-011767.step1.purchase.json, TD-TC-011767.step2.timeout-reversal.json<br>TC-011768 → TD-TC-011768.step1.purchase.json, TD-TC-011768.step2.timeout-reversal.json<br>TC-011769 → TD-TC-011769.step1.purchase.json, TD-TC-011769.step2.timeout-reversal.json, TD-TC-011769.step3.timeout-reversal.json, TD-TC-011769.step4.timeout-reversal.json<br>TC-011770 → TD-TC-011770.step1.purchase.json, TD-TC-011770.step2.reversal.json, TD-TC-011770.step3.totals.json<br>TC-011798 → TD-TC-011798.step1.purchase.json, TD-TC-011798.step2.reversal.json<br>TC-011799 → TD-TC-011799.step1.purchase.json, TD-TC-011799.step2.timeout-reversal.json<br>TC-011800 → TD-TC-011800.step1.purchase.json, TD-TC-011800.step2.void.json<br>TC-011802 → TD-TC-011802.step1.purchase.json, TD-TC-011802.step2.timeout-reversal.json, TD-TC-011802.step3.timeout-reversal.json<br>TC-011804 → TD-TC-011804.step1.purchase.json, TD-TC-011804.step2.timeout-reversal.json<br>TC-011805 → TD-TC-011805.step1.purchase.json, TD-TC-011805.step2.timeout-reversal.json<br>TC-011806 → TD-TC-011806.step1.purchase.json, TD-TC-011806.step2.timeout-reversal.json<br>TC-011807 → TD-TC-011807.step1.purchase.json, TD-TC-011807.step2.timeout-reversal.json, TD-TC-011807.step3.timeout-reversal.json, TD-TC-011807.step4.timeout-reversal.json<br>TC-011808 → TD-TC-011808.step1.purchase.json, TD-TC-011808.step2.reversal.json, TD-TC-011808.step3.totals.json<br>TC-011837 → TD-TC-011837.step1.purchase.json, TD-TC-011837.step2.reversal.json<br>TC-011838 → TD-TC-011838.step1.purchase.json, TD-TC-011838.step2.timeout-reversal.json<br>TC-011839 → TD-TC-011839.step1.purchase.json, TD-TC-011839.step2.void.json<br>TC-011841 → TD-TC-011841.step1.purchase.json, TD-TC-011841.step2.timeout-reversal.json, TD-TC-011841.step3.timeout-reversal.json<br>TC-011843 → TD-TC-011843.step1.purchase.json, TD-TC-011843.step2.timeout-reversal.json<br>TC-011844 → TD-TC-011844.step1.purchase.json, TD-TC-011844.step2.timeout-reversal.json<br>TC-011845 → TD-TC-011845.step1.purchase.json, TD-TC-011845.step2.timeout-reversal.json<br>TC-011846 → TD-TC-011846.step1.purchase.json, TD-TC-011846.step2.timeout-reversal.json, TD-TC-011846.step3.timeout-reversal.json, TD-TC-011846.step4.timeout-reversal.json<br>TC-011847 → TD-TC-011847.step1.purchase.json, TD-TC-011847.step2.reversal.json, TD-TC-011847.step3.totals.json<br>TC-011877 → TD-TC-011877.step1.purchase.json, TD-TC-011877.step2.reversal.json<br>TC-011878 → TD-TC-011878.step1.purchase.json, TD-TC-011878.step2.timeout-reversal.json<br>TC-011879 → TD-TC-011879.step1.purchase.json, TD-TC-011879.step2.void.json<br>TC-011881 → TD-TC-011881.step1.purchase.json, TD-TC-011881.step2.timeout-reversal.json, TD-TC-011881.step3.timeout-reversal.json<br>TC-011883 → TD-TC-011883.step1.purchase.json, TD-TC-011883.step2.timeout-reversal.json<br>TC-011884 → TD-TC-011884.step1.purchase.json, TD-TC-011884.step2.timeout-reversal.json<br>TC-011885 → TD-TC-011885.step1.purchase.json, TD-TC-011885.step2.timeout-reversal.json<br>TC-011886 → TD-TC-011886.step1.purchase.json, TD-TC-011886.step2.timeout-reversal.json, TD-TC-011886.step3.timeout-reversal.json, TD-TC-011886.step4.timeout-reversal.json<br>TC-011887 → TD-TC-011887.step1.purchase.json, TD-TC-011887.step2.reversal.json, TD-TC-011887.step3.totals.json<br>TC-011919 → TD-TC-011919.step1.purchase.json, TD-TC-011919.step2.reversal.json<br>TC-011920 → TD-TC-011920.step1.purchase.json, TD-TC-011920.step2.timeout-reversal.json<br>TC-011921 → TD-TC-011921.step1.purchase.json, TD-TC-011921.step2.void.json<br>TC-011923 → TD-TC-011923.step1.purchase.json, TD-TC-011923.step2.timeout-reversal.json, TD-TC-011923.step3.timeout-reversal.json<br>TC-011925 → TD-TC-011925.step1.purchase.json, TD-TC-011925.step2.timeout-reversal.json<br>TC-011926 → TD-TC-011926.step1.purchase.json, TD-TC-011926.step2.timeout-reversal.json<br>TC-011927 → TD-TC-011927.step1.purchase.json, TD-TC-011927.step2.timeout-reversal.json<br>TC-011928 → TD-TC-011928.step1.purchase.json, TD-TC-011928.step2.timeout-reversal.json, TD-TC-011928.step3.timeout-reversal.json, TD-TC-011928.step4.timeout-reversal.json<br>TC-011929 → TD-TC-011929.step1.purchase.json, TD-TC-011929.step2.reversal.json, TD-TC-011929.step3.totals.json<br>TC-011935 → TD-TC-011935.step1.moto-purchase.json, TD-TC-011935.step2.moto-reversal.json<br>TC-011942 → TD-TC-011942.step1.moto-purchase.json, TD-TC-011942.step2.moto-reversal.json<br>TC-011943 → TD-TC-011943.step1.moto-purchase.json, TD-TC-011943.step2.timeout-reversal.json<br>TC-011944 → TD-TC-011944.step1.moto-purchase.json, TD-TC-011944.step2.moto-reversal.json, TD-TC-011944.step3.moto-reversal.json<br>TC-011945 → TD-TC-011945.step1.moto-purchase.json, TD-TC-011945.step2.timeout-reversal.json, TD-TC-011945.step3.timeout-reversal.json<br>TC-011946 → TD-TC-011946.step1.moto-purchase.json, TD-TC-011946.step2.timeout-reversal.json<br>TC-011947 → TD-TC-011947.step1.moto-purchase.json, TD-TC-011947.step2.moto-reversal.json, TD-TC-011947.step3.totals.json<br>TC-011956 → TD-TC-011956.step1.moto-purchase.json, TD-TC-011956.step2.moto-reversal.json<br>TC-011957 → TD-TC-011957.step1.moto-purchase.json, TD-TC-011957.step2.timeout-reversal.json<br>TC-011958 → TD-TC-011958.step1.moto-purchase.json, TD-TC-011958.step2.moto-reversal.json, TD-TC-011958.step3.moto-reversal.json<br>TC-011959 → TD-TC-011959.step1.moto-purchase.json, TD-TC-011959.step2.timeout-reversal.json, TD-TC-011959.step3.timeout-reversal.json<br>TC-011960 → TD-TC-011960.step1.moto-purchase.json, TD-TC-011960.step2.timeout-reversal.json<br>TC-011961 → TD-TC-011961.step1.moto-purchase.json, TD-TC-011961.step2.moto-reversal.json, TD-TC-011961.step3.totals.json<br>TC-011970 → TD-TC-011970.step1.auth-only.json, TD-TC-011970.step2.cancellation.json<br>TC-011972 → TD-TC-011972.step1.auth-only.json, TD-TC-011972.step2.completion.json, TD-TC-011972.step3.reversal.json<br>TC-011973 → TD-TC-011973.step1.auth-only.json, TD-TC-011973.step2.completion.json, TD-TC-011973.step3.timeout-reversal.json<br>TC-011976 → TD-TC-011976.step1.auth-only.json, TD-TC-011976.step2.cancellation.json<br>TC-011980 → TD-TC-011980.step1.auth-only.json, TD-TC-011980.step2.cancellation.json, TD-TC-011980.step3.cancellation.json<br>TC-011981 → TD-TC-011981.step1.auth-only.json, TD-TC-011981.step2.cancellation.json<br>TC-011982 → TD-TC-011982.step1.auth-only.json, TD-TC-011982.step2.cancellation.json, TD-TC-011982.step3.totals.json<br>TC-011993 → TD-TC-011993.step1.auth-only.json, TD-TC-011993.step2.cancellation.json<br>TC-011995 → TD-TC-011995.step1.auth-only.json, TD-TC-011995.step2.completion.json, TD-TC-011995.step3.reversal.json<br>TC-011996 → TD-TC-011996.step1.auth-only.json, TD-TC-011996.step2.completion.json, TD-TC-011996.step3.timeout-reversal.json<br>TC-011999 → TD-TC-011999.step1.auth-only.json, TD-TC-011999.step2.cancellation.json<br>TC-012003 → TD-TC-012003.step1.auth-only.json, TD-TC-012003.step2.cancellation.json, TD-TC-012003.step3.cancellation.json<br>TC-012004 → TD-TC-012004.step1.auth-only.json, TD-TC-012004.step2.cancellation.json<br>TC-012005 → TD-TC-012005.step1.auth-only.json, TD-TC-012005.step2.cancellation.json, TD-TC-012005.step3.totals.json<br>TC-012011 → TD-TC-012011.step1.auth-only.json, TD-TC-012011.step2.cancellation.json<br>TC-012018 → TD-TC-012018.step1.auth-only.json, TD-TC-012018.step2.cancellation.json<br>TC-012020 → TD-TC-012020.step1.auth-only.json, TD-TC-012020.step2.completion.json, TD-TC-012020.step3.reversal.json<br>TC-012021 → TD-TC-012021.step1.auth-only.json, TD-TC-012021.step2.completion.json, TD-TC-012021.step3.timeout-reversal.json<br>TC-012024 → TD-TC-012024.step1.auth-only.json, TD-TC-012024.step2.cancellation.json<br>TC-012026 → TD-TC-012026.step1.auth-only.json, TD-TC-012026.step2.cancellation.json, TD-TC-012026.step3.cancellation.json<br>TC-012027 → TD-TC-012027.step1.auth-only.json, TD-TC-012027.step2.cancellation.json<br>TC-012028 → TD-TC-012028.step1.auth-only.json, TD-TC-012028.step2.cancellation.json, TD-TC-012028.step3.totals.json<br>TC-012038 → TD-TC-012038.step1.auth-only.json, TD-TC-012038.step2.cancellation.json<br>TC-012040 → TD-TC-012040.step1.auth-only.json, TD-TC-012040.step2.completion.json, TD-TC-012040.step3.reversal.json<br>TC-012041 → TD-TC-012041.step1.auth-only.json, TD-TC-012041.step2.completion.json, TD-TC-012041.step3.timeout-reversal.json<br>TC-012044 → TD-TC-012044.step1.auth-only.json, TD-TC-012044.step2.cancellation.json<br>TC-012046 → TD-TC-012046.step1.auth-only.json, TD-TC-012046.step2.cancellation.json, TD-TC-012046.step3.cancellation.json<br>TC-012047 → TD-TC-012047.step1.auth-only.json, TD-TC-012047.step2.cancellation.json<br>TC-012048 → TD-TC-012048.step1.auth-only.json, TD-TC-012048.step2.cancellation.json, TD-TC-012048.step3.totals.json<br>TC-012058 → TD-TC-012058.step1.auth-only.json, TD-TC-012058.step2.cancellation.json<br>TC-012060 → TD-TC-012060.step1.auth-only.json, TD-TC-012060.step2.completion.json, TD-TC-012060.step3.reversal.json<br>TC-012061 → TD-TC-012061.step1.auth-only.json, TD-TC-012061.step2.completion.json, TD-TC-012061.step3.timeout-reversal.json<br>TC-012064 → TD-TC-012064.step1.auth-only.json, TD-TC-012064.step2.cancellation.json<br>TC-012066 → TD-TC-012066.step1.auth-only.json, TD-TC-012066.step2.cancellation.json, TD-TC-012066.step3.cancellation.json<br>TC-012067 → TD-TC-012067.step1.auth-only.json, TD-TC-012067.step2.cancellation.json<br>TC-012068 → TD-TC-012068.step1.auth-only.json, TD-TC-012068.step2.cancellation.json, TD-TC-012068.step3.totals.json<br>TC-012078 → TD-TC-012078.step1.auth-only.json, TD-TC-012078.step2.cancellation.json<br>TC-012080 → TD-TC-012080.step1.auth-only.json, TD-TC-012080.step2.completion.json, TD-TC-012080.step3.reversal.json<br>TC-012081 → TD-TC-012081.step1.auth-only.json, TD-TC-012081.step2.completion.json, TD-TC-012081.step3.timeout-reversal.json<br>TC-012084 → TD-TC-012084.step1.auth-only.json, TD-TC-012084.step2.cancellation.json<br>TC-012086 → TD-TC-012086.step1.auth-only.json, TD-TC-012086.step2.cancellation.json, TD-TC-012086.step3.cancellation.json<br>TC-012087 → TD-TC-012087.step1.auth-only.json, TD-TC-012087.step2.cancellation.json<br>TC-012088 → TD-TC-012088.step1.auth-only.json, TD-TC-012088.step2.cancellation.json, TD-TC-012088.step3.totals.json<br>TC-012098 → TD-TC-012098.step1.auth-only.json, TD-TC-012098.step2.cancellation.json<br>TC-012100 → TD-TC-012100.step1.auth-only.json, TD-TC-012100.step2.completion.json, TD-TC-012100.step3.reversal.json<br>TC-012101 → TD-TC-012101.step1.auth-only.json, TD-TC-012101.step2.completion.json, TD-TC-012101.step3.timeout-reversal.json<br>TC-012104 → TD-TC-012104.step1.auth-only.json, TD-TC-012104.step2.cancellation.json<br>TC-012106 → TD-TC-012106.step1.auth-only.json, TD-TC-012106.step2.cancellation.json, TD-TC-012106.step3.cancellation.json<br>TC-012107 → TD-TC-012107.step1.auth-only.json, TD-TC-012107.step2.cancellation.json<br>TC-012108 → TD-TC-012108.step1.auth-only.json, TD-TC-012108.step2.cancellation.json, TD-TC-012108.step3.totals.json<br>TC-012118 → TD-TC-012118.step1.auth-only.json, TD-TC-012118.step2.cancellation.json<br>TC-012120 → TD-TC-012120.step1.auth-only.json, TD-TC-012120.step2.completion.json, TD-TC-012120.step3.reversal.json<br>TC-012121 → TD-TC-012121.step1.auth-only.json, TD-TC-012121.step2.completion.json, TD-TC-012121.step3.timeout-reversal.json<br>TC-012124 → TD-TC-012124.step1.auth-only.json, TD-TC-012124.step2.cancellation.json<br>TC-012126 → TD-TC-012126.step1.auth-only.json, TD-TC-012126.step2.cancellation.json, TD-TC-012126.step3.cancellation.json<br>TC-012127 → TD-TC-012127.step1.auth-only.json, TD-TC-012127.step2.cancellation.json<br>TC-012128 → TD-TC-012128.step1.auth-only.json, TD-TC-012128.step2.cancellation.json, TD-TC-012128.step3.totals.json<br>TC-012138 → TD-TC-012138.step1.moto-auth-only.json, TD-TC-012138.step2.cancellation.json<br>TC-012140 → TD-TC-012140.step1.moto-auth-only.json, TD-TC-012140.step2.cancellation.json, TD-TC-012140.step3.cancellation.json<br>TC-012141 → TD-TC-012141.step1.moto-auth-only.json, TD-TC-012141.step2.cancellation.json<br>TC-012142 → TD-TC-012142.step1.moto-auth-only.json, TD-TC-012142.step2.cancellation.json, TD-TC-012142.step3.totals.json<br>TC-012147 → TD-TC-012147.json<br>TC-012148 → TD-TC-012148.json<br>TC-012149 → TD-TC-012149.json<br>TC-012150 → TD-TC-012150.json<br>TC-012151 → TD-TC-012151.json<br>TC-012152 → TD-TC-012152.json<br>TC-012153 → TD-TC-012153.json<br>TC-012165 → TD-TC-012165.step1.moto-auth-only.json, TD-TC-012165.step2.cancellation.json<br>TC-012167 → TD-TC-012167.step1.moto-auth-only.json, TD-TC-012167.step2.cancellation.json, TD-TC-012167.step3.cancellation.json<br>TC-012168 → TD-TC-012168.step1.moto-auth-only.json, TD-TC-012168.step2.cancellation.json<br>TC-012169 → TD-TC-012169.step1.moto-auth-only.json, TD-TC-012169.step2.cancellation.json, TD-TC-012169.step3.totals.json<br>TC-012175 → TD-TC-012175.json<br>TC-012176 → TD-TC-012176.step1.return.json, TD-TC-012176.step2.void-return.json<br>TC-012177 → TD-TC-012177.step1.return.json, TD-TC-012177.step2.void-return.json<br>TC-012178 → TD-TC-012178.step1.return.json, TD-TC-012178.step2.void-return.json<br>TC-012179 → TD-TC-012179.step1.return.json, TD-TC-012179.step2.void-return.json, TD-TC-012179.step3.void-return.json<br>TC-012180 → TD-TC-012180.step1.return.json, TD-TC-012180.step2.void-return.json, TD-TC-012180.step3.totals.json<br>TC-012181 → TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json<br>TC-012182 → TD-TC-012182.json<br>TC-012184 → TD-TC-012184.json<br>TC-012185 → TD-TC-012185.step1.return.json, TD-TC-012185.step2.void-return.json<br>TC-012186 → TD-TC-012186.step1.return.json, TD-TC-012186.step2.void-return.json<br>TC-012187 → TD-TC-012187.step1.return.json, TD-TC-012187.step2.void-return.json<br>TC-012188 → TD-TC-012188.step1.return.json, TD-TC-012188.step2.void-return.json, TD-TC-012188.step3.void-return.json<br>TC-012189 → TD-TC-012189.step1.return.json, TD-TC-012189.step2.void-return.json, TD-TC-012189.step3.totals.json<br>TC-012190 → TD-TC-012190.step1.return.json, TD-TC-012190.step2.totals.json<br>TC-012191 → TD-TC-012191.json<br>TC-012193 → TD-TC-012193.json<br>TC-012194 → TD-TC-012194.step1.return.json, TD-TC-012194.step2.void-return.json<br>TC-012195 → TD-TC-012195.step1.return.json, TD-TC-012195.step2.void-return.json<br>TC-012196 → TD-TC-012196.step1.return.json, TD-TC-012196.step2.void-return.json<br>TC-012197 → TD-TC-012197.step1.return.json, TD-TC-012197.step2.void-return.json, TD-TC-012197.step3.void-return.json<br>TC-012198 → TD-TC-012198.step1.return.json, TD-TC-012198.step2.void-return.json, TD-TC-012198.step3.totals.json<br>TC-012199 → TD-TC-012199.step1.return.json, TD-TC-012199.step2.totals.json<br>TC-012201 → TD-TC-012201.step1.return.json, TD-TC-012201.step2.void-return.json<br>TC-012202 → TD-TC-012202.json<br>TC-012203 → TD-TC-012203.step1.return.json, TD-TC-012203.step2.void-return.json<br>TC-012204 → TD-TC-012204.step1.return.json, TD-TC-012204.step2.void-return.json<br>TC-012205 → TD-TC-012205.step1.return.json, TD-TC-012205.step2.void-return.json<br>TC-012206 → TD-TC-012206.step1.return.json, TD-TC-012206.step2.void-return.json, TD-TC-012206.step3.void-return.json<br>TC-012207 → TD-TC-012207.step1.return.json, TD-TC-012207.step2.void-return.json, TD-TC-012207.step3.totals.json<br>TC-012208 → TD-TC-012208.step1.return.json, TD-TC-012208.step2.totals.json<br>TC-012210 → TD-TC-012210.json<br>TC-012211 → TD-TC-012211.step1.return.json, TD-TC-012211.step2.void-return.json<br>TC-012212 → TD-TC-012212.step1.return.json, TD-TC-012212.step2.void-return.json<br>TC-012213 → TD-TC-012213.step1.return.json, TD-TC-012213.step2.void-return.json<br>TC-012214 → TD-TC-012214.step1.return.json, TD-TC-012214.step2.void-return.json, TD-TC-012214.step3.void-return.json<br>TC-012215 → TD-TC-012215.step1.return.json, TD-TC-012215.step2.void-return.json, TD-TC-012215.step3.totals.json<br>TC-012216 → TD-TC-012216.step1.return.json, TD-TC-012216.step2.totals.json<br>TC-012218 → TD-TC-012218.json<br>TC-012219 → TD-TC-012219.step1.return.json, TD-TC-012219.step2.void-return.json<br>TC-012220 → TD-TC-012220.step1.return.json, TD-TC-012220.step2.void-return.json<br>TC-012221 → TD-TC-012221.step1.return.json, TD-TC-012221.step2.void-return.json<br>TC-012222 → TD-TC-012222.step1.return.json, TD-TC-012222.step2.void-return.json, TD-TC-012222.step3.void-return.json<br>TC-012223 → TD-TC-012223.step1.return.json, TD-TC-012223.step2.void-return.json, TD-TC-012223.step3.totals.json<br>TC-012224 → TD-TC-012224.step1.return.json, TD-TC-012224.step2.totals.json<br>TC-012226 → TD-TC-012226.json<br>TC-012227 → TD-TC-012227.step1.return.json, TD-TC-012227.step2.void-return.json<br>TC-012228 → TD-TC-012228.step1.return.json, TD-TC-012228.step2.void-return.json<br>TC-012229 → TD-TC-012229.step1.return.json, TD-TC-012229.step2.void-return.json<br>TC-012230 → TD-TC-012230.step1.return.json, TD-TC-012230.step2.void-return.json, TD-TC-012230.step3.void-return.json<br>TC-012231 → TD-TC-012231.step1.return.json, TD-TC-012231.step2.void-return.json, TD-TC-012231.step3.totals.json<br>TC-012232 → TD-TC-012232.step1.return.json, TD-TC-012232.step2.totals.json<br>TC-012234 → TD-TC-012234.json<br>TC-012235 → TD-TC-012235.step1.return.json, TD-TC-012235.step2.void-return.json<br>TC-012236 → TD-TC-012236.step1.return.json, TD-TC-012236.step2.void-return.json<br>TC-012237 → TD-TC-012237.step1.return.json, TD-TC-012237.step2.void-return.json<br>TC-012238 → TD-TC-012238.step1.return.json, TD-TC-012238.step2.void-return.json, TD-TC-012238.step3.void-return.json<br>TC-012239 → TD-TC-012239.step1.return.json, TD-TC-012239.step2.void-return.json, TD-TC-012239.step3.totals.json<br>TC-012240 → TD-TC-012240.step1.return.json, TD-TC-012240.step2.totals.json<br>TC-012242 → TD-TC-012242.json<br>TC-012243 → TD-TC-012243.step1.balance-inquiry.json, TD-TC-012243.step2.totals.json<br>TC-012244 → TD-TC-012244.json<br>TC-012246 → TD-TC-012246.json<br>TC-012247 → TD-TC-012247.step1.balance-inquiry.json, TD-TC-012247.step2.totals.json<br>TC-012248 → TD-TC-012248.json<br>TC-012250 → TD-TC-012250.json<br>TC-012251 → TD-TC-012251.step1.balance-inquiry.json, TD-TC-012251.step2.totals.json<br>TC-012253 → TD-TC-012253.json<br>TC-012254 → TD-TC-012254.step1.balance-inquiry.json, TD-TC-012254.step2.totals.json<br>TC-012256 → TD-TC-012256.json<br>TC-012257 → TD-TC-012257.step1.balance-inquiry.json, TD-TC-012257.step2.totals.json<br>TC-012259 → TD-TC-012259.json<br>TC-012260 → TD-TC-012260.step1.balance-inquiry.json, TD-TC-012260.step2.totals.json<br>TC-012262 → TD-TC-012262.json<br>TC-012263 → TD-TC-012263.step1.balance-inquiry.json, TD-TC-012263.step2.totals.json<br>TC-012265 → TD-TC-012265.json<br>TC-012266 → TD-TC-012266.step1.balance-inquiry.json, TD-TC-012266.step2.totals.json<br>TC-012297 → TD-TC-012297.step1.purchase.json, TD-TC-012297.step2.reversal.json, TD-TC-012297.step3.reversal.json<br>TC-012301 → TD-TC-012301.step1.purchase.json, TD-TC-012301.step2.reversal.json, TD-TC-012301.step3.reversal.json<br>TC-012305 → TD-TC-012305.step1.purchase.json, TD-TC-012305.step2.reversal.json, TD-TC-012305.step3.reversal.json<br>TC-012308 → TD-TC-012308.step1.purchase.json, TD-TC-012308.step2.reversal.json, TD-TC-012308.step3.reversal.json<br>TC-012311 → TD-TC-012311.step1.purchase.json, TD-TC-012311.step2.reversal.json, TD-TC-012311.step3.reversal.json<br>TC-012314 → TD-TC-012314.step1.purchase.json, TD-TC-012314.step2.reversal.json, TD-TC-012314.step3.reversal.json<br>TC-012317 → TD-TC-012317.step1.purchase.json, TD-TC-012317.step2.reversal.json, TD-TC-012317.step3.reversal.json<br>TC-012333 → TD-TC-012333.json<br>TC-012334 → TD-TC-012334.json<br>TC-012335 → TD-TC-012335.json<br>TC-012336 → TD-TC-012336.json<br>TC-012337 → TD-TC-012337.json<br>TC-012338 → TD-TC-012338.json<br>TC-012339 → TD-TC-012339.json<br>TC-012341 → TD-TC-012341.step1.purchase.json, TD-TC-012341.step2.timeout-reversal.json<br>TC-012342 → TD-TC-012342.step1.purchase.json, TD-TC-012342.step2.timeout-reversal.json, TD-TC-012342.step3.timeout-reversal.json<br>TC-012347 → TD-TC-012347.step1.purchase.json, TD-TC-012347.step2.timeout-reversal.json<br>TC-012348 → TD-TC-012348.step1.purchase.json, TD-TC-012348.step2.timeout-reversal.json, TD-TC-012348.step3.timeout-reversal.json<br>TC-012353 → TD-TC-012353.step1.purchase.json, TD-TC-012353.step2.timeout-reversal.json<br>TC-012354 → TD-TC-012354.step1.purchase.json, TD-TC-012354.step2.timeout-reversal.json, TD-TC-012354.step3.timeout-reversal.json<br>TC-012358 → TD-TC-012358.step1.purchase.json, TD-TC-012358.step2.timeout-reversal.json<br>TC-012359 → TD-TC-012359.step1.purchase.json, TD-TC-012359.step2.timeout-reversal.json, TD-TC-012359.step3.timeout-reversal.json<br>TC-012363 → TD-TC-012363.step1.purchase.json, TD-TC-012363.step2.timeout-reversal.json<br>TC-012364 → TD-TC-012364.step1.purchase.json, TD-TC-012364.step2.timeout-reversal.json, TD-TC-012364.step3.timeout-reversal.json<br>TC-012368 → TD-TC-012368.step1.auth-only.json, TD-TC-012368.step2.cancellation.json<br>TC-012370 → TD-TC-012370.step1.auth-only.json, TD-TC-012370.step2.completion.json, TD-TC-012370.step3.timeout-reversal.json<br>TC-012373 → TD-TC-012373.step1.auth-only.json, TD-TC-012373.step2.cancellation.json<br>TC-012377 → TD-TC-012377.step1.auth-only.json, TD-TC-012377.step2.cancellation.json, TD-TC-012377.step3.cancellation.json<br>TC-012380 → TD-TC-012380.step1.auth-only.json, TD-TC-012380.step2.cancellation.json<br>TC-012382 → TD-TC-012382.step1.auth-only.json, TD-TC-012382.step2.completion.json, TD-TC-012382.step3.timeout-reversal.json<br>TC-012385 → TD-TC-012385.step1.auth-only.json, TD-TC-012385.step2.cancellation.json<br>TC-012389 → TD-TC-012389.step1.auth-only.json, TD-TC-012389.step2.cancellation.json, TD-TC-012389.step3.cancellation.json<br>TC-012391 → TD-TC-012391.step1.auth-only.json, TD-TC-012391.step2.cancellation.json<br>TC-012394 → TD-TC-012394.step1.auth-only.json, TD-TC-012394.step2.cancellation.json<br>TC-012396 → TD-TC-012396.step1.auth-only.json, TD-TC-012396.step2.completion.json, TD-TC-012396.step3.timeout-reversal.json<br>TC-012399 → TD-TC-012399.step1.auth-only.json, TD-TC-012399.step2.cancellation.json<br>TC-012401 → TD-TC-012401.step1.auth-only.json, TD-TC-012401.step2.cancellation.json, TD-TC-012401.step3.cancellation.json<br>TC-012404 → TD-TC-012404.step1.auth-only.json, TD-TC-012404.step2.cancellation.json<br>TC-012406 → TD-TC-012406.step1.auth-only.json, TD-TC-012406.step2.completion.json, TD-TC-012406.step3.timeout-reversal.json<br>TC-012409 → TD-TC-012409.step1.auth-only.json, TD-TC-012409.step2.cancellation.json<br>TC-012411 → TD-TC-012411.step1.auth-only.json, TD-TC-012411.step2.cancellation.json, TD-TC-012411.step3.cancellation.json<br>TC-012414 → TD-TC-012414.step1.auth-only.json, TD-TC-012414.step2.cancellation.json<br>TC-012416 → TD-TC-012416.step1.auth-only.json, TD-TC-012416.step2.completion.json, TD-TC-012416.step3.timeout-reversal.json<br>TC-012419 → TD-TC-012419.step1.auth-only.json, TD-TC-012419.step2.cancellation.json<br>TC-012421 → TD-TC-012421.step1.auth-only.json, TD-TC-012421.step2.cancellation.json, TD-TC-012421.step3.cancellation.json<br>TC-012425 → TD-TC-012425.step1.purchase.json, TD-TC-012425.step2.timeout-reversal.json<br>TC-012426 → TD-TC-012426.step1.purchase.json, TD-TC-012426.step2.timeout-reversal.json, TD-TC-012426.step3.timeout-reversal.json<br>TC-012431 → TD-TC-012431.step1.purchase.json, TD-TC-012431.step2.timeout-reversal.json<br>TC-012432 → TD-TC-012432.step1.purchase.json, TD-TC-012432.step2.timeout-reversal.json, TD-TC-012432.step3.timeout-reversal.json<br>TC-012436 → TD-TC-012436.step1.purchase.json, TD-TC-012436.step2.timeout-reversal.json<br>TC-012437 → TD-TC-012437.step1.purchase.json, TD-TC-012437.step2.timeout-reversal.json, TD-TC-012437.step3.timeout-reversal.json<br>TC-012440 → TD-TC-012440.step1.purchase.json, TD-TC-012440.step2.timeout-reversal.json<br>TC-012441 → TD-TC-012441.step1.purchase.json, TD-TC-012441.step2.timeout-reversal.json, TD-TC-012441.step3.timeout-reversal.json<br>TC-012444 → TD-TC-012444.step1.purchase.json, TD-TC-012444.step2.timeout-reversal.json<br>TC-012445 → TD-TC-012445.step1.purchase.json, TD-TC-012445.step2.timeout-reversal.json, TD-TC-012445.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-011636.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011637** (BR1_TS1_TC27)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-011637.step1.purchase.json`, `TD-TC-011637.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011637.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`342116910786855`**<br>• **Card Discretionary Block Data** = **`291020143019565`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011637.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`071`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`342116910786855`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 25](<../../../../30_11_11_full_run/american_express_credit/test_cases/test_cases.jsonl#L25>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-011638 → TD-TC-011638.step1.purchase.json, TD-TC-011638.step2.void.json<br>TC-011639 → TD-TC-011639.step1.purchase.json, TD-TC-011639.step2.split-tender.json<br>TC-011643 → TD-TC-011643.step1.purchase.json, TD-TC-011643.step2.timeout-reversal.json<br>TC-011682 → TD-TC-011682.step1.purchase.json, TD-TC-011682.step2.void.json<br>TC-011683 → TD-TC-011683.step1.purchase.json, TD-TC-011683.step2.split-tender.json<br>TC-011687 → TD-TC-011687.step1.purchase.json, TD-TC-011687.step2.timeout-reversal.json<br>TC-011723 → TD-TC-011723.step1.purchase.json, TD-TC-011723.step2.void.json<br>TC-011724 → TD-TC-011724.step1.purchase.json, TD-TC-011724.step2.split-tender.json<br>TC-011728 → TD-TC-011728.step1.purchase.json, TD-TC-011728.step2.timeout-reversal.json<br>TC-011762 → TD-TC-011762.step1.purchase.json, TD-TC-011762.step2.void.json<br>TC-011763 → TD-TC-011763.step1.purchase.json, TD-TC-011763.step2.split-tender.json<br>TC-011767 → TD-TC-011767.step1.purchase.json, TD-TC-011767.step2.timeout-reversal.json<br>TC-011800 → TD-TC-011800.step1.purchase.json, TD-TC-011800.step2.void.json<br>TC-011801 → TD-TC-011801.step1.purchase.json, TD-TC-011801.step2.split-tender.json<br>TC-011805 → TD-TC-011805.step1.purchase.json, TD-TC-011805.step2.timeout-reversal.json<br>TC-011839 → TD-TC-011839.step1.purchase.json, TD-TC-011839.step2.void.json<br>TC-011840 → TD-TC-011840.step1.purchase.json, TD-TC-011840.step2.split-tender.json<br>TC-011844 → TD-TC-011844.step1.purchase.json, TD-TC-011844.step2.timeout-reversal.json<br>TC-011879 → TD-TC-011879.step1.purchase.json, TD-TC-011879.step2.void.json<br>TC-011880 → TD-TC-011880.step1.purchase.json, TD-TC-011880.step2.split-tender.json<br>TC-011884 → TD-TC-011884.step1.purchase.json, TD-TC-011884.step2.timeout-reversal.json<br>TC-011921 → TD-TC-011921.step1.purchase.json, TD-TC-011921.step2.void.json<br>TC-011922 → TD-TC-011922.step1.purchase.json, TD-TC-011922.step2.split-tender.json<br>TC-011926 → TD-TC-011926.step1.purchase.json, TD-TC-011926.step2.timeout-reversal.json<br>TC-011976 → TD-TC-011976.step1.auth-only.json, TD-TC-011976.step2.cancellation.json<br>TC-011977 → TD-TC-011977.step1.auth-only.json, TD-TC-011977.step2.split-tender.json<br>TC-011999 → TD-TC-011999.step1.auth-only.json, TD-TC-011999.step2.cancellation.json<br>TC-012000 → TD-TC-012000.step1.auth-only.json, TD-TC-012000.step2.split-tender.json<br>TC-012024 → TD-TC-012024.step1.auth-only.json, TD-TC-012024.step2.cancellation.json<br>TC-012025 → TD-TC-012025.step1.auth-only.json, TD-TC-012025.step2.split-tender.json<br>TC-012044 → TD-TC-012044.step1.auth-only.json, TD-TC-012044.step2.cancellation.json<br>TC-012045 → TD-TC-012045.step1.auth-only.json, TD-TC-012045.step2.split-tender.json<br>TC-012064 → TD-TC-012064.step1.auth-only.json, TD-TC-012064.step2.cancellation.json<br>TC-012065 → TD-TC-012065.step1.auth-only.json, TD-TC-012065.step2.split-tender.json<br>TC-012084 → TD-TC-012084.step1.auth-only.json, TD-TC-012084.step2.cancellation.json<br>TC-012085 → TD-TC-012085.step1.auth-only.json, TD-TC-012085.step2.split-tender.json<br>TC-012104 → TD-TC-012104.step1.auth-only.json, TD-TC-012104.step2.cancellation.json<br>TC-012105 → TD-TC-012105.step1.auth-only.json, TD-TC-012105.step2.split-tender.json<br>TC-012124 → TD-TC-012124.step1.auth-only.json, TD-TC-012124.step2.cancellation.json<br>TC-012125 → TD-TC-012125.step1.auth-only.json, TD-TC-012125.step2.split-tender.json<br>TC-012373 → TD-TC-012373.step1.auth-only.json, TD-TC-012373.step2.cancellation.json<br>TC-012374 → TD-TC-012374.step1.auth-only.json, TD-TC-012374.step2.split-tender.json<br>TC-012385 → TD-TC-012385.step1.auth-only.json, TD-TC-012385.step2.cancellation.json<br>TC-012386 → TD-TC-012386.step1.auth-only.json, TD-TC-012386.step2.split-tender.json<br>TC-012399 → TD-TC-012399.step1.auth-only.json, TD-TC-012399.step2.cancellation.json<br>TC-012400 → TD-TC-012400.step1.auth-only.json, TD-TC-012400.step2.split-tender.json<br>TC-012409 → TD-TC-012409.step1.auth-only.json, TD-TC-012409.step2.cancellation.json<br>TC-012410 → TD-TC-012410.step1.auth-only.json, TD-TC-012410.step2.split-tender.json<br>TC-012419 → TD-TC-012419.step1.auth-only.json, TD-TC-012419.step2.cancellation.json<br>TC-012420 → TD-TC-012420.step1.auth-only.json, TD-TC-012420.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011638** (BR1_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-011638.step1.purchase.json`, `TD-TC-011638.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011638.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`082`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`300520121179636`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0202`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011638.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`076`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`345548675598132`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`116381`**<br>• **Approval Number** = **`OFQP1E`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 26](<../../../../30_11_11_full_run/american_express_credit/test_cases/test_cases.jsonl#L26>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**37 TCs** (Main)<br>TC-011614 → TD-TC-011614.json<br>TC-011620 → TD-TC-011620.json<br>TC-011621 → TD-TC-011621.json<br>TC-011657 → TD-TC-011657.json<br>TC-011663 → TD-TC-011663.json<br>TC-011664 → TD-TC-011664.json<br>TC-011699 → TD-TC-011699.json<br>TC-011706 → TD-TC-011706.json<br>TC-011738 → TD-TC-011738.json<br>TC-011745 → TD-TC-011745.json<br>TC-011776 → TD-TC-011776.json<br>TC-011783 → TD-TC-011783.json<br>TC-011815 → TD-TC-011815.json<br>TC-011822 → TD-TC-011822.json<br>TC-011854 → TD-TC-011854.json<br>TC-011861 → TD-TC-011861.json<br>TC-011872 → TD-TC-011872.json<br>TC-011873 → TD-TC-011873.json<br>TC-011897 → TD-TC-011897.json<br>TC-011904 → TD-TC-011904.json<br>TC-012424 → TD-TC-012424.json<br>TC-012430 → TD-TC-012430.json<br>TC-012447 → TD-TC-012447.json<br>TC-012448 → TD-TC-012448.json<br>TC-012449 → TD-TC-012449.json<br>TC-012451 → TD-TC-012451.json<br>TC-012452 → TD-TC-012452.json<br>TC-012453 → TD-TC-012453.json<br>TC-012454 → TD-TC-012454.json<br>TC-012455 → TD-TC-012455.json<br>TC-012457 → TD-TC-012457.json<br>TC-012458 → TD-TC-012458.json<br>TC-012459 → TD-TC-012459.json<br>TC-012460 → TD-TC-012460.json<br>TC-012461 → TD-TC-012461.json<br>TC-012463 → TD-TC-012463.json<br>TC-012464 → TD-TC-012464.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011614** (BR1_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-011614.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`348632195076683`**<br>• **Card Discretionary Block Data** = **`280820136098417`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0202`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`145`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/american_express_credit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-012462 → TD-TC-012462.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012462** (BR1_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-012462.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `082`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`340000269818729`**<br>• **Card Discretionary Block Data** = **`270820102212936`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 809](<../../../../30_11_11_full_run/american_express_credit/test_cases/test_cases.jsonl#L809>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A8 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3<br><br>**Recorded review:** `6f5a6f31`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A9 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `15899f3f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A10 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 039 returned only when the request had I-049/26<br><br>**Recorded review:** `0c4efa29`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when the request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A11 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `7f0b4fa4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A12 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `6feba79b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A13 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `1b7c0fbf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A14 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 047 returned only for Visa with I-049/30 in the request<br><br>**Recorded review:** `a0be568c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-011854/011856/011857; Prompt Code 0020 (Amex)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-011854/011856/011857.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30 in the request

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-012458`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C2 (30-11): Opened TD-TC-012458.json (negative: Prompt Code omitted); expiry-only card data on a chip test - precedent G-14 (D-13 expiry-only on chip/stripe tests): NEEDS_SME.<br><br>**Action:** Track 2 data after the '=' or a keyed entry mode<br><br>**Recorded review:** `746308fc`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012458** (BR1_TS147_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-012458.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0330 with Table 005 = 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-012458.json (negative: Prompt Code omitted); expiry-only card data on a chip test - precedent G-14 (D-13 expiry-only on chip/stripe tests): NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Track 2 data after the '=' or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-012136`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): Opened TD-TC-012136 step1/step2 and the test case's own SME_QUESTION; Appendix G (code G 6 / B) names 6 = Mail/Phone Purchase and B = Mail/Phone Authorization Only, but no rule states the completion code.<br><br>**Action:** completion transaction type stated by ATL105<br><br>**Recorded review:** `82889c84`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012136** (BR1_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012136.step1.moto-auth-only.json`, `TD-TC-012136.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6020 after B020 Mail/Phone Authorization Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TD-TC-012136 step1/step2 and the test case's own SME_QUESTION; Appendix G (code G 6 / B) names 6 = Mail/Phone Purchase and B = Mail/Phone Authorization Only, but no rule states the completion code. ⚠️<br><br>**Step 4: Action.** completion transaction type stated by ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-011636`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): Opened test case TC-011636 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `80ecb317`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011636** (BR1_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-011636.step1.purchase.json`, `TD-TC-011636.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened test case TC-011636 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-011983`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): Opened TD-TC-011983 step1/step2; the Segment 130 rules only describe its layout, none says whether the completion must carry chip data.<br><br>**Action:** to confirm whether a completion of an EMV authorization needs chip data<br><br>**Recorded review:** `e41d280e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) - step 1 EMV Auth Only is chip, step 2 completion has no Segment 130` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-011983 step1/step2; the Segment 130 rules only describe its layout, none says whether the completion must carry chip data. ⚠️<br><br>**Step 4: Action.** to confirm whether a completion of an EMV authorization needs chip data

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-011854`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C10 (30-11): Opened TD-TC-011854.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm.<br><br>**Action:** expiry format for stored credentials as stated by BUYPASS<br><br>**Recorded review:** `e06c7968`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011854** (BR1_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011854.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0329 with Table 005 = 101 (Credential on File)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened TD-TC-011854.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials as stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-011873`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Worklist main C11 (30-11): Opened TD-TC-011873.json and TD-TC-011872.json with sidecars; the requests are identical, but Table 004 is a declared awaiting_client_value whose replaceWith asks the mismatch test for a different code, and the mismatch outcome itself is 'to confirm' - SME/client must settle it.<br><br>**Action:** the mismatch test sends a code that differs from the card's<br><br>**Recorded review:** `c38e18de`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011873** (BR1_TS7_TC15)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with cvv2 = true<br>**File:** `TD-TC-011873.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 004`<br><br>**Step 2: What the test data sends / setup.** `TC-011873 (cvv2 = true) and TC-011872 (cvv2 = mismatch) send the same request incl. Table 004 = 2697; both expect 0` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): Opened TD-TC-011873.json and TD-TC-011872.json with sidecars; the requests are identical, but Table 004 is a declared awaiting_client_value whose replaceWith asks the mismatch test for a different code, and the mismatch outcome itself is 'to confirm' - SME/client must settle it. ⚠️<br><br>**Step 4: Action.** the mismatch test sends a code that differs from the card's

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-011983`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C12 (30-11): Opened TD-TC-011983 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion.<br><br>**Action:** to confirm whether the Authorization Only leaves an AO bucket after its completion<br><br>**Recorded review:** `fa66a2bd`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011983** (BR1_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011983.step1.auth-only.json`, `TD-TC-011983.step2.completion.json`, `TD-TC-011983.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 totals → Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `TE only; no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): Opened TD-TC-011983 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion. ⚠️<br><br>**Step 4: Action.** to confirm whether the Authorization Only leaves an AO bucket after its completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-012181`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C13 (30-11): Opened TD-TC-012181 step1 (return 7020, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts.<br><br>**Action:** negative amount (-1500), whose representation ATL105 does not define<br><br>**Recorded review:** `05bf111c`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012181** (BR1_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-012181.step1.return.json`, `TD-TC-012181.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 totals → Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C13 (30-11): Opened TD-TC-012181 step1 (return 7020, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts. ⚠️<br><br>**Step 4: Action.** negative amount (-1500), whose representation ATL105 does not define

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-011629 → TD-TC-011629.step1.purchase.json, TD-TC-011629.step2.reversal.json<br>TC-011631 → TD-TC-011631.step1.purchase.json, TD-TC-011631.step2.timeout-reversal.json<br>TC-011672 → TD-TC-011672.step1.purchase.json, TD-TC-011672.step2.reversal.json<br>TC-011674 → TD-TC-011674.step1.purchase.json, TD-TC-011674.step2.timeout-reversal.json<br>TC-011714 → TD-TC-011714.step1.purchase.json, TD-TC-011714.step2.reversal.json<br>TC-011716 → TD-TC-011716.step1.purchase.json, TD-TC-011716.step2.timeout-reversal.json<br>TC-011753 → TD-TC-011753.step1.purchase.json, TD-TC-011753.step2.reversal.json<br>TC-011755 → TD-TC-011755.step1.purchase.json, TD-TC-011755.step2.timeout-reversal.json<br>TC-011791 → TD-TC-011791.step1.purchase.json, TD-TC-011791.step2.reversal.json<br>TC-011793 → TD-TC-011793.step1.purchase.json, TD-TC-011793.step2.timeout-reversal.json<br>TC-011830 → TD-TC-011830.step1.purchase.json, TD-TC-011830.step2.reversal.json<br>TC-011832 → TD-TC-011832.step1.purchase.json, TD-TC-011832.step2.timeout-reversal.json<br>TC-011869 → TD-TC-011869.step1.purchase.json, TD-TC-011869.step2.reversal.json<br>TC-011871 → TD-TC-011871.step1.purchase.json, TD-TC-011871.step2.timeout-reversal.json<br>TC-011912 → TD-TC-011912.step1.purchase.json, TD-TC-011912.step2.reversal.json<br>TC-011914 → TD-TC-011914.step1.purchase.json, TD-TC-011914.step2.timeout-reversal.json<br>TC-011938 → TD-TC-011938.step1.moto-purchase.json, TD-TC-011938.step2.moto-reversal.json<br>TC-011940 → TD-TC-011940.step1.moto-purchase.json, TD-TC-011940.step2.timeout-reversal.json<br>TC-011952 → TD-TC-011952.step1.moto-purchase.json, TD-TC-011952.step2.moto-reversal.json<br>TC-011954 → TD-TC-011954.step1.moto-purchase.json, TD-TC-011954.step2.timeout-reversal.json<br>TC-011967 → TD-TC-011967.step1.auth-only.json, TD-TC-011967.step2.cancellation.json<br>TC-011969 → TD-TC-011969.step1.auth-only.json, TD-TC-011969.step2.completion.json<br>TC-011990 → TD-TC-011990.step1.auth-only.json, TD-TC-011990.step2.cancellation.json<br>TC-011992 → TD-TC-011992.step1.auth-only.json, TD-TC-011992.step2.completion.json<br>TC-012015 → TD-TC-012015.step1.auth-only.json, TD-TC-012015.step2.cancellation.json<br>TC-012017 → TD-TC-012017.step1.auth-only.json, TD-TC-012017.step2.completion.json<br>TC-012035 → TD-TC-012035.step1.auth-only.json, TD-TC-012035.step2.cancellation.json<br>TC-012037 → TD-TC-012037.step1.auth-only.json, TD-TC-012037.step2.completion.json<br>TC-012055 → TD-TC-012055.step1.auth-only.json, TD-TC-012055.step2.cancellation.json<br>TC-012057 → TD-TC-012057.step1.auth-only.json, TD-TC-012057.step2.completion.json<br>TC-012075 → TD-TC-012075.step1.auth-only.json, TD-TC-012075.step2.cancellation.json<br>TC-012077 → TD-TC-012077.step1.auth-only.json, TD-TC-012077.step2.completion.json<br>TC-012095 → TD-TC-012095.step1.auth-only.json, TD-TC-012095.step2.cancellation.json<br>TC-012097 → TD-TC-012097.step1.auth-only.json, TD-TC-012097.step2.completion.json<br>TC-012115 → TD-TC-012115.step1.auth-only.json, TD-TC-012115.step2.cancellation.json<br>TC-012117 → TD-TC-012117.step1.auth-only.json, TD-TC-012117.step2.completion.json<br>TC-012135 → TD-TC-012135.step1.moto-auth-only.json, TD-TC-012135.step2.cancellation.json<br>TC-012137 → TD-TC-012137.step1.moto-auth-only.json, TD-TC-012137.step2.completion.json<br>TC-012162 → TD-TC-012162.step1.moto-auth-only.json, TD-TC-012162.step2.cancellation.json<br>TC-012164 → TD-TC-012164.step1.moto-auth-only.json, TD-TC-012164.step2.completion.json<br>TC-012177 → TD-TC-012177.step1.return.json, TD-TC-012177.step2.void-return.json<br>TC-012186 → TD-TC-012186.step1.return.json, TD-TC-012186.step2.void-return.json<br>TC-012195 → TD-TC-012195.step1.return.json, TD-TC-012195.step2.void-return.json<br>TC-012204 → TD-TC-012204.step1.return.json, TD-TC-012204.step2.void-return.json<br>TC-012212 → TD-TC-012212.step1.return.json, TD-TC-012212.step2.void-return.json<br>TC-012220 → TD-TC-012220.step1.return.json, TD-TC-012220.step2.void-return.json<br>TC-012228 → TD-TC-012228.step1.return.json, TD-TC-012228.step2.void-return.json<br>TC-012236 → TD-TC-012236.step1.return.json, TD-TC-012236.step2.void-return.json<br>TC-012452 → TD-TC-012452.json<br>TC-012453 → TD-TC-012453.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011629** (BR1_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-011629.step1.purchase.json`, `TD-TC-011629.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-011629.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-011638 → TD-TC-011638.step1.purchase.json, TD-TC-011638.step2.void.json<br>TC-011639 → TD-TC-011639.step1.purchase.json, TD-TC-011639.step2.split-tender.json<br>TC-011682 → TD-TC-011682.step1.purchase.json, TD-TC-011682.step2.void.json<br>TC-011683 → TD-TC-011683.step1.purchase.json, TD-TC-011683.step2.split-tender.json<br>TC-011723 → TD-TC-011723.step1.purchase.json, TD-TC-011723.step2.void.json<br>TC-011724 → TD-TC-011724.step1.purchase.json, TD-TC-011724.step2.split-tender.json<br>TC-011762 → TD-TC-011762.step1.purchase.json, TD-TC-011762.step2.void.json<br>TC-011763 → TD-TC-011763.step1.purchase.json, TD-TC-011763.step2.split-tender.json<br>TC-011800 → TD-TC-011800.step1.purchase.json, TD-TC-011800.step2.void.json<br>TC-011801 → TD-TC-011801.step1.purchase.json, TD-TC-011801.step2.split-tender.json<br>TC-011839 → TD-TC-011839.step1.purchase.json, TD-TC-011839.step2.void.json<br>TC-011840 → TD-TC-011840.step1.purchase.json, TD-TC-011840.step2.split-tender.json<br>TC-011879 → TD-TC-011879.step1.purchase.json, TD-TC-011879.step2.void.json<br>TC-011880 → TD-TC-011880.step1.purchase.json, TD-TC-011880.step2.split-tender.json<br>TC-011921 → TD-TC-011921.step1.purchase.json, TD-TC-011921.step2.void.json<br>TC-011922 → TD-TC-011922.step1.purchase.json, TD-TC-011922.step2.split-tender.json<br>TC-011976 → TD-TC-011976.step1.auth-only.json, TD-TC-011976.step2.cancellation.json<br>TC-011977 → TD-TC-011977.step1.auth-only.json, TD-TC-011977.step2.split-tender.json<br>TC-011999 → TD-TC-011999.step1.auth-only.json, TD-TC-011999.step2.cancellation.json<br>TC-012000 → TD-TC-012000.step1.auth-only.json, TD-TC-012000.step2.split-tender.json<br>TC-012024 → TD-TC-012024.step1.auth-only.json, TD-TC-012024.step2.cancellation.json<br>TC-012025 → TD-TC-012025.step1.auth-only.json, TD-TC-012025.step2.split-tender.json<br>TC-012044 → TD-TC-012044.step1.auth-only.json, TD-TC-012044.step2.cancellation.json<br>TC-012045 → TD-TC-012045.step1.auth-only.json, TD-TC-012045.step2.split-tender.json<br>TC-012064 → TD-TC-012064.step1.auth-only.json, TD-TC-012064.step2.cancellation.json<br>TC-012065 → TD-TC-012065.step1.auth-only.json, TD-TC-012065.step2.split-tender.json<br>TC-012084 → TD-TC-012084.step1.auth-only.json, TD-TC-012084.step2.cancellation.json<br>TC-012085 → TD-TC-012085.step1.auth-only.json, TD-TC-012085.step2.split-tender.json<br>TC-012104 → TD-TC-012104.step1.auth-only.json, TD-TC-012104.step2.cancellation.json<br>TC-012105 → TD-TC-012105.step1.auth-only.json, TD-TC-012105.step2.split-tender.json<br>TC-012124 → TD-TC-012124.step1.auth-only.json, TD-TC-012124.step2.cancellation.json<br>TC-012125 → TD-TC-012125.step1.auth-only.json, TD-TC-012125.step2.split-tender.json<br>TC-012373 → TD-TC-012373.step1.auth-only.json, TD-TC-012373.step2.cancellation.json<br>TC-012374 → TD-TC-012374.step1.auth-only.json, TD-TC-012374.step2.split-tender.json<br>TC-012385 → TD-TC-012385.step1.auth-only.json, TD-TC-012385.step2.cancellation.json<br>TC-012386 → TD-TC-012386.step1.auth-only.json, TD-TC-012386.step2.split-tender.json<br>TC-012399 → TD-TC-012399.step1.auth-only.json, TD-TC-012399.step2.cancellation.json<br>TC-012400 → TD-TC-012400.step1.auth-only.json, TD-TC-012400.step2.split-tender.json<br>TC-012409 → TD-TC-012409.step1.auth-only.json, TD-TC-012409.step2.cancellation.json<br>TC-012410 → TD-TC-012410.step1.auth-only.json, TD-TC-012410.step2.split-tender.json<br>TC-012419 → TD-TC-012419.step1.auth-only.json, TD-TC-012419.step2.cancellation.json<br>TC-012420 → TD-TC-012420.step1.auth-only.json, TD-TC-012420.step2.split-tender.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Step 1 needs a partial-approval test card (Other points to confirm).**<br><br>Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011638** (BR1_TS1_TC28)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-011638.step1.purchase.json`, `TD-TC-011638.step2.void.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F` ⚠️<br><br>**Step 3: Conclusion.** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. ⚠️<br><br>**Step 4: Action.** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-011628`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened TD-TC-011628 step1/step2; on an American Express BR a 15-digit 34-prefix PAN with a valid Luhn check digit is a well-formed Amex number within the 24-byte limit, so the MasterCard-range finding is a false positive.<br><br>**Conclusion:** validator expects a MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `468e68a9`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011628** (BR1_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011628.step1.purchase.json`, `TD-TC-011628.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `349839402248133 (15 digits, prefix 34, check digit valid)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened TD-TC-011628 step1/step2; on an American Express BR a 15-digit 34-prefix PAN with a valid Luhn check digit is a well-formed Amex number within the 24-byte limit, so the MasterCard-range finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects a MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-012453`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test case marked 'ready' although its Terminal Identifier is a placeholder.**<br><br>Worklist main C4 (30-11): Opened TD-TC-012453.json and the test case; the Terminal Identifier is the deliberate over-length value under test (N-C2), not a placeholder - precedent G-14: REJECTED.<br><br>**Conclusion:** status not ready only when the terminal is a placeholder<br><br>**Recorded review:** `120b086f`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012453** (BR1_TS22_TC2)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-012453.json`, status `ready`<br><br>**Step 1: What the TC carries.** `test case → status`<br><br>**Step 2: What the test data sends / setup.** `ready; Terminal Identifier AAAAAAAAAAAAAAAAAAAAAAA (23 chars)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-012453.json and the test case; the Terminal Identifier is the deliberate over-length value under test (N-C2), not a placeholder - precedent G-14: REJECTED.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** status not ready only when the terminal is a placeholder

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-011613`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened TD-TC-011613.json; an American Express PAN (34-prefix, 15 digits, valid Luhn) within the 24-byte limit is correct for this BR, so the MasterCard-range check does not apply.<br><br>**Conclusion:** validator expects a MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `76f08cbc`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011613** (BR1_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011613.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `348632195076683 (15 digits, prefix 34, check digit valid)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-011613.json; an American Express PAN (34-prefix, 15 digits, valid Luhn) within the 24-byte limit is correct for this BR, so the MasterCard-range check does not apply.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects a MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-012450`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened TD-TC-012450.json - only Segment 111 is sent; the test's objective is omission of Segment 100, not a different terminal - precedent G-14: REJECTED.<br><br>**Conclusion:** no second terminal needed<br><br>**Recorded review:** `66ebc884`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012450** (BR1_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-012450.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `None (Segment 100 omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-012450.json - only Segment 111 is sent; the test's objective is omission of Segment 100, not a different terminal - precedent G-14: REJECTED.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no second terminal needed

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-011654`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main E2 (30-11): Opened TD-TC-011654.json and its sidecar; the declared stand-in is a format-valid American Express PAN (Luhn valid, within 24 bytes), so the kept MasterCard-range D-09 finding is a false positive on this Amex BR.<br><br>**Conclusion:** validator expects a MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `d28335e4`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011654** (BR1_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-011654.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-011654.json → Segment 100 → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `340553249610608 (15 digits, prefix 34, check digit valid)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E2 (30-11): Opened TD-TC-011654.json and its sidecar; the declared stand-in is a format-valid American Express PAN (Luhn valid, within 24 bytes), so the kept MasterCard-range D-09 finding is a false positive on this Amex BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects a MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-012147`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main E4 (30-11): Opened TD-TC-012147.json and its sidecar; the declared stand-in is a format-valid American Express PAN (Luhn valid, within 24 bytes), so the kept MasterCard-range D-11 finding does not hold on this Amex BR.<br><br>**Conclusion:** validator expects a MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `90d8bcad`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/american_express_credit/American_Express_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012147** (BR1_TS19_TC15)<br>**Name:** *"BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Address only matches) → issuer_decides"*<br>**Goal:** Issuer outcome: Mail/Phone Authorization Only sending avs = true, issuer returns AVS or NVS or Both Information A (Address only matches)<br>**File:** `TD-TC-012147.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-012147.json → Segment 100 → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `341087693631686 (15 digits, prefix 34, check digit valid)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E4 (30-11): Opened TD-TC-012147.json and its sidecar; the declared stand-in is a format-valid American Express PAN (Luhn valid, within 24 bytes), so the kept MasterCard-range D-11 finding does not hold on this Amex BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects a MasterCard range 51-55 / 2221-2720

</td>
</tr>
</tbody>
</table>
