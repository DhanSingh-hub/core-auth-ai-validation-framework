# Run Set 30-11-2026: Defect Sheet (Discover Network Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/discover_network_credit/test_cases/test_cases.jsonl>) (820 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/discover_network_credit/test_data>) (1,413 files)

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

**Main:** `atl105-full-generated-7dacbd0a37`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `discover_network_credit:main:20261130-222225-4a8efc` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 819 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Discover_Network_Credit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md>) · easy-read: [Discover_Network_Credit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md>)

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

1-8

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

9-12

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

13-23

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

24-30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (7 results)

</td>
<td align="left" valign="top">

24-30

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 7 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `discover_network_credit@20261130-222225-4a8efc`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**28 TCs** (Main)<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json<br>TC-011128 → TD-TC-011128.step1.auth-only.json, TD-TC-011128.step2.totals.json<br>TC-011150 → TD-TC-011150.step1.auth-only.json, TD-TC-011150.step2.completion.json, TD-TC-011150.step3.totals.json<br>TC-011151 → TD-TC-011151.step1.auth-only.json, TD-TC-011151.step2.totals.json<br>TC-011173 → TD-TC-011173.step1.auth-only.json, TD-TC-011173.step2.completion.json, TD-TC-011173.step3.totals.json<br>TC-011174 → TD-TC-011174.step1.auth-only.json, TD-TC-011174.step2.totals.json<br>TC-011193 → TD-TC-011193.step1.auth-only.json, TD-TC-011193.step2.completion.json, TD-TC-011193.step3.totals.json<br>TC-011194 → TD-TC-011194.step1.auth-only.json, TD-TC-011194.step2.totals.json<br>TC-011213 → TD-TC-011213.step1.auth-only.json, TD-TC-011213.step2.completion.json, TD-TC-011213.step3.totals.json<br>TC-011214 → TD-TC-011214.step1.auth-only.json, TD-TC-011214.step2.totals.json<br>TC-011233 → TD-TC-011233.step1.auth-only.json, TD-TC-011233.step2.completion.json, TD-TC-011233.step3.totals.json<br>TC-011234 → TD-TC-011234.step1.auth-only.json, TD-TC-011234.step2.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011254 → TD-TC-011254.step1.auth-only.json, TD-TC-011254.step2.totals.json<br>TC-011273 → TD-TC-011273.step1.auth-only.json, TD-TC-011273.step2.completion.json, TD-TC-011273.step3.totals.json<br>TC-011274 → TD-TC-011274.step1.auth-only.json, TD-TC-011274.step2.totals.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011288 → TD-TC-011288.step1.moto-auth-only.json, TD-TC-011288.step2.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011318 → TD-TC-011318.step1.moto-auth-only.json, TD-TC-011318.step2.totals.json<br>TC-011326 → TD-TC-011326.step1.return.json, TD-TC-011326.step2.void-return.json, TD-TC-011326.step3.totals.json<br>TC-011335 → TD-TC-011335.step1.return.json, TD-TC-011335.step2.void-return.json, TD-TC-011335.step3.totals.json<br>TC-011344 → TD-TC-011344.step1.return.json, TD-TC-011344.step2.void-return.json, TD-TC-011344.step3.totals.json<br>TC-011353 → TD-TC-011353.step1.return.json, TD-TC-011353.step2.void-return.json, TD-TC-011353.step3.totals.json<br>TC-011361 → TD-TC-011361.step1.return.json, TD-TC-011361.step2.void-return.json, TD-TC-011361.step3.totals.json<br>TC-011369 → TD-TC-011369.step1.return.json, TD-TC-011369.step2.void-return.json, TD-TC-011369.step3.totals.json<br>TC-011377 → TD-TC-011377.step1.return.json, TD-TC-011377.step2.void-return.json, TD-TC-011377.step3.totals.json<br>TC-011385 → TD-TC-011385.step1.return.json, TD-TC-011385.step2.void-return.json, TD-TC-011385.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-011127.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`6011852176754164`**<br>• **Card Discretionary Block Data** = **`290120169902780`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`111271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-011127.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011852176754164`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`111271`**<br>• **Approval Number** = **`IYHBXU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-011127.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`GMRU94LB`**<br>• **Software Version** = **`5ACRRUMP`**<br>• **Firmware Version** = **`JE68TQDM`**<br>• **Sequence Number** = **`111272`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DS  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** Count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-011127.step3.totals.json line 5](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**270 TCs** (Main)<br>TC-010774 → TD-TC-010774.step1.purchase.json, TD-TC-010774.step2.reversal.json<br>TC-010775 → TD-TC-010775.step1.purchase.json, TD-TC-010775.step2.timeout-reversal.json<br>TC-010776 → TD-TC-010776.step1.purchase.json, TD-TC-010776.step2.timeout-reversal.json<br>TC-010784 → TD-TC-010784.step1.purchase.json, TD-TC-010784.step2.timeout-reversal.json, TD-TC-010784.step3.timeout-reversal.json<br>TC-010785 → TD-TC-010785.step1.purchase.json, TD-TC-010785.step2.timeout-reversal.json<br>TC-010816 → TD-TC-010816.step1.purchase.json, TD-TC-010816.step2.reversal.json<br>TC-010817 → TD-TC-010817.step1.purchase.json, TD-TC-010817.step2.reversal.json<br>TC-010818 → TD-TC-010818.step1.purchase.json, TD-TC-010818.step2.timeout-reversal.json<br>TC-010819 → TD-TC-010819.step1.purchase.json, TD-TC-010819.step2.timeout-reversal.json<br>TC-010828 → TD-TC-010828.step1.purchase.json, TD-TC-010828.step2.timeout-reversal.json, TD-TC-010828.step3.timeout-reversal.json<br>TC-010829 → TD-TC-010829.step1.purchase.json, TD-TC-010829.step2.timeout-reversal.json<br>TC-010840 → TD-TC-010840.json<br>TC-010858 → TD-TC-010858.step1.purchase.json, TD-TC-010858.step2.reversal.json<br>TC-010859 → TD-TC-010859.step1.purchase.json, TD-TC-010859.step2.reversal.json<br>TC-010860 → TD-TC-010860.step1.purchase.json, TD-TC-010860.step2.timeout-reversal.json<br>TC-010861 → TD-TC-010861.step1.purchase.json, TD-TC-010861.step2.timeout-reversal.json<br>TC-010870 → TD-TC-010870.step1.purchase.json, TD-TC-010870.step2.timeout-reversal.json, TD-TC-010870.step3.timeout-reversal.json<br>TC-010871 → TD-TC-010871.step1.purchase.json, TD-TC-010871.step2.timeout-reversal.json<br>TC-010881 → TD-TC-010881.json<br>TC-010898 → TD-TC-010898.step1.purchase.json, TD-TC-010898.step2.reversal.json<br>TC-010899 → TD-TC-010899.step1.purchase.json, TD-TC-010899.step2.reversal.json<br>TC-010900 → TD-TC-010900.step1.purchase.json, TD-TC-010900.step2.timeout-reversal.json<br>TC-010901 → TD-TC-010901.step1.purchase.json, TD-TC-010901.step2.timeout-reversal.json<br>TC-010909 → TD-TC-010909.step1.purchase.json, TD-TC-010909.step2.timeout-reversal.json, TD-TC-010909.step3.timeout-reversal.json<br>TC-010910 → TD-TC-010910.step1.purchase.json, TD-TC-010910.step2.timeout-reversal.json<br>TC-010920 → TD-TC-010920.json<br>TC-010936 → TD-TC-010936.step1.purchase.json, TD-TC-010936.step2.reversal.json<br>TC-010937 → TD-TC-010937.step1.purchase.json, TD-TC-010937.step2.reversal.json<br>TC-010938 → TD-TC-010938.step1.purchase.json, TD-TC-010938.step2.timeout-reversal.json<br>TC-010939 → TD-TC-010939.step1.purchase.json, TD-TC-010939.step2.timeout-reversal.json<br>TC-010948 → TD-TC-010948.step1.purchase.json, TD-TC-010948.step2.timeout-reversal.json, TD-TC-010948.step3.timeout-reversal.json<br>TC-010949 → TD-TC-010949.step1.purchase.json, TD-TC-010949.step2.timeout-reversal.json<br>TC-010959 → TD-TC-010959.json<br>TC-010976 → TD-TC-010976.step1.purchase.json, TD-TC-010976.step2.reversal.json<br>TC-010977 → TD-TC-010977.step1.purchase.json, TD-TC-010977.step2.reversal.json<br>TC-010978 → TD-TC-010978.step1.purchase.json, TD-TC-010978.step2.timeout-reversal.json<br>TC-010979 → TD-TC-010979.step1.purchase.json, TD-TC-010979.step2.timeout-reversal.json<br>TC-010987 → TD-TC-010987.step1.purchase.json, TD-TC-010987.step2.timeout-reversal.json, TD-TC-010987.step3.timeout-reversal.json<br>TC-010988 → TD-TC-010988.step1.purchase.json, TD-TC-010988.step2.timeout-reversal.json<br>TC-010998 → TD-TC-010998.json<br>TC-011015 → TD-TC-011015.step1.purchase.json, TD-TC-011015.step2.reversal.json<br>TC-011016 → TD-TC-011016.step1.purchase.json, TD-TC-011016.step2.reversal.json<br>TC-011017 → TD-TC-011017.step1.purchase.json, TD-TC-011017.step2.timeout-reversal.json<br>TC-011018 → TD-TC-011018.step1.purchase.json, TD-TC-011018.step2.timeout-reversal.json<br>TC-011028 → TD-TC-011028.step1.purchase.json, TD-TC-011028.step2.timeout-reversal.json, TD-TC-011028.step3.timeout-reversal.json<br>TC-011029 → TD-TC-011029.step1.purchase.json, TD-TC-011029.step2.timeout-reversal.json<br>TC-011039 → TD-TC-011039.json<br>TC-011055 → TD-TC-011055.step1.purchase.json, TD-TC-011055.step2.reversal.json<br>TC-011056 → TD-TC-011056.step1.purchase.json, TD-TC-011056.step2.reversal.json<br>TC-011057 → TD-TC-011057.step1.purchase.json, TD-TC-011057.step2.timeout-reversal.json<br>TC-011058 → TD-TC-011058.step1.purchase.json, TD-TC-011058.step2.timeout-reversal.json<br>TC-011066 → TD-TC-011066.step1.purchase.json, TD-TC-011066.step2.timeout-reversal.json, TD-TC-011066.step3.timeout-reversal.json<br>TC-011067 → TD-TC-011067.step1.purchase.json, TD-TC-011067.step2.timeout-reversal.json<br>TC-011077 → TD-TC-011077.json<br>TC-011082 → TD-TC-011082.step1.moto-purchase.json, TD-TC-011082.step2.moto-reversal.json<br>TC-011083 → TD-TC-011083.step1.moto-purchase.json, TD-TC-011083.step2.moto-reversal.json<br>TC-011084 → TD-TC-011084.step1.moto-purchase.json, TD-TC-011084.step2.timeout-reversal.json<br>TC-011085 → TD-TC-011085.step1.moto-purchase.json, TD-TC-011085.step2.timeout-reversal.json<br>TC-011089 → TD-TC-011089.step1.moto-purchase.json, TD-TC-011089.step2.moto-reversal.json, TD-TC-011089.step3.moto-reversal.json<br>TC-011090 → TD-TC-011090.step1.moto-purchase.json, TD-TC-011090.step2.timeout-reversal.json, TD-TC-011090.step3.timeout-reversal.json<br>TC-011094 → TD-TC-011094.json<br>TC-011096 → TD-TC-011096.step1.moto-purchase.json, TD-TC-011096.step2.moto-reversal.json<br>TC-011097 → TD-TC-011097.step1.moto-purchase.json, TD-TC-011097.step2.moto-reversal.json<br>TC-011098 → TD-TC-011098.step1.moto-purchase.json, TD-TC-011098.step2.timeout-reversal.json<br>TC-011099 → TD-TC-011099.step1.moto-purchase.json, TD-TC-011099.step2.timeout-reversal.json<br>TC-011103 → TD-TC-011103.step1.moto-purchase.json, TD-TC-011103.step2.moto-reversal.json, TD-TC-011103.step3.moto-reversal.json<br>TC-011104 → TD-TC-011104.step1.moto-purchase.json, TD-TC-011104.step2.timeout-reversal.json, TD-TC-011104.step3.timeout-reversal.json<br>TC-011108 → TD-TC-011108.json<br>TC-011110 → TD-TC-011110.step1.auth-only.json, TD-TC-011110.step2.cancellation.json<br>TC-011111 → TD-TC-011111.step1.auth-only.json, TD-TC-011111.step2.cancellation.json<br>TC-011112 → TD-TC-011112.step1.auth-only.json, TD-TC-011112.step2.completion.json<br>TC-011113 → TD-TC-011113.step1.auth-only.json, TD-TC-011113.step2.completion.json<br>TC-011124 → TD-TC-011124.step1.auth-only.json, TD-TC-011124.step2.cancellation.json, TD-TC-011124.step3.cancellation.json<br>TC-011130 → TD-TC-011130.step1.auth-only.json, TD-TC-011130.step2.completion.json<br>TC-011131 → TD-TC-011131.json<br>TC-011133 → TD-TC-011133.step1.auth-only.json, TD-TC-011133.step2.cancellation.json<br>TC-011134 → TD-TC-011134.step1.auth-only.json, TD-TC-011134.step2.cancellation.json<br>TC-011135 → TD-TC-011135.step1.auth-only.json, TD-TC-011135.step2.completion.json<br>TC-011136 → TD-TC-011136.step1.auth-only.json, TD-TC-011136.step2.completion.json<br>TC-011147 → TD-TC-011147.step1.auth-only.json, TD-TC-011147.step2.cancellation.json, TD-TC-011147.step3.cancellation.json<br>TC-011153 → TD-TC-011153.step1.auth-only.json, TD-TC-011153.step2.completion.json<br>TC-011154 → TD-TC-011154.json<br>TC-011158 → TD-TC-011158.step1.auth-only.json, TD-TC-011158.step2.cancellation.json<br>TC-011159 → TD-TC-011159.step1.auth-only.json, TD-TC-011159.step2.cancellation.json<br>TC-011160 → TD-TC-011160.step1.auth-only.json, TD-TC-011160.step2.completion.json<br>TC-011161 → TD-TC-011161.step1.auth-only.json, TD-TC-011161.step2.completion.json<br>TC-011170 → TD-TC-011170.step1.auth-only.json, TD-TC-011170.step2.cancellation.json, TD-TC-011170.step3.cancellation.json<br>TC-011175 → TD-TC-011175.step1.auth-only.json, TD-TC-011175.step2.completion.json<br>TC-011176 → TD-TC-011176.json<br>TC-011178 → TD-TC-011178.step1.auth-only.json, TD-TC-011178.step2.cancellation.json<br>TC-011179 → TD-TC-011179.step1.auth-only.json, TD-TC-011179.step2.cancellation.json<br>TC-011180 → TD-TC-011180.step1.auth-only.json, TD-TC-011180.step2.completion.json<br>TC-011181 → TD-TC-011181.step1.auth-only.json, TD-TC-011181.step2.completion.json<br>TC-011190 → TD-TC-011190.step1.auth-only.json, TD-TC-011190.step2.cancellation.json, TD-TC-011190.step3.cancellation.json<br>TC-011195 → TD-TC-011195.step1.auth-only.json, TD-TC-011195.step2.completion.json<br>TC-011196 → TD-TC-011196.json<br>TC-011198 → TD-TC-011198.step1.auth-only.json, TD-TC-011198.step2.cancellation.json<br>TC-011199 → TD-TC-011199.step1.auth-only.json, TD-TC-011199.step2.cancellation.json<br>TC-011200 → TD-TC-011200.step1.auth-only.json, TD-TC-011200.step2.completion.json<br>TC-011201 → TD-TC-011201.step1.auth-only.json, TD-TC-011201.step2.completion.json<br>TC-011210 → TD-TC-011210.step1.auth-only.json, TD-TC-011210.step2.cancellation.json, TD-TC-011210.step3.cancellation.json<br>TC-011215 → TD-TC-011215.step1.auth-only.json, TD-TC-011215.step2.completion.json<br>TC-011216 → TD-TC-011216.json<br>TC-011218 → TD-TC-011218.step1.auth-only.json, TD-TC-011218.step2.cancellation.json<br>TC-011219 → TD-TC-011219.step1.auth-only.json, TD-TC-011219.step2.cancellation.json<br>TC-011220 → TD-TC-011220.step1.auth-only.json, TD-TC-011220.step2.completion.json<br>TC-011221 → TD-TC-011221.step1.auth-only.json, TD-TC-011221.step2.completion.json<br>TC-011230 → TD-TC-011230.step1.auth-only.json, TD-TC-011230.step2.cancellation.json, TD-TC-011230.step3.cancellation.json<br>TC-011235 → TD-TC-011235.step1.auth-only.json, TD-TC-011235.step2.completion.json<br>TC-011236 → TD-TC-011236.json<br>TC-011238 → TD-TC-011238.step1.auth-only.json, TD-TC-011238.step2.cancellation.json<br>TC-011239 → TD-TC-011239.step1.auth-only.json, TD-TC-011239.step2.cancellation.json<br>TC-011240 → TD-TC-011240.step1.auth-only.json, TD-TC-011240.step2.completion.json<br>TC-011241 → TD-TC-011241.step1.auth-only.json, TD-TC-011241.step2.completion.json<br>TC-011250 → TD-TC-011250.step1.auth-only.json, TD-TC-011250.step2.cancellation.json, TD-TC-011250.step3.cancellation.json<br>TC-011255 → TD-TC-011255.step1.auth-only.json, TD-TC-011255.step2.completion.json<br>TC-011256 → TD-TC-011256.json<br>TC-011258 → TD-TC-011258.step1.auth-only.json, TD-TC-011258.step2.cancellation.json<br>TC-011259 → TD-TC-011259.step1.auth-only.json, TD-TC-011259.step2.cancellation.json<br>TC-011260 → TD-TC-011260.step1.auth-only.json, TD-TC-011260.step2.completion.json<br>TC-011261 → TD-TC-011261.step1.auth-only.json, TD-TC-011261.step2.completion.json<br>TC-011270 → TD-TC-011270.step1.auth-only.json, TD-TC-011270.step2.cancellation.json, TD-TC-011270.step3.cancellation.json<br>TC-011275 → TD-TC-011275.step1.auth-only.json, TD-TC-011275.step2.completion.json<br>TC-011276 → TD-TC-011276.json<br>TC-011278 → TD-TC-011278.step1.moto-auth-only.json, TD-TC-011278.step2.cancellation.json<br>TC-011279 → TD-TC-011279.step1.moto-auth-only.json, TD-TC-011279.step2.cancellation.json<br>TC-011280 → TD-TC-011280.step1.moto-auth-only.json, TD-TC-011280.step2.completion.json<br>TC-011281 → TD-TC-011281.step1.moto-auth-only.json, TD-TC-011281.step2.completion.json<br>TC-011284 → TD-TC-011284.step1.moto-auth-only.json, TD-TC-011284.step2.cancellation.json, TD-TC-011284.step3.cancellation.json<br>TC-011289 → TD-TC-011289.step1.moto-auth-only.json, TD-TC-011289.step2.completion.json<br>TC-011290 → TD-TC-011290.json<br>TC-011301 → TD-TC-011301.json<br>TC-011302 → TD-TC-011302.json<br>TC-011303 → TD-TC-011303.json<br>TC-011304 → TD-TC-011304.json<br>TC-011305 → TD-TC-011305.json<br>TC-011306 → TD-TC-011306.json<br>TC-011308 → TD-TC-011308.step1.moto-auth-only.json, TD-TC-011308.step2.cancellation.json<br>TC-011309 → TD-TC-011309.step1.moto-auth-only.json, TD-TC-011309.step2.cancellation.json<br>TC-011310 → TD-TC-011310.step1.moto-auth-only.json, TD-TC-011310.step2.completion.json<br>TC-011311 → TD-TC-011311.step1.moto-auth-only.json, TD-TC-011311.step2.completion.json<br>TC-011314 → TD-TC-011314.step1.moto-auth-only.json, TD-TC-011314.step2.cancellation.json, TD-TC-011314.step3.cancellation.json<br>TC-011319 → TD-TC-011319.step1.moto-auth-only.json, TD-TC-011319.step2.completion.json<br>TC-011320 → TD-TC-011320.json<br>TC-011322 → TD-TC-011322.step1.return.json, TD-TC-011322.step2.void-return.json<br>TC-011323 → TD-TC-011323.step1.return.json, TD-TC-011323.step2.void-return.json<br>TC-011325 → TD-TC-011325.step1.return.json, TD-TC-011325.step2.void-return.json, TD-TC-011325.step3.void-return.json<br>TC-011329 → TD-TC-011329.json<br>TC-011331 → TD-TC-011331.step1.return.json, TD-TC-011331.step2.void-return.json<br>TC-011332 → TD-TC-011332.step1.return.json, TD-TC-011332.step2.void-return.json<br>TC-011334 → TD-TC-011334.step1.return.json, TD-TC-011334.step2.void-return.json, TD-TC-011334.step3.void-return.json<br>TC-011338 → TD-TC-011338.json<br>TC-011340 → TD-TC-011340.step1.return.json, TD-TC-011340.step2.void-return.json<br>TC-011341 → TD-TC-011341.step1.return.json, TD-TC-011341.step2.void-return.json<br>TC-011343 → TD-TC-011343.step1.return.json, TD-TC-011343.step2.void-return.json, TD-TC-011343.step3.void-return.json<br>TC-011346 → TD-TC-011346.json<br>TC-011349 → TD-TC-011349.step1.return.json, TD-TC-011349.step2.void-return.json<br>TC-011350 → TD-TC-011350.step1.return.json, TD-TC-011350.step2.void-return.json<br>TC-011352 → TD-TC-011352.step1.return.json, TD-TC-011352.step2.void-return.json, TD-TC-011352.step3.void-return.json<br>TC-011355 → TD-TC-011355.json<br>TC-011357 → TD-TC-011357.step1.return.json, TD-TC-011357.step2.void-return.json<br>TC-011358 → TD-TC-011358.step1.return.json, TD-TC-011358.step2.void-return.json<br>TC-011360 → TD-TC-011360.step1.return.json, TD-TC-011360.step2.void-return.json, TD-TC-011360.step3.void-return.json<br>TC-011363 → TD-TC-011363.json<br>TC-011365 → TD-TC-011365.step1.return.json, TD-TC-011365.step2.void-return.json<br>TC-011366 → TD-TC-011366.step1.return.json, TD-TC-011366.step2.void-return.json<br>TC-011368 → TD-TC-011368.step1.return.json, TD-TC-011368.step2.void-return.json, TD-TC-011368.step3.void-return.json<br>TC-011371 → TD-TC-011371.json<br>TC-011373 → TD-TC-011373.step1.return.json, TD-TC-011373.step2.void-return.json<br>TC-011374 → TD-TC-011374.step1.return.json, TD-TC-011374.step2.void-return.json<br>TC-011376 → TD-TC-011376.step1.return.json, TD-TC-011376.step2.void-return.json, TD-TC-011376.step3.void-return.json<br>TC-011379 → TD-TC-011379.json<br>TC-011381 → TD-TC-011381.step1.return.json, TD-TC-011381.step2.void-return.json<br>TC-011382 → TD-TC-011382.step1.return.json, TD-TC-011382.step2.void-return.json<br>TC-011384 → TD-TC-011384.step1.return.json, TD-TC-011384.step2.void-return.json, TD-TC-011384.step3.void-return.json<br>TC-011387 → TD-TC-011387.json<br>TC-011391 → TD-TC-011391.json<br>TC-011395 → TD-TC-011395.json<br>TC-011398 → TD-TC-011398.json<br>TC-011401 → TD-TC-011401.json<br>TC-011404 → TD-TC-011404.json<br>TC-011407 → TD-TC-011407.json<br>TC-011410 → TD-TC-011410.json<br>TC-011413 → TD-TC-011413.json<br>TC-011415 → TD-TC-011415.json<br>TC-011417 → TD-TC-011417.json<br>TC-011419 → TD-TC-011419.json<br>TC-011421 → TD-TC-011421.json<br>TC-011423 → TD-TC-011423.json<br>TC-011425 → TD-TC-011425.json<br>TC-011427 → TD-TC-011427.json<br>TC-011429 → TD-TC-011429.json<br>TC-011431 → TD-TC-011431.json<br>TC-011433 → TD-TC-011433.json<br>TC-011435 → TD-TC-011435.json<br>TC-011437 → TD-TC-011437.json<br>TC-011439 → TD-TC-011439.json<br>TC-011441 → TD-TC-011441.json<br>TC-011443 → TD-TC-011443.step1.purchase.json, TD-TC-011443.step2.reversal.json, TD-TC-011443.step3.reversal.json<br>TC-011445 → TD-TC-011445.json<br>TC-011447 → TD-TC-011447.step1.purchase.json, TD-TC-011447.step2.reversal.json, TD-TC-011447.step3.reversal.json<br>TC-011449 → TD-TC-011449.json<br>TC-011451 → TD-TC-011451.step1.purchase.json, TD-TC-011451.step2.reversal.json, TD-TC-011451.step3.reversal.json<br>TC-011452 → TD-TC-011452.json<br>TC-011454 → TD-TC-011454.step1.purchase.json, TD-TC-011454.step2.reversal.json, TD-TC-011454.step3.reversal.json<br>TC-011455 → TD-TC-011455.json<br>TC-011457 → TD-TC-011457.step1.purchase.json, TD-TC-011457.step2.reversal.json, TD-TC-011457.step3.reversal.json<br>TC-011458 → TD-TC-011458.json<br>TC-011460 → TD-TC-011460.step1.purchase.json, TD-TC-011460.step2.reversal.json, TD-TC-011460.step3.reversal.json<br>TC-011461 → TD-TC-011461.json<br>TC-011463 → TD-TC-011463.step1.purchase.json, TD-TC-011463.step2.reversal.json, TD-TC-011463.step3.reversal.json<br>TC-011464 → TD-TC-011464.json<br>TC-011466 → TD-TC-011466.json<br>TC-011468 → TD-TC-011468.json<br>TC-011470 → TD-TC-011470.json<br>TC-011472 → TD-TC-011472.json<br>TC-011474 → TD-TC-011474.json<br>TC-011476 → TD-TC-011476.json<br>TC-011478 → TD-TC-011478.json<br>TC-011488 → TD-TC-011488.step1.purchase.json, TD-TC-011488.step2.timeout-reversal.json, TD-TC-011488.step3.timeout-reversal.json<br>TC-011489 → TD-TC-011489.step1.purchase.json, TD-TC-011489.step2.timeout-reversal.json<br>TC-011491 → TD-TC-011491.json<br>TC-011494 → TD-TC-011494.step1.purchase.json, TD-TC-011494.step2.timeout-reversal.json, TD-TC-011494.step3.timeout-reversal.json<br>TC-011495 → TD-TC-011495.step1.purchase.json, TD-TC-011495.step2.timeout-reversal.json<br>TC-011497 → TD-TC-011497.json<br>TC-011500 → TD-TC-011500.step1.purchase.json, TD-TC-011500.step2.timeout-reversal.json, TD-TC-011500.step3.timeout-reversal.json<br>TC-011501 → TD-TC-011501.step1.purchase.json, TD-TC-011501.step2.timeout-reversal.json<br>TC-011502 → TD-TC-011502.json<br>TC-011505 → TD-TC-011505.step1.purchase.json, TD-TC-011505.step2.timeout-reversal.json, TD-TC-011505.step3.timeout-reversal.json<br>TC-011506 → TD-TC-011506.step1.purchase.json, TD-TC-011506.step2.timeout-reversal.json<br>TC-011507 → TD-TC-011507.json<br>TC-011510 → TD-TC-011510.step1.purchase.json, TD-TC-011510.step2.timeout-reversal.json, TD-TC-011510.step3.timeout-reversal.json<br>TC-011511 → TD-TC-011511.step1.purchase.json, TD-TC-011511.step2.timeout-reversal.json<br>TC-011512 → TD-TC-011512.json<br>TC-011523 → TD-TC-011523.step1.auth-only.json, TD-TC-011523.step2.cancellation.json, TD-TC-011523.step3.cancellation.json<br>TC-011524 → TD-TC-011524.json<br>TC-011535 → TD-TC-011535.step1.auth-only.json, TD-TC-011535.step2.cancellation.json, TD-TC-011535.step3.cancellation.json<br>TC-011536 → TD-TC-011536.json<br>TC-011547 → TD-TC-011547.step1.auth-only.json, TD-TC-011547.step2.cancellation.json, TD-TC-011547.step3.cancellation.json<br>TC-011548 → TD-TC-011548.json<br>TC-011557 → TD-TC-011557.step1.auth-only.json, TD-TC-011557.step2.cancellation.json, TD-TC-011557.step3.cancellation.json<br>TC-011558 → TD-TC-011558.json<br>TC-011567 → TD-TC-011567.step1.auth-only.json, TD-TC-011567.step2.cancellation.json, TD-TC-011567.step3.cancellation.json<br>TC-011568 → TD-TC-011568.json<br>TC-011572 → TD-TC-011572.step1.purchase.json, TD-TC-011572.step2.timeout-reversal.json, TD-TC-011572.step3.timeout-reversal.json<br>TC-011573 → TD-TC-011573.step1.purchase.json, TD-TC-011573.step2.timeout-reversal.json<br>TC-011578 → TD-TC-011578.step1.purchase.json, TD-TC-011578.step2.timeout-reversal.json, TD-TC-011578.step3.timeout-reversal.json<br>TC-011579 → TD-TC-011579.step1.purchase.json, TD-TC-011579.step2.timeout-reversal.json<br>TC-011583 → TD-TC-011583.step1.purchase.json, TD-TC-011583.step2.timeout-reversal.json, TD-TC-011583.step3.timeout-reversal.json<br>TC-011584 → TD-TC-011584.step1.purchase.json, TD-TC-011584.step2.timeout-reversal.json<br>TC-011587 → TD-TC-011587.step1.purchase.json, TD-TC-011587.step2.timeout-reversal.json, TD-TC-011587.step3.timeout-reversal.json<br>TC-011588 → TD-TC-011588.step1.purchase.json, TD-TC-011588.step2.timeout-reversal.json<br>TC-011591 → TD-TC-011591.step1.purchase.json, TD-TC-011591.step2.timeout-reversal.json, TD-TC-011591.step3.timeout-reversal.json<br>TC-011592 → TD-TC-011592.step1.purchase.json, TD-TC-011592.step2.timeout-reversal.json<br>TC-011593 → TD-TC-011593.json<br>TC-011594 → TD-TC-011594.json<br>TC-011595 → TD-TC-011595.json<br>TC-011596 → TD-TC-011596.json<br>TC-011597 → TD-TC-011597.json<br>TC-011599 → TD-TC-011599.json<br>TC-011600 → TD-TC-011600.json<br>TC-011601 → TD-TC-011601.json<br>TC-011602 → TD-TC-011602.json<br>TC-011603 → TD-TC-011603.json<br>TC-011605 → TD-TC-011605.json<br>TC-011606 → TD-TC-011606.json<br>TC-011607 → TD-TC-011607.json<br>TC-011608 → TD-TC-011608.json<br>TC-011609 → TD-TC-011609.json<br>TC-011610 → TD-TC-011610.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Account Number is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '6011271782792932' has BIN 601127, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-010798.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010774** (BR5_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-010774.step1.purchase.json`, `TD-TC-010774.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-010774.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011271782792932`** ⚠️<br>• **Card Discretionary Block Data** = **`290420156785118`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010774.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011271782792932`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107741`**<br>• **Approval Number** = **`IG9GFY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '6011271782792932' has BIN 601127, which is not in the MasterCard range. ⚠️<br>• **Actual** = `6011271782792932` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-010774.step1.purchase.json line 14](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-010774.step1.purchase.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-011015 → TD-TC-011015.step1.purchase.json, TD-TC-011015.step2.reversal.json<br>TC-011016 → TD-TC-011016.step1.purchase.json, TD-TC-011016.step2.reversal.json<br>TC-011017 → TD-TC-011017.step1.purchase.json, TD-TC-011017.step2.timeout-reversal.json<br>TC-011018 → TD-TC-011018.step1.purchase.json, TD-TC-011018.step2.timeout-reversal.json<br>TC-011028 → TD-TC-011028.step1.purchase.json, TD-TC-011028.step2.timeout-reversal.json, TD-TC-011028.step3.timeout-reversal.json<br>TC-011029 → TD-TC-011029.step1.purchase.json, TD-TC-011029.step2.timeout-reversal.json<br>TC-011039 → TD-TC-011039.json<br>TC-011096 → TD-TC-011096.step1.moto-purchase.json, TD-TC-011096.step2.moto-reversal.json<br>TC-011097 → TD-TC-011097.step1.moto-purchase.json, TD-TC-011097.step2.moto-reversal.json<br>TC-011098 → TD-TC-011098.step1.moto-purchase.json, TD-TC-011098.step2.timeout-reversal.json<br>TC-011099 → TD-TC-011099.step1.moto-purchase.json, TD-TC-011099.step2.timeout-reversal.json<br>TC-011103 → TD-TC-011103.step1.moto-purchase.json, TD-TC-011103.step2.moto-reversal.json, TD-TC-011103.step3.moto-reversal.json<br>TC-011104 → TD-TC-011104.step1.moto-purchase.json, TD-TC-011104.step2.timeout-reversal.json, TD-TC-011104.step3.timeout-reversal.json<br>TC-011108 → TD-TC-011108.json<br>TC-011238 → TD-TC-011238.step1.auth-only.json, TD-TC-011238.step2.cancellation.json<br>TC-011239 → TD-TC-011239.step1.auth-only.json, TD-TC-011239.step2.cancellation.json<br>TC-011240 → TD-TC-011240.step1.auth-only.json, TD-TC-011240.step2.completion.json<br>TC-011241 → TD-TC-011241.step1.auth-only.json, TD-TC-011241.step2.completion.json<br>TC-011250 → TD-TC-011250.step1.auth-only.json, TD-TC-011250.step2.cancellation.json, TD-TC-011250.step3.cancellation.json<br>TC-011255 → TD-TC-011255.step1.auth-only.json, TD-TC-011255.step2.completion.json<br>TC-011256 → TD-TC-011256.json<br>TC-011308 → TD-TC-011308.step1.moto-auth-only.json, TD-TC-011308.step2.cancellation.json<br>TC-011309 → TD-TC-011309.step1.moto-auth-only.json, TD-TC-011309.step2.cancellation.json<br>TC-011310 → TD-TC-011310.step1.moto-auth-only.json, TD-TC-011310.step2.completion.json<br>TC-011311 → TD-TC-011311.step1.moto-auth-only.json, TD-TC-011311.step2.completion.json<br>TC-011314 → TD-TC-011314.step1.moto-auth-only.json, TD-TC-011314.step2.cancellation.json, TD-TC-011314.step3.cancellation.json<br>TC-011319 → TD-TC-011319.step1.moto-auth-only.json, TD-TC-011319.step2.completion.json<br>TC-011320 → TD-TC-011320.json<br>TC-011373 → TD-TC-011373.step1.return.json, TD-TC-011373.step2.void-return.json<br>TC-011374 → TD-TC-011374.step1.return.json, TD-TC-011374.step2.void-return.json<br>TC-011376 → TD-TC-011376.step1.return.json, TD-TC-011376.step2.void-return.json, TD-TC-011376.step3.void-return.json<br>TC-011379 → TD-TC-011379.json<br>TC-011410 → TD-TC-011410.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011015** (BR5_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011015.step1.purchase.json`, `TD-TC-011015.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-011015.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011102937042156`**<br>• **Card Discretionary Block Data** = **`1029`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`110151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-011015.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011102937042156`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`WF6XKI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-011015.step1.purchase.json line 27](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-011596 → TD-TC-011596.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The terminal is described two different ways in the same message (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 '398' says: 39 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20), Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "8 Contactless Magnetic Stripe Read Capability" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.562** (printed Appendix I-20): definition of Table 031 POS Terminal Capability Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=562>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br>
**Compendium p.232**: Table 031 POS Terminal Capability Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011596** (BR5_TS12_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-011596.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`6011272762999950`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`115961`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `051`.**<br>• Table `AAA` **Variable Information**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`** ⚠️<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`398`** ⚠️<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** Table 005 '398' says: 39 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12. ⚠️<br>• **Actual** = `Table 005 = 398, Table 031 = 12` ⚠️<br>• **Expected** = Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Corrected version.** Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.<br><br>**Check by hand:** step 1, [TD-TC-011596.json line 27](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-011596.json#L27>) → Variable Information Data Segment (Segment 111) → `Table 005 and Table 031`

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-011597 → TD-TC-011597.json<br>TC-011606 → TD-TC-011606.json<br>TC-011607 → TD-TC-011607.json<br>TC-011608 → TD-TC-011608.json<br>TC-011611 → TD-TC-011611.json<br>TC-011612 → TD-TC-011612.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0432' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-011596.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011597** (BR5_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined"*<br>**Goal:** Variable Information Indicator one byte over its documented maximum length (3)<br>**File:** `TD-TC-011597.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `068`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `020`<br>• **Account Number** = **`6011773442322943`**<br>• **Card Discretionary Block Data** = **`0432`** ⚠️<br>• **Sequence Number** = **`115971`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `AAAA` **Variable Information**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`981`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0432' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0432` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-011597.json line 15](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-011597.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**543 TCs** (Main)<br>TC-010760 → TD-TC-010760.json<br>TC-010761 → TD-TC-010761.json<br>TC-010762 → TD-TC-010762.json<br>TC-010763 → TD-TC-010763.json<br>TC-010764 → TD-TC-010764.json<br>TC-010765 → TD-TC-010765.json<br>TC-010766 → TD-TC-010766.json<br>TC-010767 → TD-TC-010767.json<br>TC-010768 → TD-TC-010768.json<br>TC-010769 → TD-TC-010769.json<br>TC-010770 → TD-TC-010770.json<br>TC-010771 → TD-TC-010771.json<br>TC-010772 → TD-TC-010772.json<br>TC-010777 → TD-TC-010777.json<br>TC-010778 → TD-TC-010778.json<br>TC-010779 → TD-TC-010779.json<br>TC-010780 → TD-TC-010780.step1.purchase.json, TD-TC-010780.step2.reversal.json<br>TC-010781 → TD-TC-010781.step1.purchase.json, TD-TC-010781.step2.timeout-reversal.json<br>TC-010782 → TD-TC-010782.step1.purchase.json, TD-TC-010782.step2.void.json<br>TC-010783 → TD-TC-010783.step1.purchase.json, TD-TC-010783.step2.split-tender.json<br>TC-010786 → TD-TC-010786.step1.purchase.json, TD-TC-010786.step2.timeout-reversal.json<br>TC-010787 → TD-TC-010787.step1.purchase.json, TD-TC-010787.step2.timeout-reversal.json<br>TC-010788 → TD-TC-010788.step1.purchase.json, TD-TC-010788.step2.timeout-reversal.json<br>TC-010789 → TD-TC-010789.step1.purchase.json, TD-TC-010789.step2.timeout-reversal.json, TD-TC-010789.step3.timeout-reversal.json, TD-TC-010789.step4.timeout-reversal.json<br>TC-010790 → TD-TC-010790.step1.purchase.json, TD-TC-010790.step2.reversal.json, TD-TC-010790.step3.totals.json<br>TC-010791 → TD-TC-010791.step1.purchase.json, TD-TC-010791.step2.totals.json<br>TC-010792 → TD-TC-010792.json<br>TC-010793 → TD-TC-010793.json<br>TC-010794 → TD-TC-010794.json<br>TC-010795 → TD-TC-010795.json<br>TC-010796 → TD-TC-010796.json<br>TC-010797 → TD-TC-010797.json<br>TC-010799 → TD-TC-010799.json<br>TC-010800 → TD-TC-010800.json<br>TC-010801 → TD-TC-010801.json<br>TC-010802 → TD-TC-010802.json<br>TC-010803 → TD-TC-010803.json<br>TC-010804 → TD-TC-010804.json<br>TC-010805 → TD-TC-010805.json<br>TC-010806 → TD-TC-010806.json<br>TC-010807 → TD-TC-010807.json<br>TC-010808 → TD-TC-010808.json<br>TC-010809 → TD-TC-010809.json<br>TC-010810 → TD-TC-010810.json<br>TC-010811 → TD-TC-010811.json<br>TC-010812 → TD-TC-010812.json<br>TC-010813 → TD-TC-010813.json<br>TC-010814 → TD-TC-010814.json<br>TC-010815 → TD-TC-010815.json<br>TC-010820 → TD-TC-010820.json<br>TC-010821 → TD-TC-010821.json<br>TC-010822 → TD-TC-010822.json<br>TC-010823 → TD-TC-010823.json<br>TC-010824 → TD-TC-010824.step1.purchase.json, TD-TC-010824.step2.reversal.json<br>TC-010825 → TD-TC-010825.step1.purchase.json, TD-TC-010825.step2.timeout-reversal.json<br>TC-010826 → TD-TC-010826.step1.purchase.json, TD-TC-010826.step2.void.json<br>TC-010827 → TD-TC-010827.step1.purchase.json, TD-TC-010827.step2.split-tender.json<br>TC-010830 → TD-TC-010830.step1.purchase.json, TD-TC-010830.step2.timeout-reversal.json<br>TC-010831 → TD-TC-010831.step1.purchase.json, TD-TC-010831.step2.timeout-reversal.json<br>TC-010832 → TD-TC-010832.step1.purchase.json, TD-TC-010832.step2.timeout-reversal.json<br>TC-010833 → TD-TC-010833.step1.purchase.json, TD-TC-010833.step2.timeout-reversal.json, TD-TC-010833.step3.timeout-reversal.json, TD-TC-010833.step4.timeout-reversal.json<br>TC-010834 → TD-TC-010834.step1.purchase.json, TD-TC-010834.step2.reversal.json, TD-TC-010834.step3.totals.json<br>TC-010835 → TD-TC-010835.step1.purchase.json, TD-TC-010835.step2.totals.json<br>TC-010836 → TD-TC-010836.json<br>TC-010837 → TD-TC-010837.json<br>TC-010838 → TD-TC-010838.json<br>TC-010839 → TD-TC-010839.json<br>TC-010841 → TD-TC-010841.json<br>TC-010842 → TD-TC-010842.json<br>TC-010843 → TD-TC-010843.json<br>TC-010844 → TD-TC-010844.step1.purchase.json, TD-TC-010844.step2.reversal.json<br>TC-010845 → TD-TC-010845.json<br>TC-010847 → TD-TC-010847.json<br>TC-010848 → TD-TC-010848.json<br>TC-010849 → TD-TC-010849.json<br>TC-010850 → TD-TC-010850.json<br>TC-010852 → TD-TC-010852.json<br>TC-010853 → TD-TC-010853.json<br>TC-010854 → TD-TC-010854.json<br>TC-010855 → TD-TC-010855.json<br>TC-010862 → TD-TC-010862.json<br>TC-010864 → TD-TC-010864.json<br>TC-010865 → TD-TC-010865.json<br>TC-010866 → TD-TC-010866.step1.purchase.json, TD-TC-010866.step2.reversal.json<br>TC-010867 → TD-TC-010867.step1.purchase.json, TD-TC-010867.step2.timeout-reversal.json<br>TC-010868 → TD-TC-010868.step1.purchase.json, TD-TC-010868.step2.void.json<br>TC-010869 → TD-TC-010869.step1.purchase.json, TD-TC-010869.step2.split-tender.json<br>TC-010872 → TD-TC-010872.step1.purchase.json, TD-TC-010872.step2.timeout-reversal.json<br>TC-010873 → TD-TC-010873.step1.purchase.json, TD-TC-010873.step2.timeout-reversal.json<br>TC-010874 → TD-TC-010874.step1.purchase.json, TD-TC-010874.step2.timeout-reversal.json<br>TC-010875 → TD-TC-010875.step1.purchase.json, TD-TC-010875.step2.timeout-reversal.json, TD-TC-010875.step3.timeout-reversal.json, TD-TC-010875.step4.timeout-reversal.json<br>TC-010876 → TD-TC-010876.step1.purchase.json, TD-TC-010876.step2.reversal.json, TD-TC-010876.step3.totals.json<br>TC-010877 → TD-TC-010877.step1.purchase.json, TD-TC-010877.step2.totals.json<br>TC-010878 → TD-TC-010878.json<br>TC-010879 → TD-TC-010879.json<br>TC-010880 → TD-TC-010880.json<br>TC-010882 → TD-TC-010882.json<br>TC-010883 → TD-TC-010883.json<br>TC-010884 → TD-TC-010884.json<br>TC-010885 → TD-TC-010885.json<br>TC-010887 → TD-TC-010887.json<br>TC-010888 → TD-TC-010888.json<br>TC-010889 → TD-TC-010889.json<br>TC-010890 → TD-TC-010890.json<br>TC-010892 → TD-TC-010892.json<br>TC-010893 → TD-TC-010893.json<br>TC-010894 → TD-TC-010894.json<br>TC-010895 → TD-TC-010895.json<br>TC-010902 → TD-TC-010902.json<br>TC-010904 → TD-TC-010904.json<br>TC-010905 → TD-TC-010905.step1.purchase.json, TD-TC-010905.step2.reversal.json<br>TC-010906 → TD-TC-010906.step1.purchase.json, TD-TC-010906.step2.timeout-reversal.json<br>TC-010907 → TD-TC-010907.step1.purchase.json, TD-TC-010907.step2.void.json<br>TC-010908 → TD-TC-010908.step1.purchase.json, TD-TC-010908.step2.split-tender.json<br>TC-010911 → TD-TC-010911.step1.purchase.json, TD-TC-010911.step2.timeout-reversal.json<br>TC-010912 → TD-TC-010912.step1.purchase.json, TD-TC-010912.step2.timeout-reversal.json<br>TC-010913 → TD-TC-010913.step1.purchase.json, TD-TC-010913.step2.timeout-reversal.json<br>TC-010914 → TD-TC-010914.step1.purchase.json, TD-TC-010914.step2.timeout-reversal.json, TD-TC-010914.step3.timeout-reversal.json, TD-TC-010914.step4.timeout-reversal.json<br>TC-010915 → TD-TC-010915.step1.purchase.json, TD-TC-010915.step2.reversal.json, TD-TC-010915.step3.totals.json<br>TC-010916 → TD-TC-010916.step1.purchase.json, TD-TC-010916.step2.totals.json<br>TC-010917 → TD-TC-010917.json<br>TC-010918 → TD-TC-010918.json<br>TC-010919 → TD-TC-010919.json<br>TC-010921 → TD-TC-010921.json<br>TC-010922 → TD-TC-010922.json<br>TC-010923 → TD-TC-010923.json<br>TC-010925 → TD-TC-010925.json<br>TC-010926 → TD-TC-010926.json<br>TC-010927 → TD-TC-010927.json<br>TC-010928 → TD-TC-010928.json<br>TC-010930 → TD-TC-010930.json<br>TC-010931 → TD-TC-010931.json<br>TC-010932 → TD-TC-010932.json<br>TC-010933 → TD-TC-010933.json<br>TC-010940 → TD-TC-010940.json<br>TC-010942 → TD-TC-010942.json<br>TC-010944 → TD-TC-010944.step1.purchase.json, TD-TC-010944.step2.reversal.json<br>TC-010945 → TD-TC-010945.step1.purchase.json, TD-TC-010945.step2.timeout-reversal.json<br>TC-010946 → TD-TC-010946.step1.purchase.json, TD-TC-010946.step2.void.json<br>TC-010947 → TD-TC-010947.step1.purchase.json, TD-TC-010947.step2.split-tender.json<br>TC-010950 → TD-TC-010950.step1.purchase.json, TD-TC-010950.step2.timeout-reversal.json<br>TC-010951 → TD-TC-010951.step1.purchase.json, TD-TC-010951.step2.timeout-reversal.json<br>TC-010952 → TD-TC-010952.step1.purchase.json, TD-TC-010952.step2.timeout-reversal.json<br>TC-010953 → TD-TC-010953.step1.purchase.json, TD-TC-010953.step2.timeout-reversal.json, TD-TC-010953.step3.timeout-reversal.json, TD-TC-010953.step4.timeout-reversal.json<br>TC-010954 → TD-TC-010954.step1.purchase.json, TD-TC-010954.step2.reversal.json, TD-TC-010954.step3.totals.json<br>TC-010955 → TD-TC-010955.step1.purchase.json, TD-TC-010955.step2.totals.json<br>TC-010956 → TD-TC-010956.json<br>TC-010957 → TD-TC-010957.json<br>TC-010958 → TD-TC-010958.json<br>TC-010960 → TD-TC-010960.json<br>TC-010961 → TD-TC-010961.json<br>TC-010963 → TD-TC-010963.json<br>TC-010965 → TD-TC-010965.json<br>TC-010966 → TD-TC-010966.json<br>TC-010967 → TD-TC-010967.json<br>TC-010968 → TD-TC-010968.json<br>TC-010970 → TD-TC-010970.json<br>TC-010971 → TD-TC-010971.json<br>TC-010972 → TD-TC-010972.json<br>TC-010973 → TD-TC-010973.json<br>TC-010980 → TD-TC-010980.json<br>TC-010982 → TD-TC-010982.json<br>TC-010983 → TD-TC-010983.step1.purchase.json, TD-TC-010983.step2.reversal.json<br>TC-010984 → TD-TC-010984.step1.purchase.json, TD-TC-010984.step2.timeout-reversal.json<br>TC-010985 → TD-TC-010985.step1.purchase.json, TD-TC-010985.step2.void.json<br>TC-010986 → TD-TC-010986.step1.purchase.json, TD-TC-010986.step2.split-tender.json<br>TC-010989 → TD-TC-010989.step1.purchase.json, TD-TC-010989.step2.timeout-reversal.json<br>TC-010990 → TD-TC-010990.step1.purchase.json, TD-TC-010990.step2.timeout-reversal.json<br>TC-010991 → TD-TC-010991.step1.purchase.json, TD-TC-010991.step2.timeout-reversal.json<br>TC-010992 → TD-TC-010992.step1.purchase.json, TD-TC-010992.step2.timeout-reversal.json, TD-TC-010992.step3.timeout-reversal.json, TD-TC-010992.step4.timeout-reversal.json<br>TC-010993 → TD-TC-010993.step1.purchase.json, TD-TC-010993.step2.reversal.json, TD-TC-010993.step3.totals.json<br>TC-010994 → TD-TC-010994.step1.purchase.json, TD-TC-010994.step2.totals.json<br>TC-010995 → TD-TC-010995.json<br>TC-010996 → TD-TC-010996.json<br>TC-010997 → TD-TC-010997.json<br>TC-010999 → TD-TC-010999.json<br>TC-011000 → TD-TC-011000.json<br>TC-011002 → TD-TC-011002.json<br>TC-011004 → TD-TC-011004.json<br>TC-011005 → TD-TC-011005.json<br>TC-011006 → TD-TC-011006.json<br>TC-011007 → TD-TC-011007.json<br>TC-011009 → TD-TC-011009.json<br>TC-011010 → TD-TC-011010.json<br>TC-011011 → TD-TC-011011.json<br>TC-011012 → TD-TC-011012.json<br>TC-011019 → TD-TC-011019.json<br>TC-011020 → TD-TC-011020.json<br>TC-011021 → TD-TC-011021.json<br>TC-011022 → TD-TC-011022.json<br>TC-011023 → TD-TC-011023.json<br>TC-011024 → TD-TC-011024.step1.purchase.json, TD-TC-011024.step2.reversal.json<br>TC-011025 → TD-TC-011025.step1.purchase.json, TD-TC-011025.step2.timeout-reversal.json<br>TC-011026 → TD-TC-011026.step1.purchase.json, TD-TC-011026.step2.void.json<br>TC-011027 → TD-TC-011027.step1.purchase.json, TD-TC-011027.step2.split-tender.json<br>TC-011030 → TD-TC-011030.step1.purchase.json, TD-TC-011030.step2.timeout-reversal.json<br>TC-011031 → TD-TC-011031.step1.purchase.json, TD-TC-011031.step2.timeout-reversal.json<br>TC-011032 → TD-TC-011032.step1.purchase.json, TD-TC-011032.step2.timeout-reversal.json<br>TC-011033 → TD-TC-011033.step1.purchase.json, TD-TC-011033.step2.timeout-reversal.json, TD-TC-011033.step3.timeout-reversal.json, TD-TC-011033.step4.timeout-reversal.json<br>TC-011034 → TD-TC-011034.step1.purchase.json, TD-TC-011034.step2.reversal.json, TD-TC-011034.step3.totals.json<br>TC-011035 → TD-TC-011035.step1.purchase.json, TD-TC-011035.step2.totals.json<br>TC-011036 → TD-TC-011036.json<br>TC-011037 → TD-TC-011037.json<br>TC-011040 → TD-TC-011040.json<br>TC-011041 → TD-TC-011041.json<br>TC-011042 → TD-TC-011042.json<br>TC-011044 → TD-TC-011044.json<br>TC-011045 → TD-TC-011045.json<br>TC-011046 → TD-TC-011046.json<br>TC-011047 → TD-TC-011047.json<br>TC-011049 → TD-TC-011049.json<br>TC-011050 → TD-TC-011050.json<br>TC-011051 → TD-TC-011051.json<br>TC-011052 → TD-TC-011052.json<br>TC-011059 → TD-TC-011059.json<br>TC-011061 → TD-TC-011061.json<br>TC-011062 → TD-TC-011062.step1.purchase.json, TD-TC-011062.step2.reversal.json<br>TC-011063 → TD-TC-011063.step1.purchase.json, TD-TC-011063.step2.timeout-reversal.json<br>TC-011064 → TD-TC-011064.step1.purchase.json, TD-TC-011064.step2.void.json<br>TC-011065 → TD-TC-011065.step1.purchase.json, TD-TC-011065.step2.split-tender.json<br>TC-011068 → TD-TC-011068.step1.purchase.json, TD-TC-011068.step2.timeout-reversal.json<br>TC-011069 → TD-TC-011069.step1.purchase.json, TD-TC-011069.step2.timeout-reversal.json<br>TC-011070 → TD-TC-011070.step1.purchase.json, TD-TC-011070.step2.timeout-reversal.json<br>TC-011071 → TD-TC-011071.step1.purchase.json, TD-TC-011071.step2.timeout-reversal.json, TD-TC-011071.step3.timeout-reversal.json, TD-TC-011071.step4.timeout-reversal.json<br>TC-011072 → TD-TC-011072.step1.purchase.json, TD-TC-011072.step2.reversal.json, TD-TC-011072.step3.totals.json<br>TC-011073 → TD-TC-011073.step1.purchase.json, TD-TC-011073.step2.totals.json<br>TC-011074 → TD-TC-011074.json<br>TC-011075 → TD-TC-011075.json<br>TC-011076 → TD-TC-011076.json<br>TC-011078 → TD-TC-011078.json<br>TC-011079 → TD-TC-011079.json<br>TC-011080 → TD-TC-011080.step1.moto-purchase.json, TD-TC-011080.step2.moto-reversal.json<br>TC-011081 → TD-TC-011081.json<br>TC-011086 → TD-TC-011086.json<br>TC-011087 → TD-TC-011087.step1.moto-purchase.json, TD-TC-011087.step2.moto-reversal.json<br>TC-011088 → TD-TC-011088.step1.moto-purchase.json, TD-TC-011088.step2.timeout-reversal.json<br>TC-011091 → TD-TC-011091.step1.moto-purchase.json, TD-TC-011091.step2.timeout-reversal.json<br>TC-011092 → TD-TC-011092.step1.moto-purchase.json, TD-TC-011092.step2.moto-reversal.json, TD-TC-011092.step3.totals.json<br>TC-011093 → TD-TC-011093.step1.moto-purchase.json, TD-TC-011093.step2.totals.json<br>TC-011095 → TD-TC-011095.json<br>TC-011100 → TD-TC-011100.json<br>TC-011101 → TD-TC-011101.step1.moto-purchase.json, TD-TC-011101.step2.moto-reversal.json<br>TC-011102 → TD-TC-011102.step1.moto-purchase.json, TD-TC-011102.step2.timeout-reversal.json<br>TC-011105 → TD-TC-011105.step1.moto-purchase.json, TD-TC-011105.step2.timeout-reversal.json<br>TC-011106 → TD-TC-011106.step1.moto-purchase.json, TD-TC-011106.step2.moto-reversal.json, TD-TC-011106.step3.totals.json<br>TC-011107 → TD-TC-011107.step1.moto-purchase.json, TD-TC-011107.step2.totals.json<br>TC-011109 → TD-TC-011109.json<br>TC-011114 → TD-TC-011114.step1.auth-only.json, TD-TC-011114.step2.cancellation.json<br>TC-011115 → TD-TC-011115.step1.auth-only.json, TD-TC-011115.step2.completion.json<br>TC-011116 → TD-TC-011116.step1.auth-only.json, TD-TC-011116.step2.completion.json, TD-TC-011116.step3.reversal.json<br>TC-011117 → TD-TC-011117.step1.auth-only.json, TD-TC-011117.step2.completion.json, TD-TC-011117.step3.timeout-reversal.json<br>TC-011118 → TD-TC-011118.step1.auth-only.json, TD-TC-011118.step2.completion.json<br>TC-011119 → TD-TC-011119.step1.auth-only.json, TD-TC-011119.step2.completion.json<br>TC-011120 → TD-TC-011120.step1.auth-only.json, TD-TC-011120.step2.cancellation.json<br>TC-011121 → TD-TC-011121.step1.auth-only.json, TD-TC-011121.step2.split-tender.json<br>TC-011122 → TD-TC-011122.step1.auth-only.json, TD-TC-011122.step2.completion.json<br>TC-011123 → TD-TC-011123.step1.auth-only.json, TD-TC-011123.step2.completion.json<br>TC-011125 → TD-TC-011125.step1.auth-only.json, TD-TC-011125.step2.cancellation.json<br>TC-011126 → TD-TC-011126.step1.auth-only.json, TD-TC-011126.step2.cancellation.json, TD-TC-011126.step3.totals.json<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json<br>TC-011128 → TD-TC-011128.step1.auth-only.json, TD-TC-011128.step2.totals.json<br>TC-011129 → TD-TC-011129.json<br>TC-011132 → TD-TC-011132.json<br>TC-011137 → TD-TC-011137.step1.auth-only.json, TD-TC-011137.step2.cancellation.json<br>TC-011138 → TD-TC-011138.step1.auth-only.json, TD-TC-011138.step2.completion.json<br>TC-011139 → TD-TC-011139.step1.auth-only.json, TD-TC-011139.step2.completion.json, TD-TC-011139.step3.reversal.json<br>TC-011140 → TD-TC-011140.step1.auth-only.json, TD-TC-011140.step2.completion.json, TD-TC-011140.step3.timeout-reversal.json<br>TC-011141 → TD-TC-011141.step1.auth-only.json, TD-TC-011141.step2.completion.json<br>TC-011142 → TD-TC-011142.step1.auth-only.json, TD-TC-011142.step2.completion.json<br>TC-011143 → TD-TC-011143.step1.auth-only.json, TD-TC-011143.step2.cancellation.json<br>TC-011144 → TD-TC-011144.step1.auth-only.json, TD-TC-011144.step2.split-tender.json<br>TC-011145 → TD-TC-011145.step1.auth-only.json, TD-TC-011145.step2.completion.json<br>TC-011146 → TD-TC-011146.step1.auth-only.json, TD-TC-011146.step2.completion.json<br>TC-011148 → TD-TC-011148.step1.auth-only.json, TD-TC-011148.step2.cancellation.json<br>TC-011149 → TD-TC-011149.step1.auth-only.json, TD-TC-011149.step2.cancellation.json, TD-TC-011149.step3.totals.json<br>TC-011150 → TD-TC-011150.step1.auth-only.json, TD-TC-011150.step2.completion.json, TD-TC-011150.step3.totals.json<br>TC-011151 → TD-TC-011151.step1.auth-only.json, TD-TC-011151.step2.totals.json<br>TC-011152 → TD-TC-011152.json<br>TC-011155 → TD-TC-011155.step1.auth-only.json, TD-TC-011155.step2.cancellation.json<br>TC-011156 → TD-TC-011156.step1.auth-only.json, TD-TC-011156.step2.completion.json<br>TC-011157 → TD-TC-011157.json<br>TC-011162 → TD-TC-011162.step1.auth-only.json, TD-TC-011162.step2.cancellation.json<br>TC-011163 → TD-TC-011163.step1.auth-only.json, TD-TC-011163.step2.completion.json<br>TC-011164 → TD-TC-011164.step1.auth-only.json, TD-TC-011164.step2.completion.json, TD-TC-011164.step3.reversal.json<br>TC-011165 → TD-TC-011165.step1.auth-only.json, TD-TC-011165.step2.completion.json, TD-TC-011165.step3.timeout-reversal.json<br>TC-011166 → TD-TC-011166.step1.auth-only.json, TD-TC-011166.step2.completion.json<br>TC-011167 → TD-TC-011167.step1.auth-only.json, TD-TC-011167.step2.completion.json<br>TC-011168 → TD-TC-011168.step1.auth-only.json, TD-TC-011168.step2.cancellation.json<br>TC-011169 → TD-TC-011169.step1.auth-only.json, TD-TC-011169.step2.split-tender.json<br>TC-011171 → TD-TC-011171.step1.auth-only.json, TD-TC-011171.step2.cancellation.json<br>TC-011172 → TD-TC-011172.step1.auth-only.json, TD-TC-011172.step2.cancellation.json, TD-TC-011172.step3.totals.json<br>TC-011173 → TD-TC-011173.step1.auth-only.json, TD-TC-011173.step2.completion.json, TD-TC-011173.step3.totals.json<br>TC-011174 → TD-TC-011174.step1.auth-only.json, TD-TC-011174.step2.totals.json<br>TC-011177 → TD-TC-011177.json<br>TC-011182 → TD-TC-011182.step1.auth-only.json, TD-TC-011182.step2.cancellation.json<br>TC-011183 → TD-TC-011183.step1.auth-only.json, TD-TC-011183.step2.completion.json<br>TC-011184 → TD-TC-011184.step1.auth-only.json, TD-TC-011184.step2.completion.json, TD-TC-011184.step3.reversal.json<br>TC-011185 → TD-TC-011185.step1.auth-only.json, TD-TC-011185.step2.completion.json, TD-TC-011185.step3.timeout-reversal.json<br>TC-011186 → TD-TC-011186.step1.auth-only.json, TD-TC-011186.step2.completion.json<br>TC-011187 → TD-TC-011187.step1.auth-only.json, TD-TC-011187.step2.completion.json<br>TC-011188 → TD-TC-011188.step1.auth-only.json, TD-TC-011188.step2.cancellation.json<br>TC-011189 → TD-TC-011189.step1.auth-only.json, TD-TC-011189.step2.split-tender.json<br>TC-011191 → TD-TC-011191.step1.auth-only.json, TD-TC-011191.step2.cancellation.json<br>TC-011192 → TD-TC-011192.step1.auth-only.json, TD-TC-011192.step2.cancellation.json, TD-TC-011192.step3.totals.json<br>TC-011193 → TD-TC-011193.step1.auth-only.json, TD-TC-011193.step2.completion.json, TD-TC-011193.step3.totals.json<br>TC-011194 → TD-TC-011194.step1.auth-only.json, TD-TC-011194.step2.totals.json<br>TC-011197 → TD-TC-011197.json<br>TC-011202 → TD-TC-011202.step1.auth-only.json, TD-TC-011202.step2.cancellation.json<br>TC-011203 → TD-TC-011203.step1.auth-only.json, TD-TC-011203.step2.completion.json<br>TC-011204 → TD-TC-011204.step1.auth-only.json, TD-TC-011204.step2.completion.json, TD-TC-011204.step3.reversal.json<br>TC-011205 → TD-TC-011205.step1.auth-only.json, TD-TC-011205.step2.completion.json, TD-TC-011205.step3.timeout-reversal.json<br>TC-011206 → TD-TC-011206.step1.auth-only.json, TD-TC-011206.step2.completion.json<br>TC-011207 → TD-TC-011207.step1.auth-only.json, TD-TC-011207.step2.completion.json<br>TC-011208 → TD-TC-011208.step1.auth-only.json, TD-TC-011208.step2.cancellation.json<br>TC-011209 → TD-TC-011209.step1.auth-only.json, TD-TC-011209.step2.split-tender.json<br>TC-011211 → TD-TC-011211.step1.auth-only.json, TD-TC-011211.step2.cancellation.json<br>TC-011212 → TD-TC-011212.step1.auth-only.json, TD-TC-011212.step2.cancellation.json, TD-TC-011212.step3.totals.json<br>TC-011213 → TD-TC-011213.step1.auth-only.json, TD-TC-011213.step2.completion.json, TD-TC-011213.step3.totals.json<br>TC-011214 → TD-TC-011214.step1.auth-only.json, TD-TC-011214.step2.totals.json<br>TC-011217 → TD-TC-011217.json<br>TC-011222 → TD-TC-011222.step1.auth-only.json, TD-TC-011222.step2.cancellation.json<br>TC-011223 → TD-TC-011223.step1.auth-only.json, TD-TC-011223.step2.completion.json<br>TC-011224 → TD-TC-011224.step1.auth-only.json, TD-TC-011224.step2.completion.json, TD-TC-011224.step3.reversal.json<br>TC-011225 → TD-TC-011225.step1.auth-only.json, TD-TC-011225.step2.completion.json, TD-TC-011225.step3.timeout-reversal.json<br>TC-011226 → TD-TC-011226.step1.auth-only.json, TD-TC-011226.step2.completion.json<br>TC-011227 → TD-TC-011227.step1.auth-only.json, TD-TC-011227.step2.completion.json<br>TC-011228 → TD-TC-011228.step1.auth-only.json, TD-TC-011228.step2.cancellation.json<br>TC-011229 → TD-TC-011229.step1.auth-only.json, TD-TC-011229.step2.split-tender.json<br>TC-011231 → TD-TC-011231.step1.auth-only.json, TD-TC-011231.step2.cancellation.json<br>TC-011232 → TD-TC-011232.step1.auth-only.json, TD-TC-011232.step2.cancellation.json, TD-TC-011232.step3.totals.json<br>TC-011233 → TD-TC-011233.step1.auth-only.json, TD-TC-011233.step2.completion.json, TD-TC-011233.step3.totals.json<br>TC-011234 → TD-TC-011234.step1.auth-only.json, TD-TC-011234.step2.totals.json<br>TC-011237 → TD-TC-011237.json<br>TC-011242 → TD-TC-011242.step1.auth-only.json, TD-TC-011242.step2.cancellation.json<br>TC-011243 → TD-TC-011243.step1.auth-only.json, TD-TC-011243.step2.completion.json<br>TC-011244 → TD-TC-011244.step1.auth-only.json, TD-TC-011244.step2.completion.json, TD-TC-011244.step3.reversal.json<br>TC-011245 → TD-TC-011245.step1.auth-only.json, TD-TC-011245.step2.completion.json, TD-TC-011245.step3.timeout-reversal.json<br>TC-011246 → TD-TC-011246.step1.auth-only.json, TD-TC-011246.step2.completion.json<br>TC-011247 → TD-TC-011247.step1.auth-only.json, TD-TC-011247.step2.completion.json<br>TC-011248 → TD-TC-011248.step1.auth-only.json, TD-TC-011248.step2.cancellation.json<br>TC-011249 → TD-TC-011249.step1.auth-only.json, TD-TC-011249.step2.split-tender.json<br>TC-011251 → TD-TC-011251.step1.auth-only.json, TD-TC-011251.step2.cancellation.json<br>TC-011252 → TD-TC-011252.step1.auth-only.json, TD-TC-011252.step2.cancellation.json, TD-TC-011252.step3.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011254 → TD-TC-011254.step1.auth-only.json, TD-TC-011254.step2.totals.json<br>TC-011257 → TD-TC-011257.json<br>TC-011262 → TD-TC-011262.step1.auth-only.json, TD-TC-011262.step2.cancellation.json<br>TC-011263 → TD-TC-011263.step1.auth-only.json, TD-TC-011263.step2.completion.json<br>TC-011264 → TD-TC-011264.step1.auth-only.json, TD-TC-011264.step2.completion.json, TD-TC-011264.step3.reversal.json<br>TC-011265 → TD-TC-011265.step1.auth-only.json, TD-TC-011265.step2.completion.json, TD-TC-011265.step3.timeout-reversal.json<br>TC-011266 → TD-TC-011266.step1.auth-only.json, TD-TC-011266.step2.completion.json<br>TC-011267 → TD-TC-011267.step1.auth-only.json, TD-TC-011267.step2.completion.json<br>TC-011268 → TD-TC-011268.step1.auth-only.json, TD-TC-011268.step2.cancellation.json<br>TC-011269 → TD-TC-011269.step1.auth-only.json, TD-TC-011269.step2.split-tender.json<br>TC-011271 → TD-TC-011271.step1.auth-only.json, TD-TC-011271.step2.cancellation.json<br>TC-011272 → TD-TC-011272.step1.auth-only.json, TD-TC-011272.step2.cancellation.json, TD-TC-011272.step3.totals.json<br>TC-011273 → TD-TC-011273.step1.auth-only.json, TD-TC-011273.step2.completion.json, TD-TC-011273.step3.totals.json<br>TC-011274 → TD-TC-011274.step1.auth-only.json, TD-TC-011274.step2.totals.json<br>TC-011277 → TD-TC-011277.json<br>TC-011282 → TD-TC-011282.step1.moto-auth-only.json, TD-TC-011282.step2.cancellation.json<br>TC-011283 → TD-TC-011283.step1.moto-auth-only.json, TD-TC-011283.step2.completion.json<br>TC-011285 → TD-TC-011285.step1.moto-auth-only.json, TD-TC-011285.step2.cancellation.json<br>TC-011286 → TD-TC-011286.step1.moto-auth-only.json, TD-TC-011286.step2.cancellation.json, TD-TC-011286.step3.totals.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011288 → TD-TC-011288.step1.moto-auth-only.json, TD-TC-011288.step2.totals.json<br>TC-011292 → TD-TC-011292.json<br>TC-011293 → TD-TC-011293.json<br>TC-011294 → TD-TC-011294.json<br>TC-011295 → TD-TC-011295.json<br>TC-011296 → TD-TC-011296.json<br>TC-011297 → TD-TC-011297.json<br>TC-011298 → TD-TC-011298.json<br>TC-011299 → TD-TC-011299.json<br>TC-011300 → TD-TC-011300.json<br>TC-011307 → TD-TC-011307.json<br>TC-011312 → TD-TC-011312.step1.moto-auth-only.json, TD-TC-011312.step2.cancellation.json<br>TC-011313 → TD-TC-011313.step1.moto-auth-only.json, TD-TC-011313.step2.completion.json<br>TC-011315 → TD-TC-011315.step1.moto-auth-only.json, TD-TC-011315.step2.cancellation.json<br>TC-011316 → TD-TC-011316.step1.moto-auth-only.json, TD-TC-011316.step2.cancellation.json, TD-TC-011316.step3.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011318 → TD-TC-011318.step1.moto-auth-only.json, TD-TC-011318.step2.totals.json<br>TC-011321 → TD-TC-011321.json<br>TC-011324 → TD-TC-011324.step1.return.json, TD-TC-011324.step2.void-return.json<br>TC-011326 → TD-TC-011326.step1.return.json, TD-TC-011326.step2.void-return.json, TD-TC-011326.step3.totals.json<br>TC-011327 → TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json<br>TC-011328 → TD-TC-011328.json<br>TC-011330 → TD-TC-011330.json<br>TC-011333 → TD-TC-011333.step1.return.json, TD-TC-011333.step2.void-return.json<br>TC-011335 → TD-TC-011335.step1.return.json, TD-TC-011335.step2.void-return.json, TD-TC-011335.step3.totals.json<br>TC-011336 → TD-TC-011336.step1.return.json, TD-TC-011336.step2.totals.json<br>TC-011337 → TD-TC-011337.json<br>TC-011339 → TD-TC-011339.json<br>TC-011342 → TD-TC-011342.step1.return.json, TD-TC-011342.step2.void-return.json<br>TC-011344 → TD-TC-011344.step1.return.json, TD-TC-011344.step2.void-return.json, TD-TC-011344.step3.totals.json<br>TC-011345 → TD-TC-011345.step1.return.json, TD-TC-011345.step2.totals.json<br>TC-011347 → TD-TC-011347.step1.return.json, TD-TC-011347.step2.void-return.json<br>TC-011348 → TD-TC-011348.json<br>TC-011351 → TD-TC-011351.step1.return.json, TD-TC-011351.step2.void-return.json<br>TC-011353 → TD-TC-011353.step1.return.json, TD-TC-011353.step2.void-return.json, TD-TC-011353.step3.totals.json<br>TC-011354 → TD-TC-011354.step1.return.json, TD-TC-011354.step2.totals.json<br>… and 143 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '6011732442251890' has BIN 601173, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-011291.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010760** (BR5_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-010760.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`** ⚠️<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '6011732442251890' has BIN 601173, which is not in the MasterCard range. ⚠️<br>• **Actual** = `6011732442251890` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-010760.json line 14](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-010760.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**61 TCs** (Main)<br>TC-011002 → TD-TC-011002.json<br>TC-011004 → TD-TC-011004.json<br>TC-011005 → TD-TC-011005.json<br>TC-011006 → TD-TC-011006.json<br>TC-011007 → TD-TC-011007.json<br>TC-011009 → TD-TC-011009.json<br>TC-011010 → TD-TC-011010.json<br>TC-011011 → TD-TC-011011.json<br>TC-011012 → TD-TC-011012.json<br>TC-011019 → TD-TC-011019.json<br>TC-011020 → TD-TC-011020.json<br>TC-011021 → TD-TC-011021.json<br>TC-011022 → TD-TC-011022.json<br>TC-011023 → TD-TC-011023.json<br>TC-011024 → TD-TC-011024.step1.purchase.json, TD-TC-011024.step2.reversal.json<br>TC-011025 → TD-TC-011025.step1.purchase.json, TD-TC-011025.step2.timeout-reversal.json<br>TC-011026 → TD-TC-011026.step1.purchase.json, TD-TC-011026.step2.void.json<br>TC-011027 → TD-TC-011027.step1.purchase.json, TD-TC-011027.step2.split-tender.json<br>TC-011030 → TD-TC-011030.step1.purchase.json, TD-TC-011030.step2.timeout-reversal.json<br>TC-011031 → TD-TC-011031.step1.purchase.json, TD-TC-011031.step2.timeout-reversal.json<br>TC-011032 → TD-TC-011032.step1.purchase.json, TD-TC-011032.step2.timeout-reversal.json<br>TC-011033 → TD-TC-011033.step1.purchase.json, TD-TC-011033.step2.timeout-reversal.json, TD-TC-011033.step3.timeout-reversal.json, TD-TC-011033.step4.timeout-reversal.json<br>TC-011034 → TD-TC-011034.step1.purchase.json, TD-TC-011034.step2.reversal.json, TD-TC-011034.step3.totals.json<br>TC-011035 → TD-TC-011035.step1.purchase.json, TD-TC-011035.step2.totals.json<br>TC-011036 → TD-TC-011036.json<br>TC-011037 → TD-TC-011037.json<br>TC-011040 → TD-TC-011040.json<br>TC-011041 → TD-TC-011041.json<br>TC-011095 → TD-TC-011095.json<br>TC-011100 → TD-TC-011100.json<br>TC-011101 → TD-TC-011101.step1.moto-purchase.json, TD-TC-011101.step2.moto-reversal.json<br>TC-011102 → TD-TC-011102.step1.moto-purchase.json, TD-TC-011102.step2.timeout-reversal.json<br>TC-011105 → TD-TC-011105.step1.moto-purchase.json, TD-TC-011105.step2.timeout-reversal.json<br>TC-011106 → TD-TC-011106.step1.moto-purchase.json, TD-TC-011106.step2.moto-reversal.json, TD-TC-011106.step3.totals.json<br>TC-011107 → TD-TC-011107.step1.moto-purchase.json, TD-TC-011107.step2.totals.json<br>TC-011237 → TD-TC-011237.json<br>TC-011242 → TD-TC-011242.step1.auth-only.json, TD-TC-011242.step2.cancellation.json<br>TC-011243 → TD-TC-011243.step1.auth-only.json, TD-TC-011243.step2.completion.json<br>TC-011244 → TD-TC-011244.step1.auth-only.json, TD-TC-011244.step2.completion.json, TD-TC-011244.step3.reversal.json<br>TC-011245 → TD-TC-011245.step1.auth-only.json, TD-TC-011245.step2.completion.json, TD-TC-011245.step3.timeout-reversal.json<br>TC-011246 → TD-TC-011246.step1.auth-only.json, TD-TC-011246.step2.completion.json<br>TC-011247 → TD-TC-011247.step1.auth-only.json, TD-TC-011247.step2.completion.json<br>TC-011248 → TD-TC-011248.step1.auth-only.json, TD-TC-011248.step2.cancellation.json<br>TC-011249 → TD-TC-011249.step1.auth-only.json, TD-TC-011249.step2.split-tender.json<br>TC-011251 → TD-TC-011251.step1.auth-only.json, TD-TC-011251.step2.cancellation.json<br>TC-011252 → TD-TC-011252.step1.auth-only.json, TD-TC-011252.step2.cancellation.json, TD-TC-011252.step3.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011254 → TD-TC-011254.step1.auth-only.json, TD-TC-011254.step2.totals.json<br>TC-011307 → TD-TC-011307.json<br>TC-011312 → TD-TC-011312.step1.moto-auth-only.json, TD-TC-011312.step2.cancellation.json<br>TC-011313 → TD-TC-011313.step1.moto-auth-only.json, TD-TC-011313.step2.completion.json<br>TC-011315 → TD-TC-011315.step1.moto-auth-only.json, TD-TC-011315.step2.cancellation.json<br>TC-011316 → TD-TC-011316.step1.moto-auth-only.json, TD-TC-011316.step2.cancellation.json, TD-TC-011316.step3.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011318 → TD-TC-011318.step1.moto-auth-only.json, TD-TC-011318.step2.totals.json<br>TC-011372 → TD-TC-011372.json<br>TC-011375 → TD-TC-011375.step1.return.json, TD-TC-011375.step2.void-return.json<br>TC-011377 → TD-TC-011377.step1.return.json, TD-TC-011377.step2.void-return.json, TD-TC-011377.step3.totals.json<br>TC-011378 → TD-TC-011378.step1.return.json, TD-TC-011378.step2.totals.json<br>TC-011408 → TD-TC-011408.json<br>TC-011409 → TD-TC-011409.step1.balance-inquiry.json, TD-TC-011409.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011739783705699`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`110021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-011002.json line 27](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-011002.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-010791 → TD-TC-010791.step1.purchase.json, TD-TC-010791.step2.totals.json<br>TC-010835 → TD-TC-010835.step1.purchase.json, TD-TC-010835.step2.totals.json<br>TC-010877 → TD-TC-010877.step1.purchase.json, TD-TC-010877.step2.totals.json<br>TC-010916 → TD-TC-010916.step1.purchase.json, TD-TC-010916.step2.totals.json<br>TC-010955 → TD-TC-010955.step1.purchase.json, TD-TC-010955.step2.totals.json<br>TC-010994 → TD-TC-010994.step1.purchase.json, TD-TC-010994.step2.totals.json<br>TC-011035 → TD-TC-011035.step1.purchase.json, TD-TC-011035.step2.totals.json<br>TC-011073 → TD-TC-011073.step1.purchase.json, TD-TC-011073.step2.totals.json<br>TC-011093 → TD-TC-011093.step1.moto-purchase.json, TD-TC-011093.step2.totals.json<br>TC-011107 → TD-TC-011107.step1.moto-purchase.json, TD-TC-011107.step2.totals.json<br>TC-011127 → TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completion.json, TD-TC-011127.step3.totals.json<br>TC-011128 → TD-TC-011128.step1.auth-only.json, TD-TC-011128.step2.totals.json<br>TC-011150 → TD-TC-011150.step1.auth-only.json, TD-TC-011150.step2.completion.json, TD-TC-011150.step3.totals.json<br>TC-011151 → TD-TC-011151.step1.auth-only.json, TD-TC-011151.step2.totals.json<br>TC-011173 → TD-TC-011173.step1.auth-only.json, TD-TC-011173.step2.completion.json, TD-TC-011173.step3.totals.json<br>TC-011174 → TD-TC-011174.step1.auth-only.json, TD-TC-011174.step2.totals.json<br>TC-011193 → TD-TC-011193.step1.auth-only.json, TD-TC-011193.step2.completion.json, TD-TC-011193.step3.totals.json<br>TC-011194 → TD-TC-011194.step1.auth-only.json, TD-TC-011194.step2.totals.json<br>TC-011213 → TD-TC-011213.step1.auth-only.json, TD-TC-011213.step2.completion.json, TD-TC-011213.step3.totals.json<br>TC-011214 → TD-TC-011214.step1.auth-only.json, TD-TC-011214.step2.totals.json<br>TC-011233 → TD-TC-011233.step1.auth-only.json, TD-TC-011233.step2.completion.json, TD-TC-011233.step3.totals.json<br>TC-011234 → TD-TC-011234.step1.auth-only.json, TD-TC-011234.step2.totals.json<br>TC-011253 → TD-TC-011253.step1.auth-only.json, TD-TC-011253.step2.completion.json, TD-TC-011253.step3.totals.json<br>TC-011254 → TD-TC-011254.step1.auth-only.json, TD-TC-011254.step2.totals.json<br>TC-011273 → TD-TC-011273.step1.auth-only.json, TD-TC-011273.step2.completion.json, TD-TC-011273.step3.totals.json<br>TC-011274 → TD-TC-011274.step1.auth-only.json, TD-TC-011274.step2.totals.json<br>TC-011287 → TD-TC-011287.step1.moto-auth-only.json, TD-TC-011287.step2.completion.json, TD-TC-011287.step3.totals.json<br>TC-011288 → TD-TC-011288.step1.moto-auth-only.json, TD-TC-011288.step2.totals.json<br>TC-011317 → TD-TC-011317.step1.moto-auth-only.json, TD-TC-011317.step2.completion.json, TD-TC-011317.step3.totals.json<br>TC-011318 → TD-TC-011318.step1.moto-auth-only.json, TD-TC-011318.step2.totals.json<br>TC-011326 → TD-TC-011326.step1.return.json, TD-TC-011326.step2.void-return.json, TD-TC-011326.step3.totals.json<br>TC-011327 → TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json<br>TC-011335 → TD-TC-011335.step1.return.json, TD-TC-011335.step2.void-return.json, TD-TC-011335.step3.totals.json<br>TC-011336 → TD-TC-011336.step1.return.json, TD-TC-011336.step2.totals.json<br>TC-011344 → TD-TC-011344.step1.return.json, TD-TC-011344.step2.void-return.json, TD-TC-011344.step3.totals.json<br>TC-011345 → TD-TC-011345.step1.return.json, TD-TC-011345.step2.totals.json<br>TC-011353 → TD-TC-011353.step1.return.json, TD-TC-011353.step2.void-return.json, TD-TC-011353.step3.totals.json<br>TC-011354 → TD-TC-011354.step1.return.json, TD-TC-011354.step2.totals.json<br>TC-011361 → TD-TC-011361.step1.return.json, TD-TC-011361.step2.void-return.json, TD-TC-011361.step3.totals.json<br>TC-011362 → TD-TC-011362.step1.return.json, TD-TC-011362.step2.totals.json<br>TC-011369 → TD-TC-011369.step1.return.json, TD-TC-011369.step2.void-return.json, TD-TC-011369.step3.totals.json<br>TC-011370 → TD-TC-011370.step1.return.json, TD-TC-011370.step2.totals.json<br>TC-011377 → TD-TC-011377.step1.return.json, TD-TC-011377.step2.void-return.json, TD-TC-011377.step3.totals.json<br>TC-011378 → TD-TC-011378.step1.return.json, TD-TC-011378.step2.totals.json<br>TC-011385 → TD-TC-011385.step1.return.json, TD-TC-011385.step2.void-return.json, TD-TC-011385.step3.totals.json<br>TC-011386 → TD-TC-011386.step1.return.json, TD-TC-011386.step2.totals.json<br>TC-011389 → TD-TC-011389.step1.balance-inquiry.json, TD-TC-011389.step2.totals.json<br>TC-011393 → TD-TC-011393.step1.balance-inquiry.json, TD-TC-011393.step2.totals.json<br>TC-011397 → TD-TC-011397.step1.balance-inquiry.json, TD-TC-011397.step2.totals.json<br>TC-011400 → TD-TC-011400.step1.balance-inquiry.json, TD-TC-011400.step2.totals.json<br>TC-011403 → TD-TC-011403.step1.balance-inquiry.json, TD-TC-011403.step2.totals.json<br>TC-011406 → TD-TC-011406.step1.balance-inquiry.json, TD-TC-011406.step2.totals.json<br>TC-011409 → TD-TC-011409.step1.balance-inquiry.json, TD-TC-011409.step2.totals.json<br>TC-011412 → TD-TC-011412.step1.balance-inquiry.json, TD-TC-011412.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'DS  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010791** (BR5_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-010791.step1.purchase.json`, `TD-TC-010791.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-010791.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011200466338597`**<br>• **Card Discretionary Block Data** = **`320720167805565`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010791.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7O2JSO4M`**<br>• **Software Version** = **`QL06IND2`**<br>• **Firmware Version** = **`N0J7MMC6`**<br>• **Sequence Number** = **`107912`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DS  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DS  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DS  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-010791.step2.totals.json line 20](<../../../../30_11_11_full_run/discover_network_credit/test_data/TD-TC-010791.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**293 TCs** (Main)<br>TC-010781 → TD-TC-010781.step1.purchase.json, TD-TC-010781.step2.timeout-reversal.json<br>TC-010782 → TD-TC-010782.step1.purchase.json, TD-TC-010782.step2.void.json<br>TC-010784 → TD-TC-010784.step1.purchase.json, TD-TC-010784.step2.timeout-reversal.json, TD-TC-010784.step3.timeout-reversal.json<br>TC-010786 → TD-TC-010786.step1.purchase.json, TD-TC-010786.step2.timeout-reversal.json<br>TC-010787 → TD-TC-010787.step1.purchase.json, TD-TC-010787.step2.timeout-reversal.json<br>TC-010788 → TD-TC-010788.step1.purchase.json, TD-TC-010788.step2.timeout-reversal.json<br>TC-010789 → TD-TC-010789.step1.purchase.json, TD-TC-010789.step2.timeout-reversal.json, TD-TC-010789.step3.timeout-reversal.json, TD-TC-010789.step4.timeout-reversal.json<br>TC-010790 → TD-TC-010790.step1.purchase.json, TD-TC-010790.step2.reversal.json, TD-TC-010790.step3.totals.json<br>TC-010824 → TD-TC-010824.step1.purchase.json, TD-TC-010824.step2.reversal.json<br>TC-010825 → TD-TC-010825.step1.purchase.json, TD-TC-010825.step2.timeout-reversal.json<br>TC-010826 → TD-TC-010826.step1.purchase.json, TD-TC-010826.step2.void.json<br>TC-010828 → TD-TC-010828.step1.purchase.json, TD-TC-010828.step2.timeout-reversal.json, TD-TC-010828.step3.timeout-reversal.json<br>TC-010830 → TD-TC-010830.step1.purchase.json, TD-TC-010830.step2.timeout-reversal.json<br>TC-010831 → TD-TC-010831.step1.purchase.json, TD-TC-010831.step2.timeout-reversal.json<br>TC-010832 → TD-TC-010832.step1.purchase.json, TD-TC-010832.step2.timeout-reversal.json<br>TC-010833 → TD-TC-010833.step1.purchase.json, TD-TC-010833.step2.timeout-reversal.json, TD-TC-010833.step3.timeout-reversal.json, TD-TC-010833.step4.timeout-reversal.json<br>TC-010834 → TD-TC-010834.step1.purchase.json, TD-TC-010834.step2.reversal.json, TD-TC-010834.step3.totals.json<br>TC-010844 → TD-TC-010844.step1.purchase.json, TD-TC-010844.step2.reversal.json<br>TC-010866 → TD-TC-010866.step1.purchase.json, TD-TC-010866.step2.reversal.json<br>TC-010867 → TD-TC-010867.step1.purchase.json, TD-TC-010867.step2.timeout-reversal.json<br>TC-010868 → TD-TC-010868.step1.purchase.json, TD-TC-010868.step2.void.json<br>TC-010870 → TD-TC-010870.step1.purchase.json, TD-TC-010870.step2.timeout-reversal.json, TD-TC-010870.step3.timeout-reversal.json<br>TC-010872 → TD-TC-010872.step1.purchase.json, TD-TC-010872.step2.timeout-reversal.json<br>TC-010873 → TD-TC-010873.step1.purchase.json, TD-TC-010873.step2.timeout-reversal.json<br>TC-010874 → TD-TC-010874.step1.purchase.json, TD-TC-010874.step2.timeout-reversal.json<br>TC-010875 → TD-TC-010875.step1.purchase.json, TD-TC-010875.step2.timeout-reversal.json, TD-TC-010875.step3.timeout-reversal.json, TD-TC-010875.step4.timeout-reversal.json<br>TC-010876 → TD-TC-010876.step1.purchase.json, TD-TC-010876.step2.reversal.json, TD-TC-010876.step3.totals.json<br>TC-010884 → TD-TC-010884.json<br>TC-010905 → TD-TC-010905.step1.purchase.json, TD-TC-010905.step2.reversal.json<br>TC-010906 → TD-TC-010906.step1.purchase.json, TD-TC-010906.step2.timeout-reversal.json<br>TC-010907 → TD-TC-010907.step1.purchase.json, TD-TC-010907.step2.void.json<br>TC-010909 → TD-TC-010909.step1.purchase.json, TD-TC-010909.step2.timeout-reversal.json, TD-TC-010909.step3.timeout-reversal.json<br>TC-010911 → TD-TC-010911.step1.purchase.json, TD-TC-010911.step2.timeout-reversal.json<br>TC-010912 → TD-TC-010912.step1.purchase.json, TD-TC-010912.step2.timeout-reversal.json<br>TC-010913 → TD-TC-010913.step1.purchase.json, TD-TC-010913.step2.timeout-reversal.json<br>TC-010914 → TD-TC-010914.step1.purchase.json, TD-TC-010914.step2.timeout-reversal.json, TD-TC-010914.step3.timeout-reversal.json, TD-TC-010914.step4.timeout-reversal.json<br>TC-010915 → TD-TC-010915.step1.purchase.json, TD-TC-010915.step2.reversal.json, TD-TC-010915.step3.totals.json<br>TC-010944 → TD-TC-010944.step1.purchase.json, TD-TC-010944.step2.reversal.json<br>TC-010945 → TD-TC-010945.step1.purchase.json, TD-TC-010945.step2.timeout-reversal.json<br>TC-010946 → TD-TC-010946.step1.purchase.json, TD-TC-010946.step2.void.json<br>TC-010948 → TD-TC-010948.step1.purchase.json, TD-TC-010948.step2.timeout-reversal.json, TD-TC-010948.step3.timeout-reversal.json<br>TC-010950 → TD-TC-010950.step1.purchase.json, TD-TC-010950.step2.timeout-reversal.json<br>TC-010951 → TD-TC-010951.step1.purchase.json, TD-TC-010951.step2.timeout-reversal.json<br>TC-010952 → TD-TC-010952.step1.purchase.json, TD-TC-010952.step2.timeout-reversal.json<br>TC-010953 → TD-TC-010953.step1.purchase.json, TD-TC-010953.step2.timeout-reversal.json, TD-TC-010953.step3.timeout-reversal.json, TD-TC-010953.step4.timeout-reversal.json<br>TC-010954 → TD-TC-010954.step1.purchase.json, TD-TC-010954.step2.reversal.json, TD-TC-010954.step3.totals.json<br>TC-010983 → TD-TC-010983.step1.purchase.json, TD-TC-010983.step2.reversal.json<br>TC-010984 → TD-TC-010984.step1.purchase.json, TD-TC-010984.step2.timeout-reversal.json<br>TC-010985 → TD-TC-010985.step1.purchase.json, TD-TC-010985.step2.void.json<br>TC-010987 → TD-TC-010987.step1.purchase.json, TD-TC-010987.step2.timeout-reversal.json, TD-TC-010987.step3.timeout-reversal.json<br>TC-010989 → TD-TC-010989.step1.purchase.json, TD-TC-010989.step2.timeout-reversal.json<br>TC-010990 → TD-TC-010990.step1.purchase.json, TD-TC-010990.step2.timeout-reversal.json<br>TC-010991 → TD-TC-010991.step1.purchase.json, TD-TC-010991.step2.timeout-reversal.json<br>TC-010992 → TD-TC-010992.step1.purchase.json, TD-TC-010992.step2.timeout-reversal.json, TD-TC-010992.step3.timeout-reversal.json, TD-TC-010992.step4.timeout-reversal.json<br>TC-010993 → TD-TC-010993.step1.purchase.json, TD-TC-010993.step2.reversal.json, TD-TC-010993.step3.totals.json<br>TC-011024 → TD-TC-011024.step1.purchase.json, TD-TC-011024.step2.reversal.json<br>TC-011025 → TD-TC-011025.step1.purchase.json, TD-TC-011025.step2.timeout-reversal.json<br>TC-011026 → TD-TC-011026.step1.purchase.json, TD-TC-011026.step2.void.json<br>TC-011028 → TD-TC-011028.step1.purchase.json, TD-TC-011028.step2.timeout-reversal.json, TD-TC-011028.step3.timeout-reversal.json<br>TC-011030 → TD-TC-011030.step1.purchase.json, TD-TC-011030.step2.timeout-reversal.json<br>TC-011031 → TD-TC-011031.step1.purchase.json, TD-TC-011031.step2.timeout-reversal.json<br>TC-011032 → TD-TC-011032.step1.purchase.json, TD-TC-011032.step2.timeout-reversal.json<br>TC-011033 → TD-TC-011033.step1.purchase.json, TD-TC-011033.step2.timeout-reversal.json, TD-TC-011033.step3.timeout-reversal.json, TD-TC-011033.step4.timeout-reversal.json<br>TC-011034 → TD-TC-011034.step1.purchase.json, TD-TC-011034.step2.reversal.json, TD-TC-011034.step3.totals.json<br>TC-011062 → TD-TC-011062.step1.purchase.json, TD-TC-011062.step2.reversal.json<br>TC-011063 → TD-TC-011063.step1.purchase.json, TD-TC-011063.step2.timeout-reversal.json<br>TC-011064 → TD-TC-011064.step1.purchase.json, TD-TC-011064.step2.void.json<br>TC-011066 → TD-TC-011066.step1.purchase.json, TD-TC-011066.step2.timeout-reversal.json, TD-TC-011066.step3.timeout-reversal.json<br>TC-011068 → TD-TC-011068.step1.purchase.json, TD-TC-011068.step2.timeout-reversal.json<br>TC-011069 → TD-TC-011069.step1.purchase.json, TD-TC-011069.step2.timeout-reversal.json<br>TC-011070 → TD-TC-011070.step1.purchase.json, TD-TC-011070.step2.timeout-reversal.json<br>TC-011071 → TD-TC-011071.step1.purchase.json, TD-TC-011071.step2.timeout-reversal.json, TD-TC-011071.step3.timeout-reversal.json, TD-TC-011071.step4.timeout-reversal.json<br>TC-011072 → TD-TC-011072.step1.purchase.json, TD-TC-011072.step2.reversal.json, TD-TC-011072.step3.totals.json<br>TC-011080 → TD-TC-011080.step1.moto-purchase.json, TD-TC-011080.step2.moto-reversal.json<br>TC-011087 → TD-TC-011087.step1.moto-purchase.json, TD-TC-011087.step2.moto-reversal.json<br>TC-011088 → TD-TC-011088.step1.moto-purchase.json, TD-TC-011088.step2.timeout-reversal.json<br>TC-011089 → TD-TC-011089.step1.moto-purchase.json, TD-TC-011089.step2.moto-reversal.json, TD-TC-011089.step3.moto-reversal.json<br>TC-011090 → TD-TC-011090.step1.moto-purchase.json, TD-TC-011090.step2.timeout-reversal.json, TD-TC-011090.step3.timeout-reversal.json<br>TC-011091 → TD-TC-011091.step1.moto-purchase.json, TD-TC-011091.step2.timeout-reversal.json<br>TC-011092 → TD-TC-011092.step1.moto-purchase.json, TD-TC-011092.step2.moto-reversal.json, TD-TC-011092.step3.totals.json<br>TC-011101 → TD-TC-011101.step1.moto-purchase.json, TD-TC-011101.step2.moto-reversal.json<br>TC-011102 → TD-TC-011102.step1.moto-purchase.json, TD-TC-011102.step2.timeout-reversal.json<br>TC-011103 → TD-TC-011103.step1.moto-purchase.json, TD-TC-011103.step2.moto-reversal.json, TD-TC-011103.step3.moto-reversal.json<br>TC-011104 → TD-TC-011104.step1.moto-purchase.json, TD-TC-011104.step2.timeout-reversal.json, TD-TC-011104.step3.timeout-reversal.json<br>TC-011105 → TD-TC-011105.step1.moto-purchase.json, TD-TC-011105.step2.timeout-reversal.json<br>TC-011106 → TD-TC-011106.step1.moto-purchase.json, TD-TC-011106.step2.moto-reversal.json, TD-TC-011106.step3.totals.json<br>TC-011114 → TD-TC-011114.step1.auth-only.json, TD-TC-011114.step2.cancellation.json<br>TC-011116 → TD-TC-011116.step1.auth-only.json, TD-TC-011116.step2.completion.json, TD-TC-011116.step3.reversal.json<br>TC-011117 → TD-TC-011117.step1.auth-only.json, TD-TC-011117.step2.completion.json, TD-TC-011117.step3.timeout-reversal.json<br>TC-011120 → TD-TC-011120.step1.auth-only.json, TD-TC-011120.step2.cancellation.json<br>TC-011124 → TD-TC-011124.step1.auth-only.json, TD-TC-011124.step2.cancellation.json, TD-TC-011124.step3.cancellation.json<br>TC-011125 → TD-TC-011125.step1.auth-only.json, TD-TC-011125.step2.cancellation.json<br>TC-011126 → TD-TC-011126.step1.auth-only.json, TD-TC-011126.step2.cancellation.json, TD-TC-011126.step3.totals.json<br>TC-011137 → TD-TC-011137.step1.auth-only.json, TD-TC-011137.step2.cancellation.json<br>TC-011139 → TD-TC-011139.step1.auth-only.json, TD-TC-011139.step2.completion.json, TD-TC-011139.step3.reversal.json<br>TC-011140 → TD-TC-011140.step1.auth-only.json, TD-TC-011140.step2.completion.json, TD-TC-011140.step3.timeout-reversal.json<br>TC-011143 → TD-TC-011143.step1.auth-only.json, TD-TC-011143.step2.cancellation.json<br>TC-011147 → TD-TC-011147.step1.auth-only.json, TD-TC-011147.step2.cancellation.json, TD-TC-011147.step3.cancellation.json<br>TC-011148 → TD-TC-011148.step1.auth-only.json, TD-TC-011148.step2.cancellation.json<br>TC-011149 → TD-TC-011149.step1.auth-only.json, TD-TC-011149.step2.cancellation.json, TD-TC-011149.step3.totals.json<br>TC-011155 → TD-TC-011155.step1.auth-only.json, TD-TC-011155.step2.cancellation.json<br>TC-011162 → TD-TC-011162.step1.auth-only.json, TD-TC-011162.step2.cancellation.json<br>TC-011164 → TD-TC-011164.step1.auth-only.json, TD-TC-011164.step2.completion.json, TD-TC-011164.step3.reversal.json<br>TC-011165 → TD-TC-011165.step1.auth-only.json, TD-TC-011165.step2.completion.json, TD-TC-011165.step3.timeout-reversal.json<br>TC-011168 → TD-TC-011168.step1.auth-only.json, TD-TC-011168.step2.cancellation.json<br>TC-011170 → TD-TC-011170.step1.auth-only.json, TD-TC-011170.step2.cancellation.json, TD-TC-011170.step3.cancellation.json<br>TC-011171 → TD-TC-011171.step1.auth-only.json, TD-TC-011171.step2.cancellation.json<br>TC-011172 → TD-TC-011172.step1.auth-only.json, TD-TC-011172.step2.cancellation.json, TD-TC-011172.step3.totals.json<br>TC-011182 → TD-TC-011182.step1.auth-only.json, TD-TC-011182.step2.cancellation.json<br>TC-011184 → TD-TC-011184.step1.auth-only.json, TD-TC-011184.step2.completion.json, TD-TC-011184.step3.reversal.json<br>TC-011185 → TD-TC-011185.step1.auth-only.json, TD-TC-011185.step2.completion.json, TD-TC-011185.step3.timeout-reversal.json<br>TC-011188 → TD-TC-011188.step1.auth-only.json, TD-TC-011188.step2.cancellation.json<br>TC-011190 → TD-TC-011190.step1.auth-only.json, TD-TC-011190.step2.cancellation.json, TD-TC-011190.step3.cancellation.json<br>TC-011191 → TD-TC-011191.step1.auth-only.json, TD-TC-011191.step2.cancellation.json<br>TC-011192 → TD-TC-011192.step1.auth-only.json, TD-TC-011192.step2.cancellation.json, TD-TC-011192.step3.totals.json<br>TC-011202 → TD-TC-011202.step1.auth-only.json, TD-TC-011202.step2.cancellation.json<br>TC-011204 → TD-TC-011204.step1.auth-only.json, TD-TC-011204.step2.completion.json, TD-TC-011204.step3.reversal.json<br>TC-011205 → TD-TC-011205.step1.auth-only.json, TD-TC-011205.step2.completion.json, TD-TC-011205.step3.timeout-reversal.json<br>TC-011208 → TD-TC-011208.step1.auth-only.json, TD-TC-011208.step2.cancellation.json<br>TC-011210 → TD-TC-011210.step1.auth-only.json, TD-TC-011210.step2.cancellation.json, TD-TC-011210.step3.cancellation.json<br>TC-011211 → TD-TC-011211.step1.auth-only.json, TD-TC-011211.step2.cancellation.json<br>TC-011212 → TD-TC-011212.step1.auth-only.json, TD-TC-011212.step2.cancellation.json, TD-TC-011212.step3.totals.json<br>TC-011222 → TD-TC-011222.step1.auth-only.json, TD-TC-011222.step2.cancellation.json<br>TC-011224 → TD-TC-011224.step1.auth-only.json, TD-TC-011224.step2.completion.json, TD-TC-011224.step3.reversal.json<br>TC-011225 → TD-TC-011225.step1.auth-only.json, TD-TC-011225.step2.completion.json, TD-TC-011225.step3.timeout-reversal.json<br>TC-011228 → TD-TC-011228.step1.auth-only.json, TD-TC-011228.step2.cancellation.json<br>TC-011230 → TD-TC-011230.step1.auth-only.json, TD-TC-011230.step2.cancellation.json, TD-TC-011230.step3.cancellation.json<br>TC-011231 → TD-TC-011231.step1.auth-only.json, TD-TC-011231.step2.cancellation.json<br>TC-011232 → TD-TC-011232.step1.auth-only.json, TD-TC-011232.step2.cancellation.json, TD-TC-011232.step3.totals.json<br>TC-011242 → TD-TC-011242.step1.auth-only.json, TD-TC-011242.step2.cancellation.json<br>TC-011244 → TD-TC-011244.step1.auth-only.json, TD-TC-011244.step2.completion.json, TD-TC-011244.step3.reversal.json<br>TC-011245 → TD-TC-011245.step1.auth-only.json, TD-TC-011245.step2.completion.json, TD-TC-011245.step3.timeout-reversal.json<br>TC-011248 → TD-TC-011248.step1.auth-only.json, TD-TC-011248.step2.cancellation.json<br>TC-011250 → TD-TC-011250.step1.auth-only.json, TD-TC-011250.step2.cancellation.json, TD-TC-011250.step3.cancellation.json<br>TC-011251 → TD-TC-011251.step1.auth-only.json, TD-TC-011251.step2.cancellation.json<br>TC-011252 → TD-TC-011252.step1.auth-only.json, TD-TC-011252.step2.cancellation.json, TD-TC-011252.step3.totals.json<br>TC-011262 → TD-TC-011262.step1.auth-only.json, TD-TC-011262.step2.cancellation.json<br>TC-011264 → TD-TC-011264.step1.auth-only.json, TD-TC-011264.step2.completion.json, TD-TC-011264.step3.reversal.json<br>TC-011265 → TD-TC-011265.step1.auth-only.json, TD-TC-011265.step2.completion.json, TD-TC-011265.step3.timeout-reversal.json<br>TC-011268 → TD-TC-011268.step1.auth-only.json, TD-TC-011268.step2.cancellation.json<br>TC-011270 → TD-TC-011270.step1.auth-only.json, TD-TC-011270.step2.cancellation.json, TD-TC-011270.step3.cancellation.json<br>TC-011271 → TD-TC-011271.step1.auth-only.json, TD-TC-011271.step2.cancellation.json<br>TC-011272 → TD-TC-011272.step1.auth-only.json, TD-TC-011272.step2.cancellation.json, TD-TC-011272.step3.totals.json<br>TC-011282 → TD-TC-011282.step1.moto-auth-only.json, TD-TC-011282.step2.cancellation.json<br>TC-011284 → TD-TC-011284.step1.moto-auth-only.json, TD-TC-011284.step2.cancellation.json, TD-TC-011284.step3.cancellation.json<br>TC-011285 → TD-TC-011285.step1.moto-auth-only.json, TD-TC-011285.step2.cancellation.json<br>TC-011286 → TD-TC-011286.step1.moto-auth-only.json, TD-TC-011286.step2.cancellation.json, TD-TC-011286.step3.totals.json<br>TC-011291 → TD-TC-011291.json<br>TC-011292 → TD-TC-011292.json<br>TC-011293 → TD-TC-011293.json<br>TC-011294 → TD-TC-011294.json<br>TC-011295 → TD-TC-011295.json<br>TC-011296 → TD-TC-011296.json<br>TC-011297 → TD-TC-011297.json<br>TC-011298 → TD-TC-011298.json<br>TC-011299 → TD-TC-011299.json<br>TC-011300 → TD-TC-011300.json<br>TC-011312 → TD-TC-011312.step1.moto-auth-only.json, TD-TC-011312.step2.cancellation.json<br>TC-011314 → TD-TC-011314.step1.moto-auth-only.json, TD-TC-011314.step2.cancellation.json, TD-TC-011314.step3.cancellation.json<br>TC-011315 → TD-TC-011315.step1.moto-auth-only.json, TD-TC-011315.step2.cancellation.json<br>TC-011316 → TD-TC-011316.step1.moto-auth-only.json, TD-TC-011316.step2.cancellation.json, TD-TC-011316.step3.totals.json<br>TC-011321 → TD-TC-011321.json<br>TC-011322 → TD-TC-011322.step1.return.json, TD-TC-011322.step2.void-return.json<br>TC-011323 → TD-TC-011323.step1.return.json, TD-TC-011323.step2.void-return.json<br>TC-011324 → TD-TC-011324.step1.return.json, TD-TC-011324.step2.void-return.json<br>TC-011325 → TD-TC-011325.step1.return.json, TD-TC-011325.step2.void-return.json, TD-TC-011325.step3.void-return.json<br>TC-011326 → TD-TC-011326.step1.return.json, TD-TC-011326.step2.void-return.json, TD-TC-011326.step3.totals.json<br>TC-011327 → TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json<br>TC-011328 → TD-TC-011328.json<br>TC-011330 → TD-TC-011330.json<br>TC-011331 → TD-TC-011331.step1.return.json, TD-TC-011331.step2.void-return.json<br>TC-011332 → TD-TC-011332.step1.return.json, TD-TC-011332.step2.void-return.json<br>TC-011333 → TD-TC-011333.step1.return.json, TD-TC-011333.step2.void-return.json<br>TC-011334 → TD-TC-011334.step1.return.json, TD-TC-011334.step2.void-return.json, TD-TC-011334.step3.void-return.json<br>TC-011335 → TD-TC-011335.step1.return.json, TD-TC-011335.step2.void-return.json, TD-TC-011335.step3.totals.json<br>TC-011336 → TD-TC-011336.step1.return.json, TD-TC-011336.step2.totals.json<br>TC-011337 → TD-TC-011337.json<br>TC-011339 → TD-TC-011339.json<br>TC-011340 → TD-TC-011340.step1.return.json, TD-TC-011340.step2.void-return.json<br>TC-011341 → TD-TC-011341.step1.return.json, TD-TC-011341.step2.void-return.json<br>TC-011342 → TD-TC-011342.step1.return.json, TD-TC-011342.step2.void-return.json<br>TC-011343 → TD-TC-011343.step1.return.json, TD-TC-011343.step2.void-return.json, TD-TC-011343.step3.void-return.json<br>TC-011344 → TD-TC-011344.step1.return.json, TD-TC-011344.step2.void-return.json, TD-TC-011344.step3.totals.json<br>TC-011345 → TD-TC-011345.step1.return.json, TD-TC-011345.step2.totals.json<br>TC-011347 → TD-TC-011347.step1.return.json, TD-TC-011347.step2.void-return.json<br>TC-011348 → TD-TC-011348.json<br>TC-011349 → TD-TC-011349.step1.return.json, TD-TC-011349.step2.void-return.json<br>TC-011350 → TD-TC-011350.step1.return.json, TD-TC-011350.step2.void-return.json<br>TC-011351 → TD-TC-011351.step1.return.json, TD-TC-011351.step2.void-return.json<br>TC-011352 → TD-TC-011352.step1.return.json, TD-TC-011352.step2.void-return.json, TD-TC-011352.step3.void-return.json<br>TC-011353 → TD-TC-011353.step1.return.json, TD-TC-011353.step2.void-return.json, TD-TC-011353.step3.totals.json<br>TC-011354 → TD-TC-011354.step1.return.json, TD-TC-011354.step2.totals.json<br>TC-011356 → TD-TC-011356.json<br>TC-011357 → TD-TC-011357.step1.return.json, TD-TC-011357.step2.void-return.json<br>TC-011358 → TD-TC-011358.step1.return.json, TD-TC-011358.step2.void-return.json<br>TC-011359 → TD-TC-011359.step1.return.json, TD-TC-011359.step2.void-return.json<br>TC-011360 → TD-TC-011360.step1.return.json, TD-TC-011360.step2.void-return.json, TD-TC-011360.step3.void-return.json<br>TC-011361 → TD-TC-011361.step1.return.json, TD-TC-011361.step2.void-return.json, TD-TC-011361.step3.totals.json<br>TC-011362 → TD-TC-011362.step1.return.json, TD-TC-011362.step2.totals.json<br>TC-011364 → TD-TC-011364.json<br>TC-011365 → TD-TC-011365.step1.return.json, TD-TC-011365.step2.void-return.json<br>TC-011366 → TD-TC-011366.step1.return.json, TD-TC-011366.step2.void-return.json<br>TC-011367 → TD-TC-011367.step1.return.json, TD-TC-011367.step2.void-return.json<br>TC-011368 → TD-TC-011368.step1.return.json, TD-TC-011368.step2.void-return.json, TD-TC-011368.step3.void-return.json<br>TC-011369 → TD-TC-011369.step1.return.json, TD-TC-011369.step2.void-return.json, TD-TC-011369.step3.totals.json<br>TC-011370 → TD-TC-011370.step1.return.json, TD-TC-011370.step2.totals.json<br>TC-011372 → TD-TC-011372.json<br>TC-011373 → TD-TC-011373.step1.return.json, TD-TC-011373.step2.void-return.json<br>TC-011374 → TD-TC-011374.step1.return.json, TD-TC-011374.step2.void-return.json<br>TC-011375 → TD-TC-011375.step1.return.json, TD-TC-011375.step2.void-return.json<br>TC-011376 → TD-TC-011376.step1.return.json, TD-TC-011376.step2.void-return.json, TD-TC-011376.step3.void-return.json<br>TC-011377 → TD-TC-011377.step1.return.json, TD-TC-011377.step2.void-return.json, TD-TC-011377.step3.totals.json<br>TC-011378 → TD-TC-011378.step1.return.json, TD-TC-011378.step2.totals.json<br>TC-011380 → TD-TC-011380.json<br>TC-011381 → TD-TC-011381.step1.return.json, TD-TC-011381.step2.void-return.json<br>TC-011382 → TD-TC-011382.step1.return.json, TD-TC-011382.step2.void-return.json<br>TC-011383 → TD-TC-011383.step1.return.json, TD-TC-011383.step2.void-return.json<br>TC-011384 → TD-TC-011384.step1.return.json, TD-TC-011384.step2.void-return.json, TD-TC-011384.step3.void-return.json<br>TC-011385 → TD-TC-011385.step1.return.json, TD-TC-011385.step2.void-return.json, TD-TC-011385.step3.totals.json<br>TC-011386 → TD-TC-011386.step1.return.json, TD-TC-011386.step2.totals.json<br>TC-011388 → TD-TC-011388.json<br>TC-011389 → TD-TC-011389.step1.balance-inquiry.json, TD-TC-011389.step2.totals.json<br>TC-011390 → TD-TC-011390.json<br>TC-011392 → TD-TC-011392.json<br>TC-011393 → TD-TC-011393.step1.balance-inquiry.json, TD-TC-011393.step2.totals.json<br>TC-011394 → TD-TC-011394.json<br>TC-011396 → TD-TC-011396.json<br>TC-011397 → TD-TC-011397.step1.balance-inquiry.json, TD-TC-011397.step2.totals.json<br>TC-011399 → TD-TC-011399.json<br>TC-011400 → TD-TC-011400.step1.balance-inquiry.json, TD-TC-011400.step2.totals.json<br>TC-011402 → TD-TC-011402.json<br>TC-011403 → TD-TC-011403.step1.balance-inquiry.json, TD-TC-011403.step2.totals.json<br>TC-011405 → TD-TC-011405.json<br>TC-011406 → TD-TC-011406.step1.balance-inquiry.json, TD-TC-011406.step2.totals.json<br>TC-011408 → TD-TC-011408.json<br>TC-011409 → TD-TC-011409.step1.balance-inquiry.json, TD-TC-011409.step2.totals.json<br>TC-011411 → TD-TC-011411.json<br>TC-011412 → TD-TC-011412.step1.balance-inquiry.json, TD-TC-011412.step2.totals.json<br>TC-011443 → TD-TC-011443.step1.purchase.json, TD-TC-011443.step2.reversal.json, TD-TC-011443.step3.reversal.json<br>TC-011447 → TD-TC-011447.step1.purchase.json, TD-TC-011447.step2.reversal.json, TD-TC-011447.step3.reversal.json<br>TC-011451 → TD-TC-011451.step1.purchase.json, TD-TC-011451.step2.reversal.json, TD-TC-011451.step3.reversal.json<br>TC-011454 → TD-TC-011454.step1.purchase.json, TD-TC-011454.step2.reversal.json, TD-TC-011454.step3.reversal.json<br>TC-011457 → TD-TC-011457.step1.purchase.json, TD-TC-011457.step2.reversal.json, TD-TC-011457.step3.reversal.json<br>TC-011460 → TD-TC-011460.step1.purchase.json, TD-TC-011460.step2.reversal.json, TD-TC-011460.step3.reversal.json<br>TC-011463 → TD-TC-011463.step1.purchase.json, TD-TC-011463.step2.reversal.json, TD-TC-011463.step3.reversal.json<br>TC-011479 → TD-TC-011479.json<br>TC-011480 → TD-TC-011480.json<br>TC-011481 → TD-TC-011481.json<br>TC-011482 → TD-TC-011482.json<br>TC-011483 → TD-TC-011483.json<br>TC-011484 → TD-TC-011484.json<br>TC-011485 → TD-TC-011485.json<br>TC-011487 → TD-TC-011487.step1.purchase.json, TD-TC-011487.step2.timeout-reversal.json<br>TC-011488 → TD-TC-011488.step1.purchase.json, TD-TC-011488.step2.timeout-reversal.json, TD-TC-011488.step3.timeout-reversal.json<br>TC-011493 → TD-TC-011493.step1.purchase.json, TD-TC-011493.step2.timeout-reversal.json<br>TC-011494 → TD-TC-011494.step1.purchase.json, TD-TC-011494.step2.timeout-reversal.json, TD-TC-011494.step3.timeout-reversal.json<br>TC-011499 → TD-TC-011499.step1.purchase.json, TD-TC-011499.step2.timeout-reversal.json<br>TC-011500 → TD-TC-011500.step1.purchase.json, TD-TC-011500.step2.timeout-reversal.json, TD-TC-011500.step3.timeout-reversal.json<br>TC-011504 → TD-TC-011504.step1.purchase.json, TD-TC-011504.step2.timeout-reversal.json<br>TC-011505 → TD-TC-011505.step1.purchase.json, TD-TC-011505.step2.timeout-reversal.json, TD-TC-011505.step3.timeout-reversal.json<br>TC-011509 → TD-TC-011509.step1.purchase.json, TD-TC-011509.step2.timeout-reversal.json<br>TC-011510 → TD-TC-011510.step1.purchase.json, TD-TC-011510.step2.timeout-reversal.json, TD-TC-011510.step3.timeout-reversal.json<br>TC-011514 → TD-TC-011514.step1.auth-only.json, TD-TC-011514.step2.cancellation.json<br>TC-011516 → TD-TC-011516.step1.auth-only.json, TD-TC-011516.step2.completion.json, TD-TC-011516.step3.timeout-reversal.json<br>TC-011519 → TD-TC-011519.step1.auth-only.json, TD-TC-011519.step2.cancellation.json<br>TC-011523 → TD-TC-011523.step1.auth-only.json, TD-TC-011523.step2.cancellation.json, TD-TC-011523.step3.cancellation.json<br>TC-011526 → TD-TC-011526.step1.auth-only.json, TD-TC-011526.step2.cancellation.json<br>TC-011528 → TD-TC-011528.step1.auth-only.json, TD-TC-011528.step2.completion.json, TD-TC-011528.step3.timeout-reversal.json<br>TC-011531 → TD-TC-011531.step1.auth-only.json, TD-TC-011531.step2.cancellation.json<br>TC-011535 → TD-TC-011535.step1.auth-only.json, TD-TC-011535.step2.cancellation.json, TD-TC-011535.step3.cancellation.json<br>TC-011537 → TD-TC-011537.step1.auth-only.json, TD-TC-011537.step2.cancellation.json<br>TC-011540 → TD-TC-011540.step1.auth-only.json, TD-TC-011540.step2.cancellation.json<br>TC-011542 → TD-TC-011542.step1.auth-only.json, TD-TC-011542.step2.completion.json, TD-TC-011542.step3.timeout-reversal.json<br>TC-011545 → TD-TC-011545.step1.auth-only.json, TD-TC-011545.step2.cancellation.json<br>TC-011547 → TD-TC-011547.step1.auth-only.json, TD-TC-011547.step2.cancellation.json, TD-TC-011547.step3.cancellation.json<br>TC-011550 → TD-TC-011550.step1.auth-only.json, TD-TC-011550.step2.cancellation.json<br>TC-011552 → TD-TC-011552.step1.auth-only.json, TD-TC-011552.step2.completion.json, TD-TC-011552.step3.timeout-reversal.json<br>TC-011555 → TD-TC-011555.step1.auth-only.json, TD-TC-011555.step2.cancellation.json<br>TC-011557 → TD-TC-011557.step1.auth-only.json, TD-TC-011557.step2.cancellation.json, TD-TC-011557.step3.cancellation.json<br>TC-011560 → TD-TC-011560.step1.auth-only.json, TD-TC-011560.step2.cancellation.json<br>TC-011562 → TD-TC-011562.step1.auth-only.json, TD-TC-011562.step2.completion.json, TD-TC-011562.step3.timeout-reversal.json<br>TC-011565 → TD-TC-011565.step1.auth-only.json, TD-TC-011565.step2.cancellation.json<br>TC-011567 → TD-TC-011567.step1.auth-only.json, TD-TC-011567.step2.cancellation.json, TD-TC-011567.step3.cancellation.json<br>TC-011571 → TD-TC-011571.step1.purchase.json, TD-TC-011571.step2.timeout-reversal.json<br>TC-011572 → TD-TC-011572.step1.purchase.json, TD-TC-011572.step2.timeout-reversal.json, TD-TC-011572.step3.timeout-reversal.json<br>TC-011577 → TD-TC-011577.step1.purchase.json, TD-TC-011577.step2.timeout-reversal.json<br>TC-011578 → TD-TC-011578.step1.purchase.json, TD-TC-011578.step2.timeout-reversal.json, TD-TC-011578.step3.timeout-reversal.json<br>TC-011582 → TD-TC-011582.step1.purchase.json, TD-TC-011582.step2.timeout-reversal.json<br>TC-011583 → TD-TC-011583.step1.purchase.json, TD-TC-011583.step2.timeout-reversal.json, TD-TC-011583.step3.timeout-reversal.json<br>TC-011586 → TD-TC-011586.step1.purchase.json, TD-TC-011586.step2.timeout-reversal.json<br>TC-011587 → TD-TC-011587.step1.purchase.json, TD-TC-011587.step2.timeout-reversal.json, TD-TC-011587.step3.timeout-reversal.json<br>TC-011590 → TD-TC-011590.step1.purchase.json, TD-TC-011590.step2.timeout-reversal.json<br>TC-011591 → TD-TC-011591.step1.purchase.json, TD-TC-011591.step2.timeout-reversal.json, TD-TC-011591.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-010780.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010781** (BR5_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-010781.step1.purchase.json`, `TD-TC-010781.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-010781.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011942051880299`**<br>• **Card Discretionary Block Data** = **`280220117597588`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010781.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`6011942051880299`**<br>• **Card Discretionary Block Data** = **`2802`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107811`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 23](<../../../../30_11_11_full_run/discover_network_credit/test_cases/test_cases.jsonl#L23>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-010782 → TD-TC-010782.step1.purchase.json, TD-TC-010782.step2.void.json<br>TC-010783 → TD-TC-010783.step1.purchase.json, TD-TC-010783.step2.split-tender.json<br>TC-010787 → TD-TC-010787.step1.purchase.json, TD-TC-010787.step2.timeout-reversal.json<br>TC-010826 → TD-TC-010826.step1.purchase.json, TD-TC-010826.step2.void.json<br>TC-010827 → TD-TC-010827.step1.purchase.json, TD-TC-010827.step2.split-tender.json<br>TC-010831 → TD-TC-010831.step1.purchase.json, TD-TC-010831.step2.timeout-reversal.json<br>TC-010868 → TD-TC-010868.step1.purchase.json, TD-TC-010868.step2.void.json<br>TC-010869 → TD-TC-010869.step1.purchase.json, TD-TC-010869.step2.split-tender.json<br>TC-010873 → TD-TC-010873.step1.purchase.json, TD-TC-010873.step2.timeout-reversal.json<br>TC-010907 → TD-TC-010907.step1.purchase.json, TD-TC-010907.step2.void.json<br>TC-010908 → TD-TC-010908.step1.purchase.json, TD-TC-010908.step2.split-tender.json<br>TC-010912 → TD-TC-010912.step1.purchase.json, TD-TC-010912.step2.timeout-reversal.json<br>TC-010946 → TD-TC-010946.step1.purchase.json, TD-TC-010946.step2.void.json<br>TC-010947 → TD-TC-010947.step1.purchase.json, TD-TC-010947.step2.split-tender.json<br>TC-010951 → TD-TC-010951.step1.purchase.json, TD-TC-010951.step2.timeout-reversal.json<br>TC-010985 → TD-TC-010985.step1.purchase.json, TD-TC-010985.step2.void.json<br>TC-010986 → TD-TC-010986.step1.purchase.json, TD-TC-010986.step2.split-tender.json<br>TC-010990 → TD-TC-010990.step1.purchase.json, TD-TC-010990.step2.timeout-reversal.json<br>TC-011026 → TD-TC-011026.step1.purchase.json, TD-TC-011026.step2.void.json<br>TC-011027 → TD-TC-011027.step1.purchase.json, TD-TC-011027.step2.split-tender.json<br>TC-011031 → TD-TC-011031.step1.purchase.json, TD-TC-011031.step2.timeout-reversal.json<br>TC-011064 → TD-TC-011064.step1.purchase.json, TD-TC-011064.step2.void.json<br>TC-011065 → TD-TC-011065.step1.purchase.json, TD-TC-011065.step2.split-tender.json<br>TC-011069 → TD-TC-011069.step1.purchase.json, TD-TC-011069.step2.timeout-reversal.json<br>TC-011120 → TD-TC-011120.step1.auth-only.json, TD-TC-011120.step2.cancellation.json<br>TC-011121 → TD-TC-011121.step1.auth-only.json, TD-TC-011121.step2.split-tender.json<br>TC-011143 → TD-TC-011143.step1.auth-only.json, TD-TC-011143.step2.cancellation.json<br>TC-011144 → TD-TC-011144.step1.auth-only.json, TD-TC-011144.step2.split-tender.json<br>TC-011168 → TD-TC-011168.step1.auth-only.json, TD-TC-011168.step2.cancellation.json<br>TC-011169 → TD-TC-011169.step1.auth-only.json, TD-TC-011169.step2.split-tender.json<br>TC-011188 → TD-TC-011188.step1.auth-only.json, TD-TC-011188.step2.cancellation.json<br>TC-011189 → TD-TC-011189.step1.auth-only.json, TD-TC-011189.step2.split-tender.json<br>TC-011208 → TD-TC-011208.step1.auth-only.json, TD-TC-011208.step2.cancellation.json<br>TC-011209 → TD-TC-011209.step1.auth-only.json, TD-TC-011209.step2.split-tender.json<br>TC-011228 → TD-TC-011228.step1.auth-only.json, TD-TC-011228.step2.cancellation.json<br>TC-011229 → TD-TC-011229.step1.auth-only.json, TD-TC-011229.step2.split-tender.json<br>TC-011248 → TD-TC-011248.step1.auth-only.json, TD-TC-011248.step2.cancellation.json<br>TC-011249 → TD-TC-011249.step1.auth-only.json, TD-TC-011249.step2.split-tender.json<br>TC-011268 → TD-TC-011268.step1.auth-only.json, TD-TC-011268.step2.cancellation.json<br>TC-011269 → TD-TC-011269.step1.auth-only.json, TD-TC-011269.step2.split-tender.json<br>TC-011519 → TD-TC-011519.step1.auth-only.json, TD-TC-011519.step2.cancellation.json<br>TC-011520 → TD-TC-011520.step1.auth-only.json, TD-TC-011520.step2.split-tender.json<br>TC-011531 → TD-TC-011531.step1.auth-only.json, TD-TC-011531.step2.cancellation.json<br>TC-011532 → TD-TC-011532.step1.auth-only.json, TD-TC-011532.step2.split-tender.json<br>TC-011545 → TD-TC-011545.step1.auth-only.json, TD-TC-011545.step2.cancellation.json<br>TC-011546 → TD-TC-011546.step1.auth-only.json, TD-TC-011546.step2.split-tender.json<br>TC-011555 → TD-TC-011555.step1.auth-only.json, TD-TC-011555.step2.cancellation.json<br>TC-011556 → TD-TC-011556.step1.auth-only.json, TD-TC-011556.step2.split-tender.json<br>TC-011565 → TD-TC-011565.step1.auth-only.json, TD-TC-011565.step2.cancellation.json<br>TC-011566 → TD-TC-011566.step1.auth-only.json, TD-TC-011566.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010782** (BR5_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-010782.step1.purchase.json`, `TD-TC-010782.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-010782.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`290120126945928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-010782.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`6011554611364530`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`107821`**<br>• **Approval Number** = **`TH4XC7`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../../../../30_11_11_full_run/discover_network_credit/test_cases/test_cases.jsonl#L24>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**49 TCs** (Main)<br>TC-010760 → TD-TC-010760.json<br>TC-010766 → TD-TC-010766.json<br>TC-010767 → TD-TC-010767.json<br>TC-010803 → TD-TC-010803.json<br>TC-010809 → TD-TC-010809.json<br>TC-010810 → TD-TC-010810.json<br>TC-010845 → TD-TC-010845.json<br>TC-010852 → TD-TC-010852.json<br>TC-010885 → TD-TC-010885.json<br>TC-010892 → TD-TC-010892.json<br>TC-010923 → TD-TC-010923.json<br>TC-010930 → TD-TC-010930.json<br>TC-010963 → TD-TC-010963.json<br>TC-010970 → TD-TC-010970.json<br>TC-011002 → TD-TC-011002.json<br>TC-011009 → TD-TC-011009.json<br>TC-011019 → TD-TC-011019.json<br>TC-011020 → TD-TC-011020.json<br>TC-011042 → TD-TC-011042.json<br>TC-011049 → TD-TC-011049.json<br>TC-011291 → TD-TC-011291.json<br>TC-011292 → TD-TC-011292.json<br>TC-011293 → TD-TC-011293.json<br>TC-011294 → TD-TC-011294.json<br>TC-011295 → TD-TC-011295.json<br>TC-011296 → TD-TC-011296.json<br>TC-011297 → TD-TC-011297.json<br>TC-011298 → TD-TC-011298.json<br>TC-011299 → TD-TC-011299.json<br>TC-011300 → TD-TC-011300.json<br>TC-011570 → TD-TC-011570.json<br>TC-011576 → TD-TC-011576.json<br>TC-011593 → TD-TC-011593.json<br>TC-011594 → TD-TC-011594.json<br>TC-011595 → TD-TC-011595.json<br>TC-011596 → TD-TC-011596.json<br>TC-011597 → TD-TC-011597.json<br>TC-011599 → TD-TC-011599.json<br>TC-011600 → TD-TC-011600.json<br>TC-011601 → TD-TC-011601.json<br>TC-011602 → TD-TC-011602.json<br>TC-011603 → TD-TC-011603.json<br>TC-011605 → TD-TC-011605.json<br>TC-011606 → TD-TC-011606.json<br>TC-011607 → TD-TC-011607.json<br>TC-011608 → TD-TC-011608.json<br>TC-011609 → TD-TC-011609.json<br>TC-011611 → TD-TC-011611.json<br>TC-011612 → TD-TC-011612.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010760** (BR5_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-010760.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011732442251890`**<br>• **Card Discretionary Block Data** = **`320820158451887`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`107601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/discover_network_credit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-011610 → TD-TC-011610.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011610** (BR5_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-011610.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`6011403645114984`**<br>• **Card Discretionary Block Data** = **`311220166488439`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`116101`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 818](<../../../../30_11_11_full_run/discover_network_credit/test_cases/test_cases.jsonl#L818>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-011002`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Segment 111 → Table 039.**<br><br>Worklist main A6 (30-11): opened TD-TC-011002/011004/011005.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule - Table 039 returned only when I-049/26 requested<br><br>**Recorded review:** `1578c3d2`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Response Segment 111 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (sub-table 02); no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TD-TC-011002/011004/011005.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule - Table 039 returned only when I-049/26 requested

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-011002`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Segment 111 → Table 045.**<br><br>Worklist main A7 (30-11): opened TD-TC-011002/011004/011005.json - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule - Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `11bef58a`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Response Segment 111 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (sub-table 02); no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-011002/011004/011005.json - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule - Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-011596`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C2 (30-11): opened TD-TC-011596.json and sidecar - expiry-only card data on a chip test; per precedent D-13 is a point for the SME, ELEM-A-RULE-010/036 do not decide the chip case.<br><br>**Action:** chip/track discretionary data<br><br>**Recorded review:** `0b807bc4`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011596** (BR5_TS12_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined"*<br>**Goal:** Variable Information Indicator value not in its documented valid values<br>**File:** `TD-TC-011596.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0927 on an EMV contactless Authorization Only (negative test of Variable Information Indicator TAAA)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-011596.json and sidecar - expiry-only card data on a chip test; per precedent D-13 is a point for the SME, ELEM-A-RULE-010/036 do not decide the chip case. ⚠️<br><br>**Step 4: Action.** chip/track discretionary data

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-011280`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): opened both TD files of TC-011280 - the test case itself flags the MOTO completion code as an SME question; no rule decides it.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `17ea27d1`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011280** (BR5_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-011280.step1.moto-auth-only.json`, `TD-TC-011280.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `step 2 Transaction Type 6 after Mail/Phone Auth Only (B)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened both TD files of TC-011280 - the test case itself flags the MOTO completion code as an SME question; no rule decides it. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-010780`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-010780 and its TD files - several acceptable codes without a stated host setup; per precedent NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `cf719463`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010780** (BR5_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-010780.step1.purchase.json`, `TD-TC-010780.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2; no host setup stated` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-010780 and its TD files - several acceptable codes without a stated host setup; per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-011127`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): opened TD-TC-011127 step2 - completion of an EMV Auth Only carries no chip data; the compendium search found no rule requiring Segment 130 on completions.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `8206f08f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `TD-TC-011127.step2.completion.json → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `completion sent without Segment 130` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-011127 step2 - completion of an EMV Auth Only carries no chip data; the compendium search found no rule requiring Segment 130 on completions. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-011002`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C10 (30-11): opened TD-TC-011002.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the format for entry mode 10 is not decided.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `26ed1b6c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011002** (BR5_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-011002.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0527 with Table 005 entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-011002.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the format for entry mode 10 is not decided. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-011127`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C12 (30-11): opened TD-TC-011127 step3 - CODE-RULE-053 says the grand total excludes AO but does not say whether an AO bucket is sent after completion.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `976dba67`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011127** (BR5_TS11_TC20)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-011127.step1.auth-only.json`, `TD-TC-011127.step2.completion.json`, `TD-TC-011127.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `only card label 'DS  ' bucket, no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-011127 step3 - CODE-RULE-053 says the grand total excludes AO but does not say whether an AO bucket is sent after completion. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-011327`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C13 (30-11): opened both TD files of TC-011327 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `63f43877`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011327** (BR5_TS21_TC8)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-011327.step1.return.json`, `TD-TC-011327.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C13 (30-11): opened both TD files of TC-011327 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-010774 → TD-TC-010774.step1.purchase.json, TD-TC-010774.step2.reversal.json<br>TC-010776 → TD-TC-010776.step1.purchase.json, TD-TC-010776.step2.timeout-reversal.json<br>TC-010817 → TD-TC-010817.step1.purchase.json, TD-TC-010817.step2.reversal.json<br>TC-010819 → TD-TC-010819.step1.purchase.json, TD-TC-010819.step2.timeout-reversal.json<br>TC-010859 → TD-TC-010859.step1.purchase.json, TD-TC-010859.step2.reversal.json<br>TC-010861 → TD-TC-010861.step1.purchase.json, TD-TC-010861.step2.timeout-reversal.json<br>TC-010899 → TD-TC-010899.step1.purchase.json, TD-TC-010899.step2.reversal.json<br>TC-010901 → TD-TC-010901.step1.purchase.json, TD-TC-010901.step2.timeout-reversal.json<br>TC-010937 → TD-TC-010937.step1.purchase.json, TD-TC-010937.step2.reversal.json<br>TC-010939 → TD-TC-010939.step1.purchase.json, TD-TC-010939.step2.timeout-reversal.json<br>TC-010977 → TD-TC-010977.step1.purchase.json, TD-TC-010977.step2.reversal.json<br>TC-010979 → TD-TC-010979.step1.purchase.json, TD-TC-010979.step2.timeout-reversal.json<br>TC-011016 → TD-TC-011016.step1.purchase.json, TD-TC-011016.step2.reversal.json<br>TC-011018 → TD-TC-011018.step1.purchase.json, TD-TC-011018.step2.timeout-reversal.json<br>TC-011056 → TD-TC-011056.step1.purchase.json, TD-TC-011056.step2.reversal.json<br>TC-011058 → TD-TC-011058.step1.purchase.json, TD-TC-011058.step2.timeout-reversal.json<br>TC-011083 → TD-TC-011083.step1.moto-purchase.json, TD-TC-011083.step2.moto-reversal.json<br>TC-011085 → TD-TC-011085.step1.moto-purchase.json, TD-TC-011085.step2.timeout-reversal.json<br>TC-011097 → TD-TC-011097.step1.moto-purchase.json, TD-TC-011097.step2.moto-reversal.json<br>TC-011099 → TD-TC-011099.step1.moto-purchase.json, TD-TC-011099.step2.timeout-reversal.json<br>TC-011111 → TD-TC-011111.step1.auth-only.json, TD-TC-011111.step2.cancellation.json<br>TC-011113 → TD-TC-011113.step1.auth-only.json, TD-TC-011113.step2.completion.json<br>TC-011134 → TD-TC-011134.step1.auth-only.json, TD-TC-011134.step2.cancellation.json<br>TC-011136 → TD-TC-011136.step1.auth-only.json, TD-TC-011136.step2.completion.json<br>TC-011159 → TD-TC-011159.step1.auth-only.json, TD-TC-011159.step2.cancellation.json<br>TC-011161 → TD-TC-011161.step1.auth-only.json, TD-TC-011161.step2.completion.json<br>TC-011179 → TD-TC-011179.step1.auth-only.json, TD-TC-011179.step2.cancellation.json<br>TC-011181 → TD-TC-011181.step1.auth-only.json, TD-TC-011181.step2.completion.json<br>TC-011199 → TD-TC-011199.step1.auth-only.json, TD-TC-011199.step2.cancellation.json<br>TC-011201 → TD-TC-011201.step1.auth-only.json, TD-TC-011201.step2.completion.json<br>TC-011219 → TD-TC-011219.step1.auth-only.json, TD-TC-011219.step2.cancellation.json<br>TC-011221 → TD-TC-011221.step1.auth-only.json, TD-TC-011221.step2.completion.json<br>TC-011239 → TD-TC-011239.step1.auth-only.json, TD-TC-011239.step2.cancellation.json<br>TC-011241 → TD-TC-011241.step1.auth-only.json, TD-TC-011241.step2.completion.json<br>TC-011259 → TD-TC-011259.step1.auth-only.json, TD-TC-011259.step2.cancellation.json<br>TC-011261 → TD-TC-011261.step1.auth-only.json, TD-TC-011261.step2.completion.json<br>TC-011279 → TD-TC-011279.step1.moto-auth-only.json, TD-TC-011279.step2.cancellation.json<br>TC-011281 → TD-TC-011281.step1.moto-auth-only.json, TD-TC-011281.step2.completion.json<br>TC-011309 → TD-TC-011309.step1.moto-auth-only.json, TD-TC-011309.step2.cancellation.json<br>TC-011311 → TD-TC-011311.step1.moto-auth-only.json, TD-TC-011311.step2.completion.json<br>TC-011323 → TD-TC-011323.step1.return.json, TD-TC-011323.step2.void-return.json<br>TC-011332 → TD-TC-011332.step1.return.json, TD-TC-011332.step2.void-return.json<br>TC-011341 → TD-TC-011341.step1.return.json, TD-TC-011341.step2.void-return.json<br>TC-011350 → TD-TC-011350.step1.return.json, TD-TC-011350.step2.void-return.json<br>TC-011358 → TD-TC-011358.step1.return.json, TD-TC-011358.step2.void-return.json<br>TC-011366 → TD-TC-011366.step1.return.json, TD-TC-011366.step2.void-return.json<br>TC-011374 → TD-TC-011374.step1.return.json, TD-TC-011374.step2.void-return.json<br>TC-011382 → TD-TC-011382.step1.return.json, TD-TC-011382.step2.void-return.json<br>TC-011600 → TD-TC-011600.json<br>TC-011601 → TD-TC-011601.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010774** (BR5_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-010774.step1.purchase.json`, `TD-TC-010774.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-010774.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-010782 → TD-TC-010782.step1.purchase.json, TD-TC-010782.step2.void.json<br>TC-010783 → TD-TC-010783.step1.purchase.json, TD-TC-010783.step2.split-tender.json<br>TC-010826 → TD-TC-010826.step1.purchase.json, TD-TC-010826.step2.void.json<br>TC-010827 → TD-TC-010827.step1.purchase.json, TD-TC-010827.step2.split-tender.json<br>TC-010868 → TD-TC-010868.step1.purchase.json, TD-TC-010868.step2.void.json<br>TC-010869 → TD-TC-010869.step1.purchase.json, TD-TC-010869.step2.split-tender.json<br>TC-010907 → TD-TC-010907.step1.purchase.json, TD-TC-010907.step2.void.json<br>TC-010908 → TD-TC-010908.step1.purchase.json, TD-TC-010908.step2.split-tender.json<br>TC-010946 → TD-TC-010946.step1.purchase.json, TD-TC-010946.step2.void.json<br>TC-010947 → TD-TC-010947.step1.purchase.json, TD-TC-010947.step2.split-tender.json<br>TC-010985 → TD-TC-010985.step1.purchase.json, TD-TC-010985.step2.void.json<br>TC-010986 → TD-TC-010986.step1.purchase.json, TD-TC-010986.step2.split-tender.json<br>TC-011026 → TD-TC-011026.step1.purchase.json, TD-TC-011026.step2.void.json<br>TC-011027 → TD-TC-011027.step1.purchase.json, TD-TC-011027.step2.split-tender.json<br>TC-011064 → TD-TC-011064.step1.purchase.json, TD-TC-011064.step2.void.json<br>TC-011065 → TD-TC-011065.step1.purchase.json, TD-TC-011065.step2.split-tender.json<br>TC-011120 → TD-TC-011120.step1.auth-only.json, TD-TC-011120.step2.cancellation.json<br>TC-011121 → TD-TC-011121.step1.auth-only.json, TD-TC-011121.step2.split-tender.json<br>TC-011143 → TD-TC-011143.step1.auth-only.json, TD-TC-011143.step2.cancellation.json<br>TC-011144 → TD-TC-011144.step1.auth-only.json, TD-TC-011144.step2.split-tender.json<br>TC-011168 → TD-TC-011168.step1.auth-only.json, TD-TC-011168.step2.cancellation.json<br>TC-011169 → TD-TC-011169.step1.auth-only.json, TD-TC-011169.step2.split-tender.json<br>TC-011188 → TD-TC-011188.step1.auth-only.json, TD-TC-011188.step2.cancellation.json<br>TC-011189 → TD-TC-011189.step1.auth-only.json, TD-TC-011189.step2.split-tender.json<br>TC-011208 → TD-TC-011208.step1.auth-only.json, TD-TC-011208.step2.cancellation.json<br>TC-011209 → TD-TC-011209.step1.auth-only.json, TD-TC-011209.step2.split-tender.json<br>TC-011228 → TD-TC-011228.step1.auth-only.json, TD-TC-011228.step2.cancellation.json<br>TC-011229 → TD-TC-011229.step1.auth-only.json, TD-TC-011229.step2.split-tender.json<br>TC-011248 → TD-TC-011248.step1.auth-only.json, TD-TC-011248.step2.cancellation.json<br>TC-011249 → TD-TC-011249.step1.auth-only.json, TD-TC-011249.step2.split-tender.json<br>TC-011268 → TD-TC-011268.step1.auth-only.json, TD-TC-011268.step2.cancellation.json<br>TC-011269 → TD-TC-011269.step1.auth-only.json, TD-TC-011269.step2.split-tender.json<br>TC-011519 → TD-TC-011519.step1.auth-only.json, TD-TC-011519.step2.cancellation.json<br>TC-011520 → TD-TC-011520.step1.auth-only.json, TD-TC-011520.step2.split-tender.json<br>TC-011531 → TD-TC-011531.step1.auth-only.json, TD-TC-011531.step2.cancellation.json<br>TC-011532 → TD-TC-011532.step1.auth-only.json, TD-TC-011532.step2.split-tender.json<br>TC-011545 → TD-TC-011545.step1.auth-only.json, TD-TC-011545.step2.cancellation.json<br>TC-011546 → TD-TC-011546.step1.auth-only.json, TD-TC-011546.step2.split-tender.json<br>TC-011555 → TD-TC-011555.step1.auth-only.json, TD-TC-011555.step2.cancellation.json<br>TC-011556 → TD-TC-011556.step1.auth-only.json, TD-TC-011556.step2.split-tender.json<br>TC-011565 → TD-TC-011565.step1.auth-only.json, TD-TC-011565.step2.cancellation.json<br>TC-011566 → TD-TC-011566.step1.auth-only.json, TD-TC-011566.step2.split-tender.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Step 1 needs a partial-approval test card (Other points to confirm).**<br><br>Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010782** (BR5_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-010782.step1.purchase.json`, `TD-TC-010782.step2.void.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F` ⚠️<br><br>**Step 3: Conclusion.** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. ⚠️<br><br>**Step 4: Action.** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-010773`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-010773 step1/step2 - a Discover Network Credit test with a valid 6011 Discover PAN; the MasterCard range is a card-industry check of another brand, not an ATL105 rule, and the PAN meets the length rule.<br><br>**Conclusion:** validator wanted MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `4524384c`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010773** (BR5_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-010773.step1.purchase.json`, `TD-TC-010773.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `6011821968912124 (16 digits, Luhn valid, Discover 6011 prefix, Card Type 020)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-010773 step1/step2 - a Discover Network Credit test with a valid 6011 Discover PAN; the MasterCard range is a card-industry check of another brand, not an ATL105 rule, and the PAN meets the length rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-011601`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test case marked 'ready' although its Terminal Identifier is a placeholder.**<br><br>Worklist main C4 (30-11): opened TC-011601 and its TD - the test deliberately sends an over-long Terminal Identifier (objective: one byte over maximum), so there is no placeholder to replace; per precedent C-03 is rejected.<br><br>**Conclusion:** -<br><br>**Recorded review:** `a18b5106`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011601** (BR5_TS22_TC2)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-011601.json`, status `ready`<br><br>**Step 1: What the TC carries.** `test case status`<br><br>**Step 2: What the test data sends / setup.** `ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-011601 and its TD - the test deliberately sends an over-long Terminal Identifier (objective: one byte over maximum), so there is no placeholder to replace; per precedent C-03 is rejected.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-010759`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-010759.json - a valid Discover PAN on a Discover Network Credit test; the MasterCard range check belongs to another brand and is not an ATL105 rule.<br><br>**Conclusion:** validator wanted MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `4aa1d765`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010759** (BR5_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-010759.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `6011732442251890 (16 digits, Luhn valid, Discover 6011 prefix)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-010759.json - a valid Discover PAN on a Discover Network Credit test; the MasterCard range check belongs to another brand and is not an ATL105 rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-013941`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-013941.json - the test's objective is omission of Segment 100, so no 'different terminal' is involved; per precedent C-07 is rejected.<br><br>**Conclusion:** -<br><br>**Recorded review:** `2a07256b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013941** (BR5_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013941.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-013941.json - the test's objective is omission of Segment 100, so no 'different terminal' is involved; per precedent C-07 is rejected.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-011020`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Same request as another test case (difference only on the device / response side).**<br><br>Worklist main C11 (30-11): opened TD-TC-011019/011020.json and sidecars - cvv2 = mismatch vs cvv2 = true differ in the declared awaited Table 004 value, so the requests will differ once the client supplies the card code.<br><br>**Conclusion:** -<br><br>**Recorded review:** `3480f4af`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011020** (BR5_TS7_TC15)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved"*<br>**Goal:** Decision table: Purchase/Capture with cvv2 = true<br>**File:** `TD-TC-011020.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-011020.json vs TD-TC-011019.json`<br><br>**Step 2: What the test data sends / setup.** `same request incl. Table 004 782; sidecars declare Table 004 as awaiting_client_value (true CVV2 vs a code that differs)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-011019/011020.json and sidecars - cvv2 = mismatch vs cvv2 = true differ in the declared awaited Table 004 value, so the requests will differ once the client supplies the card code.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-010798`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main E2 (30-11): opened TD-TC-010798.json - the kept FIELD_2 finding applies a MasterCard range to a Discover card; the format-valid stand-in meets the ATL105 length rule.<br><br>**Conclusion:** validator wanted MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `133644c8`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-010798** (BR5_TS1_TC42)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-010798.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `6011662411517890 (16 digits, Luhn valid, Discover)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E2 (30-11): opened TD-TC-010798.json - the kept FIELD_2 finding applies a MasterCard range to a Discover card; the format-valid stand-in meets the ATL105 length rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted MasterCard range 51-55 / 2221-2720

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-011291`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main E4 (30-11): opened TD-TC-011291.json and sidecar - the kept FIELD_2 finding applies a MasterCard range to a valid Discover stand-in PAN; not an ATL105 rule.<br><br>**Conclusion:** validator wanted MasterCard range 51-55 / 2221-2720<br><br>**Recorded review:** `2c0f23b6`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/discover_network_credit/Discover_Network_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-011291** (BR5_TS19_TC15)<br>**Name:** *"BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Addre ss & 5-digit ZIP match) → issuer_decides"*<br>**Goal:** Issuer outcome: Mail/Phone Authorization Only sending avs = true, issuer returns AVS or NVS or Both Information A (Addre ss & 5-digit ZIP match)<br>**File:** `TD-TC-011291.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → AccountNumber`<br><br>**Step 2: What the test data sends / setup.** `6011603841878445 (16 digits, Luhn valid, Discover)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E4 (30-11): opened TD-TC-011291.json and sidecar - the kept FIELD_2 finding applies a MasterCard range to a valid Discover stand-in PAN; not an ATL105 rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted MasterCard range 51-55 / 2221-2720

</td>
</tr>
</tbody>
</table>
