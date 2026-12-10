# Run Set 30-11-2026: Defect Sheet (First Data Loyalty solutions Loyalty, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl>) (234 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_data>) (391 files)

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

**Main:** `atl105-full-generated-dca57bd4bb`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `first_data_loyalty_solutions_loyalty:main:20261130-222258-148315` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 231 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md>) · easy-read: [First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md>)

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

8-12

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

13-17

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

18-20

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

§ Main: all 12 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-12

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

13-17

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

18-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 6 CONFIRMED / NEW_DEFECT results; 7 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `first_data_loyalty_solutions_loyalty@20261130-222258-148315`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**10 TCs** (Main)<br>TC-025915 → TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json<br>TC-025916 → TD-TC-025916.step1.purchase.json, TD-TC-025916.step2.totals.json<br>TC-025952 → TD-TC-025952.step1.purchase.json, TD-TC-025952.step2.reversal.json, TD-TC-025952.step3.totals.json<br>TC-025953 → TD-TC-025953.step1.purchase.json, TD-TC-025953.step2.totals.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no category bucket (net count 0), Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**SEG-RULE-058** (compendium p.39) [AI review]: "its category total is not sent" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025915** (BR33_TS1_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025915.step1.purchase.json`, `TD-TC-025915.step2.reversal.json`, `TD-TC-025915.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025915.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`30042010917726595710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-025915.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560849898377990`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259151`**<br>• **Approval Number** = **`Z5WEY8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025915.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`REXCJU5R`**<br>• **Software Version** = **`GZHE3U6N`**<br>• **Firmware Version** = **`7PGHTZ5S`**<br>• **Sequence Number** = **`259152`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** no category bucket (net count 0), Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-025915.step3.totals.json line 5](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**106 TCs** (Main)<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json<br>TC-025961 → TD-TC-025961.json<br>TC-025976 → TD-TC-025976.json<br>TC-025979 → TD-TC-025979.step1.purchase.json, TD-TC-025979.step2.reversal.json<br>TC-025980 → TD-TC-025980.step1.purchase.json, TD-TC-025980.step2.timeout-reversal.json<br>TC-025983 → TD-TC-025983.step1.purchase.json, TD-TC-025983.step2.timeout-reversal.json<br>TC-025984 → TD-TC-025984.step1.purchase.json, TD-TC-025984.step2.timeout-reversal.json<br>TC-025985 → TD-TC-025985.step1.purchase.json, TD-TC-025985.step2.timeout-reversal.json, TD-TC-025985.step3.timeout-reversal.json, TD-TC-025985.step4.timeout-reversal.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-025987 → TD-TC-025987.step1.purchase.json, TD-TC-025987.step2.totals.json<br>TC-025988 → TD-TC-025988.json<br>TC-025989 → TD-TC-025989.json<br>TC-025990 → TD-TC-025990.json<br>TC-025993 → TD-TC-025993.json<br>TC-025994 → TD-TC-025994.json<br>TC-025995 → TD-TC-025995.json<br>TC-025996 → TD-TC-025996.json<br>TC-025997 → TD-TC-025997.json<br>TC-025998 → TD-TC-025998.json<br>TC-025999 → TD-TC-025999.json<br>TC-026014 → TD-TC-026014.json<br>TC-026017 → TD-TC-026017.step1.purchase.json, TD-TC-026017.step2.reversal.json<br>TC-026018 → TD-TC-026018.step1.purchase.json, TD-TC-026018.step2.timeout-reversal.json<br>TC-026021 → TD-TC-026021.step1.purchase.json, TD-TC-026021.step2.timeout-reversal.json<br>TC-026022 → TD-TC-026022.step1.purchase.json, TD-TC-026022.step2.timeout-reversal.json<br>TC-026023 → TD-TC-026023.step1.purchase.json, TD-TC-026023.step2.timeout-reversal.json, TD-TC-026023.step3.timeout-reversal.json, TD-TC-026023.step4.timeout-reversal.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026025 → TD-TC-026025.step1.purchase.json, TD-TC-026025.step2.totals.json<br>TC-026026 → TD-TC-026026.json<br>TC-026027 → TD-TC-026027.json<br>TC-026028 → TD-TC-026028.json<br>TC-026031 → TD-TC-026031.json<br>TC-026046 → TD-TC-026046.json<br>TC-026049 → TD-TC-026049.step1.purchase.json, TD-TC-026049.step2.reversal.json<br>TC-026050 → TD-TC-026050.step1.purchase.json, TD-TC-026050.step2.timeout-reversal.json<br>TC-026053 → TD-TC-026053.step1.purchase.json, TD-TC-026053.step2.timeout-reversal.json<br>TC-026054 → TD-TC-026054.step1.purchase.json, TD-TC-026054.step2.timeout-reversal.json<br>TC-026055 → TD-TC-026055.step1.purchase.json, TD-TC-026055.step2.timeout-reversal.json, TD-TC-026055.step3.timeout-reversal.json, TD-TC-026055.step4.timeout-reversal.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026057 → TD-TC-026057.step1.purchase.json, TD-TC-026057.step2.totals.json<br>TC-026058 → TD-TC-026058.json<br>TC-026059 → TD-TC-026059.json<br>TC-026060 → TD-TC-026060.json<br>TC-026063 → TD-TC-026063.json<br>TC-026078 → TD-TC-026078.json<br>TC-026081 → TD-TC-026081.step1.purchase.json, TD-TC-026081.step2.reversal.json<br>TC-026082 → TD-TC-026082.step1.purchase.json, TD-TC-026082.step2.timeout-reversal.json<br>TC-026085 → TD-TC-026085.step1.purchase.json, TD-TC-026085.step2.timeout-reversal.json<br>TC-026086 → TD-TC-026086.step1.purchase.json, TD-TC-026086.step2.timeout-reversal.json<br>TC-026087 → TD-TC-026087.step1.purchase.json, TD-TC-026087.step2.timeout-reversal.json, TD-TC-026087.step3.timeout-reversal.json, TD-TC-026087.step4.timeout-reversal.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026089 → TD-TC-026089.step1.purchase.json, TD-TC-026089.step2.totals.json<br>TC-026090 → TD-TC-026090.json<br>TC-026091 → TD-TC-026091.json<br>TC-026092 → TD-TC-026092.json<br>TC-026095 → TD-TC-026095.json<br>TC-026110 → TD-TC-026110.json<br>TC-026112 → TD-TC-026112.step1.purchase.json, TD-TC-026112.step2.reversal.json<br>TC-026113 → TD-TC-026113.step1.purchase.json, TD-TC-026113.step2.timeout-reversal.json<br>TC-026116 → TD-TC-026116.step1.purchase.json, TD-TC-026116.step2.timeout-reversal.json<br>TC-026117 → TD-TC-026117.step1.purchase.json, TD-TC-026117.step2.timeout-reversal.json<br>TC-026118 → TD-TC-026118.step1.purchase.json, TD-TC-026118.step2.timeout-reversal.json, TD-TC-026118.step3.timeout-reversal.json, TD-TC-026118.step4.timeout-reversal.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026120 → TD-TC-026120.step1.purchase.json, TD-TC-026120.step2.totals.json<br>TC-026121 → TD-TC-026121.json<br>TC-026122 → TD-TC-026122.json<br>TC-026126 → TD-TC-026126.json<br>TC-026127 → TD-TC-026127.json<br>TC-026142 → TD-TC-026142.json<br>TC-026145 → TD-TC-026145.step1.purchase.json, TD-TC-026145.step2.reversal.json<br>TC-026146 → TD-TC-026146.step1.purchase.json, TD-TC-026146.step2.timeout-reversal.json<br>TC-026149 → TD-TC-026149.step1.purchase.json, TD-TC-026149.step2.timeout-reversal.json<br>TC-026150 → TD-TC-026150.step1.purchase.json, TD-TC-026150.step2.timeout-reversal.json<br>TC-026151 → TD-TC-026151.step1.purchase.json, TD-TC-026151.step2.timeout-reversal.json, TD-TC-026151.step3.timeout-reversal.json, TD-TC-026151.step4.timeout-reversal.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json<br>TC-026153 → TD-TC-026153.step1.purchase.json, TD-TC-026153.step2.totals.json<br>TC-026154 → TD-TC-026154.json<br>TC-026155 → TD-TC-026155.json<br>TC-026156 → TD-TC-026156.json<br>TC-026159 → TD-TC-026159.json<br>TC-026160 → TD-TC-026160.step1.loyalty-advice.json, TD-TC-026160.step2.totals.json<br>TC-026162 → TD-TC-026162.json<br>TC-026163 → TD-TC-026163.step1.loyalty-advice.json, TD-TC-026163.step2.totals.json<br>TC-026165 → TD-TC-026165.json<br>TC-026166 → TD-TC-026166.step1.loyalty-advice.json, TD-TC-026166.step2.totals.json<br>TC-026168 → TD-TC-026168.json<br>TC-026169 → TD-TC-026169.step1.loyalty-advice.json, TD-TC-026169.step2.totals.json<br>TC-026171 → TD-TC-026171.json<br>TC-026172 → TD-TC-026172.step1.loyalty-advice.json, TD-TC-026172.step2.totals.json<br>TC-026174 → TD-TC-026174.json<br>TC-026175 → TD-TC-026175.step1.loyalty-advice.json, TD-TC-026175.step2.totals.json<br>TC-026179 → TD-TC-026179.json<br>TC-026180 → TD-TC-026180.json<br>TC-026181 → TD-TC-026181.json<br>TC-026182 → TD-TC-026182.json<br>TC-026183 → TD-TC-026183.json<br>TC-026190 → TD-TC-026190.json<br>TC-026192 → TD-TC-026192.json<br>TC-026194 → TD-TC-026194.json<br>TC-026196 → TD-TC-026196.json<br>TC-026198 → TD-TC-026198.json<br>TC-026202 → TD-TC-026202.json<br>TC-026203 → TD-TC-026203.json<br>TC-026204 → TD-TC-026204.json<br>TC-026205 → TD-TC-026205.json<br>TC-026206 → TD-TC-026206.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Test data does not meet a rule check written in its own test case)<br>`D-07`

</td>
<td align="left" valign="top">

**Test data does not meet a rule check written in its own test case.**<br><br>The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** rule check: Table 005 positions 1-2 = 90 (step 1) / 02 (step 2)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Approval Number** = **`QUF388`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What is wrong.** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ❌<br>• **Actual** = `rule_checks LEG-ENTRY-MODE (step 1)` = `null` ❌<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** rule check: Table 005 positions 1-2 = 90 (step 1) / 02 (step 2)<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 70](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70>)) → `rule_checks LEG-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**41 TCs** (Main)<br>TC-025972 → TD-TC-025972.step1.purchase.json, TD-TC-025972.step2.reversal.json<br>TC-025973 → TD-TC-025973.step1.purchase.json, TD-TC-025973.step2.reversal.json<br>TC-025974 → TD-TC-025974.step1.purchase.json, TD-TC-025974.step2.timeout-reversal.json<br>TC-025975 → TD-TC-025975.step1.purchase.json, TD-TC-025975.step2.timeout-reversal.json<br>TC-025981 → TD-TC-025981.step1.purchase.json, TD-TC-025981.step2.timeout-reversal.json, TD-TC-025981.step3.timeout-reversal.json<br>TC-025982 → TD-TC-025982.step1.purchase.json, TD-TC-025982.step2.timeout-reversal.json<br>TC-026010 → TD-TC-026010.step1.purchase.json, TD-TC-026010.step2.reversal.json<br>TC-026011 → TD-TC-026011.step1.purchase.json, TD-TC-026011.step2.reversal.json<br>TC-026012 → TD-TC-026012.step1.purchase.json, TD-TC-026012.step2.timeout-reversal.json<br>TC-026013 → TD-TC-026013.step1.purchase.json, TD-TC-026013.step2.timeout-reversal.json<br>TC-026019 → TD-TC-026019.step1.purchase.json, TD-TC-026019.step2.timeout-reversal.json, TD-TC-026019.step3.timeout-reversal.json<br>TC-026020 → TD-TC-026020.step1.purchase.json, TD-TC-026020.step2.timeout-reversal.json<br>TC-026042 → TD-TC-026042.step1.purchase.json, TD-TC-026042.step2.reversal.json<br>TC-026043 → TD-TC-026043.step1.purchase.json, TD-TC-026043.step2.reversal.json<br>TC-026044 → TD-TC-026044.step1.purchase.json, TD-TC-026044.step2.timeout-reversal.json<br>TC-026045 → TD-TC-026045.step1.purchase.json, TD-TC-026045.step2.timeout-reversal.json<br>TC-026051 → TD-TC-026051.step1.purchase.json, TD-TC-026051.step2.timeout-reversal.json, TD-TC-026051.step3.timeout-reversal.json<br>TC-026052 → TD-TC-026052.step1.purchase.json, TD-TC-026052.step2.timeout-reversal.json<br>TC-026074 → TD-TC-026074.step1.purchase.json, TD-TC-026074.step2.reversal.json<br>TC-026075 → TD-TC-026075.step1.purchase.json, TD-TC-026075.step2.reversal.json<br>TC-026076 → TD-TC-026076.step1.purchase.json, TD-TC-026076.step2.timeout-reversal.json<br>TC-026077 → TD-TC-026077.step1.purchase.json, TD-TC-026077.step2.timeout-reversal.json<br>TC-026083 → TD-TC-026083.step1.purchase.json, TD-TC-026083.step2.timeout-reversal.json, TD-TC-026083.step3.timeout-reversal.json<br>TC-026084 → TD-TC-026084.step1.purchase.json, TD-TC-026084.step2.timeout-reversal.json<br>TC-026106 → TD-TC-026106.step1.purchase.json, TD-TC-026106.step2.reversal.json<br>TC-026107 → TD-TC-026107.step1.purchase.json, TD-TC-026107.step2.reversal.json<br>TC-026108 → TD-TC-026108.step1.purchase.json, TD-TC-026108.step2.timeout-reversal.json<br>TC-026109 → TD-TC-026109.step1.purchase.json, TD-TC-026109.step2.timeout-reversal.json<br>TC-026114 → TD-TC-026114.step1.purchase.json, TD-TC-026114.step2.timeout-reversal.json, TD-TC-026114.step3.timeout-reversal.json<br>TC-026115 → TD-TC-026115.step1.purchase.json, TD-TC-026115.step2.timeout-reversal.json<br>TC-026138 → TD-TC-026138.step1.purchase.json, TD-TC-026138.step2.reversal.json<br>TC-026139 → TD-TC-026139.step1.purchase.json, TD-TC-026139.step2.reversal.json<br>TC-026140 → TD-TC-026140.step1.purchase.json, TD-TC-026140.step2.timeout-reversal.json<br>TC-026141 → TD-TC-026141.step1.purchase.json, TD-TC-026141.step2.timeout-reversal.json<br>TC-026147 → TD-TC-026147.step1.purchase.json, TD-TC-026147.step2.timeout-reversal.json, TD-TC-026147.step3.timeout-reversal.json<br>TC-026148 → TD-TC-026148.step1.purchase.json, TD-TC-026148.step2.timeout-reversal.json<br>TC-026191 → TD-TC-026191.step1.purchase.json, TD-TC-026191.step2.reversal.json, TD-TC-026191.step3.reversal.json<br>TC-026193 → TD-TC-026193.step1.purchase.json, TD-TC-026193.step2.reversal.json, TD-TC-026193.step3.reversal.json<br>TC-026195 → TD-TC-026195.step1.purchase.json, TD-TC-026195.step2.reversal.json, TD-TC-026195.step3.reversal.json<br>TC-026197 → TD-TC-026197.step1.purchase.json, TD-TC-026197.step2.reversal.json, TD-TC-026197.step3.reversal.json<br>TC-026199 → TD-TC-026199.step1.purchase.json, TD-TC-026199.step2.reversal.json, TD-TC-026199.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025972** (BR33_TS3_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025972.step1.purchase.json`, `TD-TC-025972.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025972.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`28041011454271708010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`697179`**<br>• **Pointsto Redeem** = **`423575`**<br>• **Coupon ID** = **`7244105998041045798`**<br>• **Coupon Amount** = **`72264468`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`81841433859825561229438965383711143639`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`7415175003305447919`**<br><br>**Step 2 file: `TD-TC-025972.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`N95U96`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`820788`**<br>• **Pointsto Redeem** = **`031732`**<br>• **Coupon ID** = **`5182411478797203625`**<br>• **Coupon Amount** = **`67928256`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`75407556969287018416743155861645923239`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`4467392963301093625`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `Loyalty Card Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-025972.step1.purchase.json

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-025972 → TD-TC-025972.step1.purchase.json, TD-TC-025972.step2.reversal.json<br>TC-025973 → TD-TC-025973.step1.purchase.json, TD-TC-025973.step2.reversal.json<br>TC-025974 → TD-TC-025974.step1.purchase.json, TD-TC-025974.step2.timeout-reversal.json<br>TC-025975 → TD-TC-025975.step1.purchase.json, TD-TC-025975.step2.timeout-reversal.json<br>TC-026010 → TD-TC-026010.step1.purchase.json, TD-TC-026010.step2.reversal.json<br>TC-026011 → TD-TC-026011.step1.purchase.json, TD-TC-026011.step2.reversal.json<br>TC-026012 → TD-TC-026012.step1.purchase.json, TD-TC-026012.step2.timeout-reversal.json<br>TC-026013 → TD-TC-026013.step1.purchase.json, TD-TC-026013.step2.timeout-reversal.json<br>TC-026042 → TD-TC-026042.step1.purchase.json, TD-TC-026042.step2.reversal.json<br>TC-026043 → TD-TC-026043.step1.purchase.json, TD-TC-026043.step2.reversal.json<br>TC-026044 → TD-TC-026044.step1.purchase.json, TD-TC-026044.step2.timeout-reversal.json<br>TC-026045 → TD-TC-026045.step1.purchase.json, TD-TC-026045.step2.timeout-reversal.json<br>TC-026074 → TD-TC-026074.step1.purchase.json, TD-TC-026074.step2.reversal.json<br>TC-026075 → TD-TC-026075.step1.purchase.json, TD-TC-026075.step2.reversal.json<br>TC-026076 → TD-TC-026076.step1.purchase.json, TD-TC-026076.step2.timeout-reversal.json<br>TC-026077 → TD-TC-026077.step1.purchase.json, TD-TC-026077.step2.timeout-reversal.json<br>TC-026106 → TD-TC-026106.step1.purchase.json, TD-TC-026106.step2.reversal.json<br>TC-026107 → TD-TC-026107.step1.purchase.json, TD-TC-026107.step2.reversal.json<br>TC-026108 → TD-TC-026108.step1.purchase.json, TD-TC-026108.step2.timeout-reversal.json<br>TC-026109 → TD-TC-026109.step1.purchase.json, TD-TC-026109.step2.timeout-reversal.json<br>TC-026138 → TD-TC-026138.step1.purchase.json, TD-TC-026138.step2.reversal.json<br>TC-026139 → TD-TC-026139.step1.purchase.json, TD-TC-026139.step2.reversal.json<br>TC-026140 → TD-TC-026140.step1.purchase.json, TD-TC-026140.step2.timeout-reversal.json<br>TC-026141 → TD-TC-026141.step1.purchase.json, TD-TC-026141.step2.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Test data does not meet the test case's own rule check LEG-ENTRY-MODE (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Test data does not meet the test case's own rule check LEG-ENTRY-MODE (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025972** (BR33_TS3_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025972.step1.purchase.json`, `TD-TC-025972.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025972.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`28041011454271708010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`697179`**<br>• **Pointsto Redeem** = **`423575`**<br>• **Coupon ID** = **`7244105998041045798`**<br>• **Coupon Amount** = **`72264468`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`81841433859825561229438965383711143639`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`7415175003305447919`**<br><br>**Step 2 file: `TD-TC-025972.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5561608126061068`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`N95U96`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`820788`**<br>• **Pointsto Redeem** = **`031732`**<br>• **Coupon ID** = **`5182411478797203625`**<br>• **Coupon Amount** = **`67928256`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`75407556969287018416743155861645923239`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`4467392963301093625`**<br><br>**The question.** The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 → 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. ⚠️<br>• **Actual** = `rule_checks LEG-ENTRY-MODE (step 1)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 72](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72>)) → `rule_checks LEG-ENTRY-MODE (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-025902 → TD-TC-025902.step1.purchase.json, TD-TC-025902.step2.reversal.json<br>TC-025903 → TD-TC-025903.step1.purchase.json, TD-TC-025903.step2.timeout-reversal.json<br>TC-025904 → TD-TC-025904.step1.purchase.json, TD-TC-025904.step2.timeout-reversal.json<br>TC-025910 → TD-TC-025910.step1.purchase.json, TD-TC-025910.step2.timeout-reversal.json, TD-TC-025910.step3.timeout-reversal.json<br>TC-025911 → TD-TC-025911.step1.purchase.json, TD-TC-025911.step2.timeout-reversal.json<br>TC-025937 → TD-TC-025937.step1.purchase.json, TD-TC-025937.step2.reversal.json<br>TC-025938 → TD-TC-025938.step1.purchase.json, TD-TC-025938.step2.reversal.json<br>TC-025939 → TD-TC-025939.step1.purchase.json, TD-TC-025939.step2.timeout-reversal.json<br>TC-025940 → TD-TC-025940.step1.purchase.json, TD-TC-025940.step2.timeout-reversal.json<br>TC-025947 → TD-TC-025947.step1.purchase.json, TD-TC-025947.step2.timeout-reversal.json, TD-TC-025947.step3.timeout-reversal.json<br>TC-025948 → TD-TC-025948.step1.purchase.json, TD-TC-025948.step2.timeout-reversal.json<br>TC-026185 → TD-TC-026185.step1.purchase.json, TD-TC-026185.step2.reversal.json, TD-TC-026185.step3.reversal.json<br>TC-026188 → TD-TC-026188.step1.purchase.json, TD-TC-026188.step2.reversal.json, TD-TC-026188.step3.reversal.json<br>TC-026208 → TD-TC-026208.json<br>TC-026209 → TD-TC-026209.json<br>TC-026210 → TD-TC-026210.json<br>TC-026215 → TD-TC-026215.json<br>TC-026216 → TD-TC-026216.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0040' has Card Type '040', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-025901.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025902** (BR33_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025902.step1.purchase.json`, `TD-TC-025902.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025902.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040` ⚠️<br>• **Account Number** = **`5568560503666139`**<br>• **Card Discretionary Block Data** = **`31122012381040851110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-025902.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5568560503666139`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259021`**<br>• **Approval Number** = **`B4H5OB`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0040' has Card Type '040', not 020 (Credit). ⚠️<br>• **Actual** = `0040` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025902.step1.purchase.json line 10](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**106 TCs** (Main)<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json<br>TC-025961 → TD-TC-025961.json<br>TC-025976 → TD-TC-025976.json<br>TC-025979 → TD-TC-025979.step1.purchase.json, TD-TC-025979.step2.reversal.json<br>TC-025980 → TD-TC-025980.step1.purchase.json, TD-TC-025980.step2.timeout-reversal.json<br>TC-025983 → TD-TC-025983.step1.purchase.json, TD-TC-025983.step2.timeout-reversal.json<br>TC-025984 → TD-TC-025984.step1.purchase.json, TD-TC-025984.step2.timeout-reversal.json<br>TC-025985 → TD-TC-025985.step1.purchase.json, TD-TC-025985.step2.timeout-reversal.json, TD-TC-025985.step3.timeout-reversal.json, TD-TC-025985.step4.timeout-reversal.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-025987 → TD-TC-025987.step1.purchase.json, TD-TC-025987.step2.totals.json<br>TC-025988 → TD-TC-025988.json<br>TC-025989 → TD-TC-025989.json<br>TC-025990 → TD-TC-025990.json<br>TC-025993 → TD-TC-025993.json<br>TC-025994 → TD-TC-025994.json<br>TC-025995 → TD-TC-025995.json<br>TC-025996 → TD-TC-025996.json<br>TC-025997 → TD-TC-025997.json<br>TC-025998 → TD-TC-025998.json<br>TC-025999 → TD-TC-025999.json<br>TC-026014 → TD-TC-026014.json<br>TC-026017 → TD-TC-026017.step1.purchase.json, TD-TC-026017.step2.reversal.json<br>TC-026018 → TD-TC-026018.step1.purchase.json, TD-TC-026018.step2.timeout-reversal.json<br>TC-026021 → TD-TC-026021.step1.purchase.json, TD-TC-026021.step2.timeout-reversal.json<br>TC-026022 → TD-TC-026022.step1.purchase.json, TD-TC-026022.step2.timeout-reversal.json<br>TC-026023 → TD-TC-026023.step1.purchase.json, TD-TC-026023.step2.timeout-reversal.json, TD-TC-026023.step3.timeout-reversal.json, TD-TC-026023.step4.timeout-reversal.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026025 → TD-TC-026025.step1.purchase.json, TD-TC-026025.step2.totals.json<br>TC-026026 → TD-TC-026026.json<br>TC-026027 → TD-TC-026027.json<br>TC-026028 → TD-TC-026028.json<br>TC-026031 → TD-TC-026031.json<br>TC-026046 → TD-TC-026046.json<br>TC-026049 → TD-TC-026049.step1.purchase.json, TD-TC-026049.step2.reversal.json<br>TC-026050 → TD-TC-026050.step1.purchase.json, TD-TC-026050.step2.timeout-reversal.json<br>TC-026053 → TD-TC-026053.step1.purchase.json, TD-TC-026053.step2.timeout-reversal.json<br>TC-026054 → TD-TC-026054.step1.purchase.json, TD-TC-026054.step2.timeout-reversal.json<br>TC-026055 → TD-TC-026055.step1.purchase.json, TD-TC-026055.step2.timeout-reversal.json, TD-TC-026055.step3.timeout-reversal.json, TD-TC-026055.step4.timeout-reversal.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026057 → TD-TC-026057.step1.purchase.json, TD-TC-026057.step2.totals.json<br>TC-026058 → TD-TC-026058.json<br>TC-026059 → TD-TC-026059.json<br>TC-026060 → TD-TC-026060.json<br>TC-026063 → TD-TC-026063.json<br>TC-026078 → TD-TC-026078.json<br>TC-026081 → TD-TC-026081.step1.purchase.json, TD-TC-026081.step2.reversal.json<br>TC-026082 → TD-TC-026082.step1.purchase.json, TD-TC-026082.step2.timeout-reversal.json<br>TC-026085 → TD-TC-026085.step1.purchase.json, TD-TC-026085.step2.timeout-reversal.json<br>TC-026086 → TD-TC-026086.step1.purchase.json, TD-TC-026086.step2.timeout-reversal.json<br>TC-026087 → TD-TC-026087.step1.purchase.json, TD-TC-026087.step2.timeout-reversal.json, TD-TC-026087.step3.timeout-reversal.json, TD-TC-026087.step4.timeout-reversal.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026089 → TD-TC-026089.step1.purchase.json, TD-TC-026089.step2.totals.json<br>TC-026090 → TD-TC-026090.json<br>TC-026091 → TD-TC-026091.json<br>TC-026092 → TD-TC-026092.json<br>TC-026095 → TD-TC-026095.json<br>TC-026110 → TD-TC-026110.json<br>TC-026112 → TD-TC-026112.step1.purchase.json, TD-TC-026112.step2.reversal.json<br>TC-026113 → TD-TC-026113.step1.purchase.json, TD-TC-026113.step2.timeout-reversal.json<br>TC-026116 → TD-TC-026116.step1.purchase.json, TD-TC-026116.step2.timeout-reversal.json<br>TC-026117 → TD-TC-026117.step1.purchase.json, TD-TC-026117.step2.timeout-reversal.json<br>TC-026118 → TD-TC-026118.step1.purchase.json, TD-TC-026118.step2.timeout-reversal.json, TD-TC-026118.step3.timeout-reversal.json, TD-TC-026118.step4.timeout-reversal.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026120 → TD-TC-026120.step1.purchase.json, TD-TC-026120.step2.totals.json<br>TC-026121 → TD-TC-026121.json<br>TC-026122 → TD-TC-026122.json<br>TC-026126 → TD-TC-026126.json<br>TC-026127 → TD-TC-026127.json<br>TC-026142 → TD-TC-026142.json<br>TC-026145 → TD-TC-026145.step1.purchase.json, TD-TC-026145.step2.reversal.json<br>TC-026146 → TD-TC-026146.step1.purchase.json, TD-TC-026146.step2.timeout-reversal.json<br>TC-026149 → TD-TC-026149.step1.purchase.json, TD-TC-026149.step2.timeout-reversal.json<br>TC-026150 → TD-TC-026150.step1.purchase.json, TD-TC-026150.step2.timeout-reversal.json<br>TC-026151 → TD-TC-026151.step1.purchase.json, TD-TC-026151.step2.timeout-reversal.json, TD-TC-026151.step3.timeout-reversal.json, TD-TC-026151.step4.timeout-reversal.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json<br>TC-026153 → TD-TC-026153.step1.purchase.json, TD-TC-026153.step2.totals.json<br>TC-026154 → TD-TC-026154.json<br>TC-026155 → TD-TC-026155.json<br>TC-026156 → TD-TC-026156.json<br>TC-026159 → TD-TC-026159.json<br>TC-026160 → TD-TC-026160.step1.loyalty-advice.json, TD-TC-026160.step2.totals.json<br>TC-026162 → TD-TC-026162.json<br>TC-026163 → TD-TC-026163.step1.loyalty-advice.json, TD-TC-026163.step2.totals.json<br>TC-026165 → TD-TC-026165.json<br>TC-026166 → TD-TC-026166.step1.loyalty-advice.json, TD-TC-026166.step2.totals.json<br>TC-026168 → TD-TC-026168.json<br>TC-026169 → TD-TC-026169.step1.loyalty-advice.json, TD-TC-026169.step2.totals.json<br>TC-026171 → TD-TC-026171.json<br>TC-026172 → TD-TC-026172.step1.loyalty-advice.json, TD-TC-026172.step2.totals.json<br>TC-026174 → TD-TC-026174.json<br>TC-026175 → TD-TC-026175.step1.loyalty-advice.json, TD-TC-026175.step2.totals.json<br>TC-026179 → TD-TC-026179.json<br>TC-026180 → TD-TC-026180.json<br>TC-026181 → TD-TC-026181.json<br>TC-026182 → TD-TC-026182.json<br>TC-026183 → TD-TC-026183.json<br>TC-026190 → TD-TC-026190.json<br>TC-026192 → TD-TC-026192.json<br>TC-026194 → TD-TC-026194.json<br>TC-026196 → TD-TC-026196.json<br>TC-026198 → TD-TC-026198.json<br>TC-026202 → TD-TC-026202.json<br>TC-026203 → TD-TC-026203.json<br>TC-026204 → TD-TC-026204.json<br>TC-026205 → TD-TC-026205.json<br>TC-026206 → TD-TC-026206.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The file is not a Financial Transaction Request (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Regenerate the test data file.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.164** (printed 11-4), Section 11.1 Financial Transactions (Data Section No. 1): "All Financial Transaction Requests contain Element Nos. 55 and 63." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=164>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Approval Number** = **`QUF388`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**The question.** The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. ⚠️<br>• **Actual** = `Loyalty Card Transaction Request` ⚠️<br>• **Expected** = Regenerate the test data file.<br><br>**Corrected version.** Regenerate the test data file.<br><br>**Check by hand:** TD-TC-025960.step1.purchase.json

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**64 TCs** (Main)<br>TC-025890 → TD-TC-025890.json<br>TC-025891 → TD-TC-025891.json<br>TC-025892 → TD-TC-025892.json<br>TC-025893 → TD-TC-025893.json<br>TC-025894 → TD-TC-025894.json<br>TC-025895 → TD-TC-025895.json<br>TC-025896 → TD-TC-025896.json<br>TC-025897 → TD-TC-025897.json<br>TC-025898 → TD-TC-025898.json<br>TC-025899 → TD-TC-025899.json<br>TC-025900 → TD-TC-025900.json<br>TC-025905 → TD-TC-025905.json<br>TC-025906 → TD-TC-025906.json<br>TC-025907 → TD-TC-025907.json<br>TC-025908 → TD-TC-025908.step1.purchase.json, TD-TC-025908.step2.reversal.json<br>TC-025909 → TD-TC-025909.step1.purchase.json, TD-TC-025909.step2.timeout-reversal.json<br>TC-025912 → TD-TC-025912.step1.purchase.json, TD-TC-025912.step2.timeout-reversal.json<br>TC-025913 → TD-TC-025913.step1.purchase.json, TD-TC-025913.step2.timeout-reversal.json<br>TC-025914 → TD-TC-025914.step1.purchase.json, TD-TC-025914.step2.timeout-reversal.json, TD-TC-025914.step3.timeout-reversal.json, TD-TC-025914.step4.timeout-reversal.json<br>TC-025915 → TD-TC-025915.step1.purchase.json, TD-TC-025915.step2.reversal.json, TD-TC-025915.step3.totals.json<br>TC-025916 → TD-TC-025916.step1.purchase.json, TD-TC-025916.step2.totals.json<br>TC-025917 → TD-TC-025917.json<br>TC-025918 → TD-TC-025918.json<br>TC-025919 → TD-TC-025919.json<br>TC-025920 → TD-TC-025920.json<br>TC-025921 → TD-TC-025921.json<br>TC-025922 → TD-TC-025922.json<br>TC-025924 → TD-TC-025924.json<br>TC-025925 → TD-TC-025925.json<br>TC-025926 → TD-TC-025926.json<br>TC-025927 → TD-TC-025927.json<br>TC-025928 → TD-TC-025928.json<br>TC-025929 → TD-TC-025929.json<br>TC-025930 → TD-TC-025930.json<br>TC-025931 → TD-TC-025931.json<br>TC-025932 → TD-TC-025932.json<br>TC-025933 → TD-TC-025933.json<br>TC-025934 → TD-TC-025934.json<br>TC-025935 → TD-TC-025935.json<br>TC-025936 → TD-TC-025936.json<br>TC-025941 → TD-TC-025941.json<br>TC-025942 → TD-TC-025942.json<br>TC-025943 → TD-TC-025943.json<br>TC-025944 → TD-TC-025944.json<br>TC-025945 → TD-TC-025945.step1.purchase.json, TD-TC-025945.step2.reversal.json<br>TC-025946 → TD-TC-025946.step1.purchase.json, TD-TC-025946.step2.timeout-reversal.json<br>TC-025949 → TD-TC-025949.step1.purchase.json, TD-TC-025949.step2.timeout-reversal.json<br>TC-025950 → TD-TC-025950.step1.purchase.json, TD-TC-025950.step2.timeout-reversal.json<br>TC-025951 → TD-TC-025951.step1.purchase.json, TD-TC-025951.step2.timeout-reversal.json, TD-TC-025951.step3.timeout-reversal.json, TD-TC-025951.step4.timeout-reversal.json<br>TC-025952 → TD-TC-025952.step1.purchase.json, TD-TC-025952.step2.reversal.json, TD-TC-025952.step3.totals.json<br>TC-025953 → TD-TC-025953.step1.purchase.json, TD-TC-025953.step2.totals.json<br>TC-025954 → TD-TC-025954.json<br>TC-025955 → TD-TC-025955.json<br>TC-025956 → TD-TC-025956.json<br>TC-025957 → TD-TC-025957.json<br>TC-025959 → TD-TC-025959.json<br>TC-026177 → TD-TC-026177.json<br>TC-026178 → TD-TC-026178.json<br>TC-026184 → TD-TC-026184.json<br>TC-026186 → TD-TC-026186.json<br>TC-026187 → TD-TC-026187.json<br>TC-026189 → TD-TC-026189.json<br>TC-026200 → TD-TC-026200.json<br>TC-026201 → TD-TC-026201.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0040' has Card Type '040', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-025889.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025890** (BR33_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025890.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040` ⚠️<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`258901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0040' has Card Type '040', not 020 (Credit). ⚠️<br>• **Actual** = `0040` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025890.json line 10](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025890.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Table 029 Universal Unique Identifier is claimed by the test but not sent in the request)<br>`C-10`

</td>
<td align="left" valign="top">

**Table 029 Universal Unique Identifier is claimed by the test but not sent in the request.**<br><br>The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Table 029 Universal Unique Identifier in Segment 111 (or the test kept out of ready)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.415** (printed 13-82), Element 111 Variable Information Indicator (Chapter 13): "Fixed length of 3 alphanumeric characters" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=415>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.560** (printed Appendix I-18): definition of Table 029 Universal Unique Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=560>)<br>
**Compendium p.232**: Table 029 Universal Unique Identifier, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-025960.step1.purchase.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`31031019593388021110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`076690`**<br>• **Pointsto Redeem** = **`963947`**<br>• **Coupon ID** = **`5220312399542668281`**<br>• **Coupon Amount** = **`54185511`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`25053942068204728356593852548325402785`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`3384975883098741951`**<br><br>**Step 2 file: `TD-TC-025960.step2.reversal.json`**<br>`Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5560943194688547`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259601`**<br>• **Approval Number** = **`QUF388`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Loyalty Card Data Segment (Segment 108)**, Length **`120`**<br>• **Loyalty Program ID** = **`659366`**<br>• **Pointsto Redeem** = **`404116`**<br>• **Coupon ID** = **`9893826249214870770`**<br>• **Coupon Amount** = **`11037145`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`19375874138676354238218895019277009243`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`5842202255131075654`**<br><br>**What is wrong.** The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled. ❌<br>• **Actual** = `Segment 111 tables sent: ` ❌<br>• **Expected** = Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item.<br><br>**Corrected version.** Table 029 Universal Unique Identifier in Segment 111 (or the test kept out of ready)<br><br>**Check by hand:** step 1, [TD-TC-025960.step1.purchase.json](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025976 → TD-TC-025976.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Same request as another test case (difference only on the device / response side))<br>`C-08`

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** requests that differ, or the same expected Response Code<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025976** (BR33_TS3_TC7)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with avs = true<br>**File:** `TD-TC-025976.json`, status `blocked_verification`<br><br>**Step 1: Message type.** `Loyalty Card Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 108). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5569741381310276`**<br>• **Card Discretionary Block Data** = **`32071012796528502410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Loyalty Card Data Segment (Segment 108), Length `120`.**<br>• **Loyalty Program ID** = **`952249`**<br>• **Pointsto Redeem** = **`280778`**<br>• **Coupon ID** = **`1953227481757723232`**<br>• **Coupon Amount** = **`94214483`**<br>• **Payment Tender Type** = **`VS`**<br>• **Loyalty Track2Data** = **`13942483966465884607167639622614494851`**<br>• **Loyalty Information Version** = **`1`**<br>• **Unit of Work** = **`8118602509591055728`**<br><br>**What is wrong.** Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS. ❌<br>• **Actual** = `expected 4 vs 0` ❌<br>• **Expected** = Check the difference on the device / in the response; optionally use another card.<br><br>**Corrected version.** requests that differ, or the same expected Response Code<br><br>**Check by hand:** TD-TC-025976.json vs TD-TC-025961.json

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**78 TCs** (Main)<br>TC-025908 → TD-TC-025908.step1.purchase.json, TD-TC-025908.step2.reversal.json<br>TC-025909 → TD-TC-025909.step1.purchase.json, TD-TC-025909.step2.timeout-reversal.json<br>TC-025910 → TD-TC-025910.step1.purchase.json, TD-TC-025910.step2.timeout-reversal.json, TD-TC-025910.step3.timeout-reversal.json<br>TC-025912 → TD-TC-025912.step1.purchase.json, TD-TC-025912.step2.timeout-reversal.json<br>TC-025913 → TD-TC-025913.step1.purchase.json, TD-TC-025913.step2.timeout-reversal.json<br>TC-025914 → TD-TC-025914.step1.purchase.json, TD-TC-025914.step2.timeout-reversal.json, TD-TC-025914.step3.timeout-reversal.json, TD-TC-025914.step4.timeout-reversal.json<br>TC-025945 → TD-TC-025945.step1.purchase.json, TD-TC-025945.step2.reversal.json<br>TC-025946 → TD-TC-025946.step1.purchase.json, TD-TC-025946.step2.timeout-reversal.json<br>TC-025947 → TD-TC-025947.step1.purchase.json, TD-TC-025947.step2.timeout-reversal.json, TD-TC-025947.step3.timeout-reversal.json<br>TC-025949 → TD-TC-025949.step1.purchase.json, TD-TC-025949.step2.timeout-reversal.json<br>TC-025950 → TD-TC-025950.step1.purchase.json, TD-TC-025950.step2.timeout-reversal.json<br>TC-025951 → TD-TC-025951.step1.purchase.json, TD-TC-025951.step2.timeout-reversal.json, TD-TC-025951.step3.timeout-reversal.json, TD-TC-025951.step4.timeout-reversal.json<br>TC-025952 → TD-TC-025952.step1.purchase.json, TD-TC-025952.step2.reversal.json, TD-TC-025952.step3.totals.json<br>TC-025960 → TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json<br>TC-025979 → TD-TC-025979.step1.purchase.json, TD-TC-025979.step2.reversal.json<br>TC-025980 → TD-TC-025980.step1.purchase.json, TD-TC-025980.step2.timeout-reversal.json<br>TC-025981 → TD-TC-025981.step1.purchase.json, TD-TC-025981.step2.timeout-reversal.json, TD-TC-025981.step3.timeout-reversal.json<br>TC-025983 → TD-TC-025983.step1.purchase.json, TD-TC-025983.step2.timeout-reversal.json<br>TC-025984 → TD-TC-025984.step1.purchase.json, TD-TC-025984.step2.timeout-reversal.json<br>TC-025985 → TD-TC-025985.step1.purchase.json, TD-TC-025985.step2.timeout-reversal.json, TD-TC-025985.step3.timeout-reversal.json, TD-TC-025985.step4.timeout-reversal.json<br>TC-025986 → TD-TC-025986.step1.purchase.json, TD-TC-025986.step2.reversal.json, TD-TC-025986.step3.totals.json<br>TC-025996 → TD-TC-025996.json<br>TC-025997 → TD-TC-025997.json<br>TC-025998 → TD-TC-025998.json<br>TC-026017 → TD-TC-026017.step1.purchase.json, TD-TC-026017.step2.reversal.json<br>TC-026018 → TD-TC-026018.step1.purchase.json, TD-TC-026018.step2.timeout-reversal.json<br>TC-026019 → TD-TC-026019.step1.purchase.json, TD-TC-026019.step2.timeout-reversal.json, TD-TC-026019.step3.timeout-reversal.json<br>TC-026021 → TD-TC-026021.step1.purchase.json, TD-TC-026021.step2.timeout-reversal.json<br>TC-026022 → TD-TC-026022.step1.purchase.json, TD-TC-026022.step2.timeout-reversal.json<br>TC-026023 → TD-TC-026023.step1.purchase.json, TD-TC-026023.step2.timeout-reversal.json, TD-TC-026023.step3.timeout-reversal.json, TD-TC-026023.step4.timeout-reversal.json<br>TC-026024 → TD-TC-026024.step1.purchase.json, TD-TC-026024.step2.reversal.json, TD-TC-026024.step3.totals.json<br>TC-026049 → TD-TC-026049.step1.purchase.json, TD-TC-026049.step2.reversal.json<br>TC-026050 → TD-TC-026050.step1.purchase.json, TD-TC-026050.step2.timeout-reversal.json<br>TC-026051 → TD-TC-026051.step1.purchase.json, TD-TC-026051.step2.timeout-reversal.json, TD-TC-026051.step3.timeout-reversal.json<br>TC-026053 → TD-TC-026053.step1.purchase.json, TD-TC-026053.step2.timeout-reversal.json<br>TC-026054 → TD-TC-026054.step1.purchase.json, TD-TC-026054.step2.timeout-reversal.json<br>TC-026055 → TD-TC-026055.step1.purchase.json, TD-TC-026055.step2.timeout-reversal.json, TD-TC-026055.step3.timeout-reversal.json, TD-TC-026055.step4.timeout-reversal.json<br>TC-026056 → TD-TC-026056.step1.purchase.json, TD-TC-026056.step2.reversal.json, TD-TC-026056.step3.totals.json<br>TC-026081 → TD-TC-026081.step1.purchase.json, TD-TC-026081.step2.reversal.json<br>TC-026082 → TD-TC-026082.step1.purchase.json, TD-TC-026082.step2.timeout-reversal.json<br>TC-026083 → TD-TC-026083.step1.purchase.json, TD-TC-026083.step2.timeout-reversal.json, TD-TC-026083.step3.timeout-reversal.json<br>TC-026085 → TD-TC-026085.step1.purchase.json, TD-TC-026085.step2.timeout-reversal.json<br>TC-026086 → TD-TC-026086.step1.purchase.json, TD-TC-026086.step2.timeout-reversal.json<br>TC-026087 → TD-TC-026087.step1.purchase.json, TD-TC-026087.step2.timeout-reversal.json, TD-TC-026087.step3.timeout-reversal.json, TD-TC-026087.step4.timeout-reversal.json<br>TC-026088 → TD-TC-026088.step1.purchase.json, TD-TC-026088.step2.reversal.json, TD-TC-026088.step3.totals.json<br>TC-026112 → TD-TC-026112.step1.purchase.json, TD-TC-026112.step2.reversal.json<br>TC-026113 → TD-TC-026113.step1.purchase.json, TD-TC-026113.step2.timeout-reversal.json<br>TC-026114 → TD-TC-026114.step1.purchase.json, TD-TC-026114.step2.timeout-reversal.json, TD-TC-026114.step3.timeout-reversal.json<br>TC-026116 → TD-TC-026116.step1.purchase.json, TD-TC-026116.step2.timeout-reversal.json<br>TC-026117 → TD-TC-026117.step1.purchase.json, TD-TC-026117.step2.timeout-reversal.json<br>TC-026118 → TD-TC-026118.step1.purchase.json, TD-TC-026118.step2.timeout-reversal.json, TD-TC-026118.step3.timeout-reversal.json, TD-TC-026118.step4.timeout-reversal.json<br>TC-026119 → TD-TC-026119.step1.purchase.json, TD-TC-026119.step2.reversal.json, TD-TC-026119.step3.totals.json<br>TC-026145 → TD-TC-026145.step1.purchase.json, TD-TC-026145.step2.reversal.json<br>TC-026146 → TD-TC-026146.step1.purchase.json, TD-TC-026146.step2.timeout-reversal.json<br>TC-026147 → TD-TC-026147.step1.purchase.json, TD-TC-026147.step2.timeout-reversal.json, TD-TC-026147.step3.timeout-reversal.json<br>TC-026149 → TD-TC-026149.step1.purchase.json, TD-TC-026149.step2.timeout-reversal.json<br>TC-026150 → TD-TC-026150.step1.purchase.json, TD-TC-026150.step2.timeout-reversal.json<br>TC-026151 → TD-TC-026151.step1.purchase.json, TD-TC-026151.step2.timeout-reversal.json, TD-TC-026151.step3.timeout-reversal.json, TD-TC-026151.step4.timeout-reversal.json<br>TC-026152 → TD-TC-026152.step1.purchase.json, TD-TC-026152.step2.reversal.json, TD-TC-026152.step3.totals.json<br>TC-026159 → TD-TC-026159.json<br>TC-026160 → TD-TC-026160.step1.loyalty-advice.json, TD-TC-026160.step2.totals.json<br>TC-026162 → TD-TC-026162.json<br>TC-026163 → TD-TC-026163.step1.loyalty-advice.json, TD-TC-026163.step2.totals.json<br>TC-026165 → TD-TC-026165.json<br>TC-026166 → TD-TC-026166.step1.loyalty-advice.json, TD-TC-026166.step2.totals.json<br>TC-026168 → TD-TC-026168.json<br>TC-026169 → TD-TC-026169.step1.loyalty-advice.json, TD-TC-026169.step2.totals.json<br>TC-026171 → TD-TC-026171.json<br>TC-026172 → TD-TC-026172.step1.loyalty-advice.json, TD-TC-026172.step2.totals.json<br>TC-026174 → TD-TC-026174.json<br>TC-026175 → TD-TC-026175.step1.loyalty-advice.json, TD-TC-026175.step2.totals.json<br>TC-026185 → TD-TC-026185.step1.purchase.json, TD-TC-026185.step2.reversal.json, TD-TC-026185.step3.reversal.json<br>TC-026188 → TD-TC-026188.step1.purchase.json, TD-TC-026188.step2.reversal.json, TD-TC-026188.step3.reversal.json<br>TC-026191 → TD-TC-026191.step1.purchase.json, TD-TC-026191.step2.reversal.json, TD-TC-026191.step3.reversal.json<br>TC-026193 → TD-TC-026193.step1.purchase.json, TD-TC-026193.step2.reversal.json, TD-TC-026193.step3.reversal.json<br>TC-026195 → TD-TC-026195.step1.purchase.json, TD-TC-026195.step2.reversal.json, TD-TC-026195.step3.reversal.json<br>TC-026197 → TD-TC-026197.step1.purchase.json, TD-TC-026197.step2.reversal.json, TD-TC-026197.step3.reversal.json<br>TC-026199 → TD-TC-026199.step1.purchase.json, TD-TC-026199.step2.reversal.json, TD-TC-026199.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025915.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025908** (BR33_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-025908.step1.purchase.json`, `TD-TC-025908.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025908.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5561481698075548`**<br>• **Card Discretionary Block Data** = **`31062012118692247910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-025908.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `040`<br>• **Account Number** = **`5561481698075548`**<br>• **Card Discretionary Block Data** = **`3106`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`259081`**<br>• **Approval Number** = **`TDY438`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**27 TCs** (Main)<br>TC-025890 → TD-TC-025890.json<br>TC-025896 → TD-TC-025896.json<br>TC-025897 → TD-TC-025897.json<br>TC-025905 → TD-TC-025905.json<br>TC-025926 → TD-TC-025926.json<br>TC-025932 → TD-TC-025932.json<br>TC-025933 → TD-TC-025933.json<br>TC-025941 → TD-TC-025941.json<br>TC-025961 → TD-TC-025961.json<br>TC-025976 → TD-TC-025976.json<br>TC-025999 → TD-TC-025999.json<br>TC-026014 → TD-TC-026014.json<br>TC-026031 → TD-TC-026031.json<br>TC-026046 → TD-TC-026046.json<br>TC-026063 → TD-TC-026063.json<br>TC-026078 → TD-TC-026078.json<br>TC-026095 → TD-TC-026095.json<br>TC-026110 → TD-TC-026110.json<br>TC-026127 → TD-TC-026127.json<br>TC-026142 → TD-TC-026142.json<br>TC-026207 → TD-TC-026207.json<br>TC-026208 → TD-TC-026208.json<br>TC-026209 → TD-TC-026209.json<br>TC-026210 → TD-TC-026210.json<br>TC-026212 → TD-TC-026212.json<br>TC-026213 → TD-TC-026213.json<br>TC-026215 → TD-TC-026215.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025890** (BR33_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025890.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533294894393242`**<br>• **Card Discretionary Block Data** = **`29022013975403846910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`258901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-026216 → TD-TC-026216.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026216** (BR33_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-026216.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `040`<br>• **Account Number** = **`5533043263220811`**<br>• **Card Discretionary Block Data** = **`28042014651363857110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 234](<../../../../30_11_11_full_run/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-025960`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment length: ATL105 Field Separator rule of the segment is unclear.**<br><br>Worklist main B S-03 (30-11): opened both TD files of TC-025960 - the segment is the Loyalty Card Data Segment 108; the v2026-5 separator rules SEG-RULE-235 (Seg 153) and SEG-RULE-247 (Seg 154) do not cover it, so the point stays open for the SME.<br><br>**Action:** Field Separator rule of Segment 108 to confirm<br><br>**Recorded review:** `f5c21fa5`; **NEEDS_SME**; confidence `low`; rules read: SEG-RULE-002<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Loyalty Card Data Segment (Segment 108) → SegmentLength`<br><br>**Step 2: What the test data sends / setup.** `120` ⚠️<br><br>**Step 3: Conclusion.** Worklist main B S-03 (30-11): opened both TD files of TC-025960 - the segment is the Loyalty Card Data Segment 108; the v2026-5 separator rules SEG-RULE-235 (Seg 153) and SEG-RULE-247 (Seg 154) do not cover it, so the point stays open for the SME. ⚠️<br><br>**Step 4: Action.** Field Separator rule of Segment 108 to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-025960`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment length: ATL105 Field Separator rule of the segment is unclear.**<br><br>Worklist main C7 (30-11): opened both TD files of TC-025960 - Segment 108's length depends on a Field Separator rule that SEG-RULE-235/247 (Seg 153/154) do not cover; S-xx point stays with the SME.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `c91c4581`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025960** (BR33_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025960.step1.purchase.json`, `TD-TC-025960.step2.reversal.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Loyalty Card Data Segment → SegmentLength`<br><br>**Step 2: What the test data sends / setup.** `120` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened both TD files of TC-025960 - Segment 108's length depends on a Field Separator rule that SEG-RULE-235/247 (Seg 153/154) do not cover; S-xx point stays with the SME. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-025915`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-025915 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `b7ac79e1`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025915** (BR33_TS1_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-025915.step1.purchase.json`, `TD-TC-025915.step2.reversal.json`, `TD-TC-025915.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case step 2 expected_response`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG) - no Response Code stated for the reversal step` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-025915 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-025904 → TD-TC-025904.step1.purchase.json, TD-TC-025904.step2.timeout-reversal.json<br>TC-025938 → TD-TC-025938.step1.purchase.json, TD-TC-025938.step2.reversal.json<br>TC-025940 → TD-TC-025940.step1.purchase.json, TD-TC-025940.step2.timeout-reversal.json<br>TC-025973 → TD-TC-025973.step1.purchase.json, TD-TC-025973.step2.reversal.json<br>TC-025975 → TD-TC-025975.step1.purchase.json, TD-TC-025975.step2.timeout-reversal.json<br>TC-026011 → TD-TC-026011.step1.purchase.json, TD-TC-026011.step2.reversal.json<br>TC-026013 → TD-TC-026013.step1.purchase.json, TD-TC-026013.step2.timeout-reversal.json<br>TC-026043 → TD-TC-026043.step1.purchase.json, TD-TC-026043.step2.reversal.json<br>TC-026045 → TD-TC-026045.step1.purchase.json, TD-TC-026045.step2.timeout-reversal.json<br>TC-026075 → TD-TC-026075.step1.purchase.json, TD-TC-026075.step2.reversal.json<br>TC-026077 → TD-TC-026077.step1.purchase.json, TD-TC-026077.step2.timeout-reversal.json<br>TC-026107 → TD-TC-026107.step1.purchase.json, TD-TC-026107.step2.reversal.json<br>TC-026109 → TD-TC-026109.step1.purchase.json, TD-TC-026109.step2.timeout-reversal.json<br>TC-026139 → TD-TC-026139.step1.purchase.json, TD-TC-026139.step2.reversal.json<br>TC-026141 → TD-TC-026141.step1.purchase.json, TD-TC-026141.step2.timeout-reversal.json<br>TC-026207 → TD-TC-026207.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025904** (BR33_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025904.step1.purchase.json`, `TD-TC-025904.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-025904.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-026014 → TD-TC-026014.json<br>TC-026046 → TD-TC-026046.json<br>TC-026078 → TD-TC-026078.json<br>TC-026110 → TD-TC-026110.json<br>TC-026142 → TD-TC-026142.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Apart from the Sequence Number the message is identical to TC-025999 (all segments compared). TC-025999 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Check the difference on the device / in the response; optionally use another card.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026014** (BR33_TS4_TC6)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with avs = true<br>**File:** `TD-TC-026014.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `TD-TC-026014.json vs TD-TC-025999.json`<br><br>**Step 2: What the test data sends / setup.** `expected 4 vs 0` ⚠️<br><br>**Step 3: Conclusion.** Apart from the Sequence Number the message is identical to TC-025999 (all segments compared). TC-025999 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS. ⚠️<br><br>**Step 4: Action.** Check the difference on the device / in the response; optionally use another card.

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-025901`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both TD files of TC-025901 - a First Data Loyalty test sends Card Type 040, which Appendix E lists as Loyalty; the validator's demand for Credit 020 does not fit this card.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `8acaae58`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025901** (BR33_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025901.step1.purchase.json`, `TD-TC-025901.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0040 / 8040 (Card Type 040)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both TD files of TC-025901 - a First Data Loyalty test sends Card Type 040, which Appendix E lists as Loyalty; the validator's demand for Credit 020 does not fit this card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-025889`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-025889.json - Card Type 040 is the Appendix E Loyalty code, fitting a First Data Loyalty purchase; the Credit 020 expectation is wrong.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `7e775c6f`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0040 (Card Type 040)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-025889.json - Card Type 040 is the Appendix E Loyalty code, fitting a First Data Loyalty purchase; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-025902`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both TD files of TC-025902 - the reversal deliberately uses another Terminal Identifier (the rule under test); the generated terminal is an environment value per the BA/dev decision on C-07, not a test data defect.<br><br>**Conclusion:** -<br><br>**Recorded review:** `0ce9285e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_loyalty_solutions_loyalty/First_Data_Loyalty_solutions_Loyalty_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025902** (BR33_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025902.step1.purchase.json`, `TD-TC-025902.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-025902.step2.reversal.json → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both TD files of TC-025902 - the reversal deliberately uses another Terminal Identifier (the rule under test); the generated terminal is an environment value per the BA/dev decision on C-07, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
</tbody>
</table>
