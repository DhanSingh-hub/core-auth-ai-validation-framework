# Run Set 30-11-2026: Defect Sheet (Accel Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/accel_debit/test_cases/test_cases.jsonl>) (446 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/accel_debit/test_data>) (766 files)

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

**Main:** `atl105-full-generated-d15b96531f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `accel_debit:main:20261130-221621-8c483e` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 445 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Accel_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md>) · easy-read: [Accel_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md>)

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

9-11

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

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `accel_debit@20261130-221621-8c483e`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**18 TCs** (Main)<br>TC-019743 → TD-TC-019743.step1.auth-only.json, TD-TC-019743.step2.completion.json, TD-TC-019743.step3.totals.json<br>TC-019744 → TD-TC-019744.step1.auth-only.json, TD-TC-019744.step2.totals.json<br>TC-019764 → TD-TC-019764.step1.auth-only.json, TD-TC-019764.step2.completion.json, TD-TC-019764.step3.totals.json<br>TC-019765 → TD-TC-019765.step1.auth-only.json, TD-TC-019765.step2.totals.json<br>TC-019782 → TD-TC-019782.step1.auth-only.json, TD-TC-019782.step2.completion.json, TD-TC-019782.step3.totals.json<br>TC-019783 → TD-TC-019783.step1.auth-only.json, TD-TC-019783.step2.totals.json<br>TC-019799 → TD-TC-019799.step1.auth-only.json, TD-TC-019799.step2.completion.json, TD-TC-019799.step3.totals.json<br>TC-019800 → TD-TC-019800.step1.auth-only.json, TD-TC-019800.step2.totals.json<br>TC-019816 → TD-TC-019816.step1.auth-only.json, TD-TC-019816.step2.completion.json, TD-TC-019816.step3.totals.json<br>TC-019817 → TD-TC-019817.step1.auth-only.json, TD-TC-019817.step2.totals.json<br>TC-019833 → TD-TC-019833.step1.auth-only.json, TD-TC-019833.step2.completion.json, TD-TC-019833.step3.totals.json<br>TC-019834 → TD-TC-019834.step1.auth-only.json, TD-TC-019834.step2.totals.json<br>TC-019843 → TD-TC-019843.step1.return.json, TD-TC-019843.step2.void-return.json, TD-TC-019843.step3.totals.json<br>TC-019853 → TD-TC-019853.step1.return.json, TD-TC-019853.step2.void-return.json, TD-TC-019853.step3.totals.json<br>TC-019862 → TD-TC-019862.step1.return.json, TD-TC-019862.step2.void-return.json, TD-TC-019862.step3.totals.json<br>TC-019870 → TD-TC-019870.step1.return.json, TD-TC-019870.step2.void-return.json, TD-TC-019870.step3.totals.json<br>TC-019878 → TD-TC-019878.step1.return.json, TD-TC-019878.step2.void-return.json, TD-TC-019878.step3.totals.json<br>TC-019886 → TD-TC-019886.step1.return.json, TD-TC-019886.step2.void-return.json, TD-TC-019886.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019743** (BR19_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-019743.step1.auth-only.json`, `TD-TC-019743.step2.completion.json`, `TD-TC-019743.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-019743.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5565398738566342`**<br>• **Card Discretionary Block Data** = **`31112017047422154710`**<br>• **Encrypted PIN Block Data** = **`C39E803B067CAD91535384CE45689114E4C0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`197431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019743.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5565398738566342`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`197431`**<br>• **Approval Number** = **`CBUWWI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-019743.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`JUI3GI1G`**<br>• **Software Version** = **`5R4KCTB3`**<br>• **Firmware Version** = **`MSTLSHAT`**<br>• **Sequence Number** = **`197432`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-019743.step3.totals.json line 5](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019743.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**126 TCs** (Main)<br>TC-019485 → TD-TC-019485.step1.purchase.json, TD-TC-019485.step2.reversal.json<br>TC-019486 → TD-TC-019486.step1.purchase.json, TD-TC-019486.step2.timeout-reversal.json<br>TC-019487 → TD-TC-019487.step1.purchase.json, TD-TC-019487.step2.timeout-reversal.json<br>TC-019488 → TD-TC-019488.step1.purchase.json, TD-TC-019488.step2.timeout-reversal.json<br>TC-019493 → TD-TC-019493.step1.purchase.json, TD-TC-019493.step2.timeout-reversal.json, TD-TC-019493.step3.timeout-reversal.json<br>TC-019494 → TD-TC-019494.step1.purchase.json, TD-TC-019494.step2.timeout-reversal.json<br>TC-019510 → TD-TC-019510.json<br>TC-019527 → TD-TC-019527.step1.purchase.json, TD-TC-019527.step2.reversal.json<br>TC-019528 → TD-TC-019528.step1.purchase.json, TD-TC-019528.step2.reversal.json<br>TC-019529 → TD-TC-019529.step1.purchase.json, TD-TC-019529.step2.timeout-reversal.json<br>TC-019530 → TD-TC-019530.step1.purchase.json, TD-TC-019530.step2.timeout-reversal.json<br>TC-019531 → TD-TC-019531.step1.purchase.json, TD-TC-019531.step2.timeout-reversal.json<br>TC-019537 → TD-TC-019537.step1.purchase.json, TD-TC-019537.step2.timeout-reversal.json, TD-TC-019537.step3.timeout-reversal.json<br>TC-019538 → TD-TC-019538.step1.purchase.json, TD-TC-019538.step2.timeout-reversal.json<br>TC-019564 → TD-TC-019564.step1.purchase.json, TD-TC-019564.step2.reversal.json<br>TC-019565 → TD-TC-019565.step1.purchase.json, TD-TC-019565.step2.reversal.json<br>TC-019566 → TD-TC-019566.step1.purchase.json, TD-TC-019566.step2.timeout-reversal.json<br>TC-019567 → TD-TC-019567.step1.purchase.json, TD-TC-019567.step2.timeout-reversal.json<br>TC-019568 → TD-TC-019568.step1.purchase.json, TD-TC-019568.step2.timeout-reversal.json<br>TC-019573 → TD-TC-019573.step1.purchase.json, TD-TC-019573.step2.timeout-reversal.json, TD-TC-019573.step3.timeout-reversal.json<br>TC-019574 → TD-TC-019574.step1.purchase.json, TD-TC-019574.step2.timeout-reversal.json<br>TC-019599 → TD-TC-019599.step1.purchase.json, TD-TC-019599.step2.reversal.json<br>TC-019600 → TD-TC-019600.step1.purchase.json, TD-TC-019600.step2.reversal.json<br>TC-019601 → TD-TC-019601.step1.purchase.json, TD-TC-019601.step2.timeout-reversal.json<br>TC-019602 → TD-TC-019602.step1.purchase.json, TD-TC-019602.step2.timeout-reversal.json<br>TC-019603 → TD-TC-019603.step1.purchase.json, TD-TC-019603.step2.timeout-reversal.json<br>TC-019608 → TD-TC-019608.step1.purchase.json, TD-TC-019608.step2.timeout-reversal.json, TD-TC-019608.step3.timeout-reversal.json<br>TC-019609 → TD-TC-019609.step1.purchase.json, TD-TC-019609.step2.timeout-reversal.json<br>TC-019634 → TD-TC-019634.step1.purchase.json, TD-TC-019634.step2.reversal.json<br>TC-019635 → TD-TC-019635.step1.purchase.json, TD-TC-019635.step2.reversal.json<br>TC-019636 → TD-TC-019636.step1.purchase.json, TD-TC-019636.step2.timeout-reversal.json<br>TC-019637 → TD-TC-019637.step1.purchase.json, TD-TC-019637.step2.timeout-reversal.json<br>TC-019638 → TD-TC-019638.step1.purchase.json, TD-TC-019638.step2.timeout-reversal.json<br>TC-019643 → TD-TC-019643.step1.purchase.json, TD-TC-019643.step2.timeout-reversal.json, TD-TC-019643.step3.timeout-reversal.json<br>TC-019644 → TD-TC-019644.step1.purchase.json, TD-TC-019644.step2.timeout-reversal.json<br>TC-019669 → TD-TC-019669.step1.purchase.json, TD-TC-019669.step2.reversal.json<br>TC-019670 → TD-TC-019670.step1.purchase.json, TD-TC-019670.step2.reversal.json<br>TC-019671 → TD-TC-019671.step1.purchase.json, TD-TC-019671.step2.timeout-reversal.json<br>TC-019672 → TD-TC-019672.step1.purchase.json, TD-TC-019672.step2.timeout-reversal.json<br>TC-019673 → TD-TC-019673.step1.purchase.json, TD-TC-019673.step2.timeout-reversal.json<br>TC-019678 → TD-TC-019678.step1.purchase.json, TD-TC-019678.step2.timeout-reversal.json, TD-TC-019678.step3.timeout-reversal.json<br>TC-019679 → TD-TC-019679.step1.purchase.json, TD-TC-019679.step2.timeout-reversal.json<br>TC-019705 → TD-TC-019705.step1.purchase.json, TD-TC-019705.step2.reversal.json<br>TC-019706 → TD-TC-019706.step1.purchase.json, TD-TC-019706.step2.reversal.json<br>TC-019707 → TD-TC-019707.step1.purchase.json, TD-TC-019707.step2.timeout-reversal.json<br>TC-019708 → TD-TC-019708.step1.purchase.json, TD-TC-019708.step2.timeout-reversal.json<br>TC-019709 → TD-TC-019709.step1.purchase.json, TD-TC-019709.step2.timeout-reversal.json<br>TC-019714 → TD-TC-019714.step1.purchase.json, TD-TC-019714.step2.timeout-reversal.json, TD-TC-019714.step3.timeout-reversal.json<br>TC-019715 → TD-TC-019715.step1.purchase.json, TD-TC-019715.step2.timeout-reversal.json<br>TC-019729 → TD-TC-019729.step1.auth-only.json, TD-TC-019729.step2.cancellation.json<br>TC-019730 → TD-TC-019730.step1.auth-only.json, TD-TC-019730.step2.cancellation.json<br>TC-019731 → TD-TC-019731.step1.auth-only.json, TD-TC-019731.step2.completion.json<br>TC-019732 → TD-TC-019732.step1.auth-only.json, TD-TC-019732.step2.completion.json<br>TC-019741 → TD-TC-019741.step1.auth-only.json, TD-TC-019741.step2.cancellation.json, TD-TC-019741.step3.cancellation.json<br>TC-019746 → TD-TC-019746.step1.auth-only.json, TD-TC-019746.step2.completion.json<br>TC-019748 → TD-TC-019748.json<br>TC-019750 → TD-TC-019750.step1.auth-only.json, TD-TC-019750.step2.cancellation.json<br>TC-019751 → TD-TC-019751.step1.auth-only.json, TD-TC-019751.step2.cancellation.json<br>TC-019752 → TD-TC-019752.step1.auth-only.json, TD-TC-019752.step2.completion.json<br>TC-019753 → TD-TC-019753.step1.auth-only.json, TD-TC-019753.step2.completion.json<br>TC-019762 → TD-TC-019762.step1.auth-only.json, TD-TC-019762.step2.cancellation.json, TD-TC-019762.step3.cancellation.json<br>TC-019767 → TD-TC-019767.step1.auth-only.json, TD-TC-019767.step2.completion.json<br>TC-019770 → TD-TC-019770.step1.auth-only.json, TD-TC-019770.step2.cancellation.json<br>TC-019771 → TD-TC-019771.step1.auth-only.json, TD-TC-019771.step2.cancellation.json<br>TC-019772 → TD-TC-019772.step1.auth-only.json, TD-TC-019772.step2.completion.json<br>TC-019773 → TD-TC-019773.step1.auth-only.json, TD-TC-019773.step2.completion.json<br>TC-019780 → TD-TC-019780.step1.auth-only.json, TD-TC-019780.step2.cancellation.json, TD-TC-019780.step3.cancellation.json<br>TC-019784 → TD-TC-019784.step1.auth-only.json, TD-TC-019784.step2.completion.json<br>TC-019787 → TD-TC-019787.step1.auth-only.json, TD-TC-019787.step2.cancellation.json<br>TC-019788 → TD-TC-019788.step1.auth-only.json, TD-TC-019788.step2.cancellation.json<br>TC-019789 → TD-TC-019789.step1.auth-only.json, TD-TC-019789.step2.completion.json<br>TC-019790 → TD-TC-019790.step1.auth-only.json, TD-TC-019790.step2.completion.json<br>TC-019797 → TD-TC-019797.step1.auth-only.json, TD-TC-019797.step2.cancellation.json, TD-TC-019797.step3.cancellation.json<br>TC-019801 → TD-TC-019801.step1.auth-only.json, TD-TC-019801.step2.completion.json<br>TC-019804 → TD-TC-019804.step1.auth-only.json, TD-TC-019804.step2.cancellation.json<br>TC-019805 → TD-TC-019805.step1.auth-only.json, TD-TC-019805.step2.cancellation.json<br>TC-019806 → TD-TC-019806.step1.auth-only.json, TD-TC-019806.step2.completion.json<br>TC-019807 → TD-TC-019807.step1.auth-only.json, TD-TC-019807.step2.completion.json<br>TC-019814 → TD-TC-019814.step1.auth-only.json, TD-TC-019814.step2.cancellation.json, TD-TC-019814.step3.cancellation.json<br>TC-019818 → TD-TC-019818.step1.auth-only.json, TD-TC-019818.step2.completion.json<br>TC-019821 → TD-TC-019821.step1.auth-only.json, TD-TC-019821.step2.cancellation.json<br>TC-019822 → TD-TC-019822.step1.auth-only.json, TD-TC-019822.step2.cancellation.json<br>TC-019823 → TD-TC-019823.step1.auth-only.json, TD-TC-019823.step2.completion.json<br>TC-019824 → TD-TC-019824.step1.auth-only.json, TD-TC-019824.step2.completion.json<br>TC-019831 → TD-TC-019831.step1.auth-only.json, TD-TC-019831.step2.cancellation.json, TD-TC-019831.step3.cancellation.json<br>TC-019835 → TD-TC-019835.step1.auth-only.json, TD-TC-019835.step2.completion.json<br>TC-019839 → TD-TC-019839.step1.return.json, TD-TC-019839.step2.void-return.json<br>TC-019840 → TD-TC-019840.step1.return.json, TD-TC-019840.step2.void-return.json<br>TC-019842 → TD-TC-019842.step1.return.json, TD-TC-019842.step2.void-return.json, TD-TC-019842.step3.void-return.json<br>TC-019847 → TD-TC-019847.json<br>TC-019849 → TD-TC-019849.step1.return.json, TD-TC-019849.step2.void-return.json<br>TC-019850 → TD-TC-019850.step1.return.json, TD-TC-019850.step2.void-return.json<br>TC-019852 → TD-TC-019852.step1.return.json, TD-TC-019852.step2.void-return.json, TD-TC-019852.step3.void-return.json<br>TC-019858 → TD-TC-019858.step1.return.json, TD-TC-019858.step2.void-return.json<br>TC-019859 → TD-TC-019859.step1.return.json, TD-TC-019859.step2.void-return.json<br>TC-019861 → TD-TC-019861.step1.return.json, TD-TC-019861.step2.void-return.json, TD-TC-019861.step3.void-return.json<br>TC-019866 → TD-TC-019866.step1.return.json, TD-TC-019866.step2.void-return.json<br>TC-019867 → TD-TC-019867.step1.return.json, TD-TC-019867.step2.void-return.json<br>TC-019869 → TD-TC-019869.step1.return.json, TD-TC-019869.step2.void-return.json, TD-TC-019869.step3.void-return.json<br>TC-019874 → TD-TC-019874.step1.return.json, TD-TC-019874.step2.void-return.json<br>TC-019875 → TD-TC-019875.step1.return.json, TD-TC-019875.step2.void-return.json<br>TC-019877 → TD-TC-019877.step1.return.json, TD-TC-019877.step2.void-return.json, TD-TC-019877.step3.void-return.json<br>TC-019882 → TD-TC-019882.step1.return.json, TD-TC-019882.step2.void-return.json<br>TC-019883 → TD-TC-019883.step1.return.json, TD-TC-019883.step2.void-return.json<br>TC-019885 → TD-TC-019885.step1.return.json, TD-TC-019885.step2.void-return.json, TD-TC-019885.step3.void-return.json<br>TC-019893 → TD-TC-019893.json<br>TC-019923 → TD-TC-019923.step1.purchase.json, TD-TC-019923.step2.reversal.json, TD-TC-019923.step3.reversal.json<br>TC-019926 → TD-TC-019926.step1.purchase.json, TD-TC-019926.step2.reversal.json, TD-TC-019926.step3.reversal.json<br>TC-019929 → TD-TC-019929.step1.purchase.json, TD-TC-019929.step2.reversal.json, TD-TC-019929.step3.reversal.json<br>TC-019931 → TD-TC-019931.step1.purchase.json, TD-TC-019931.step2.reversal.json, TD-TC-019931.step3.reversal.json<br>TC-019933 → TD-TC-019933.step1.purchase.json, TD-TC-019933.step2.reversal.json, TD-TC-019933.step3.reversal.json<br>TC-019935 → TD-TC-019935.step1.purchase.json, TD-TC-019935.step2.reversal.json, TD-TC-019935.step3.reversal.json<br>TC-019960 → TD-TC-019960.json<br>TC-019961 → TD-TC-019961.json<br>TC-019962 → TD-TC-019962.json<br>TC-019963 → TD-TC-019963.json<br>TC-019964 → TD-TC-019964.json<br>TC-019965 → TD-TC-019965.json<br>TC-019966 → TD-TC-019966.json<br>TC-019968 → TD-TC-019968.json<br>TC-019969 → TD-TC-019969.json<br>TC-019970 → TD-TC-019970.json<br>TC-019971 → TD-TC-019971.json<br>TC-019972 → TD-TC-019972.json<br>TC-019973 → TD-TC-019973.json<br>TC-019974 → TD-TC-019974.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-019484.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019485** (BR19_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-019485.step1.purchase.json`, `TD-TC-019485.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-019485.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5568511951015220`**<br>• **Card Discretionary Block Data** = **`29052018293364298110`**<br>• **Encrypted PIN Block Data** = **`86FF41A00FA0E38D1FACF642CE996E49A80E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194851`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019485.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5568511951015220`**<br>• **Card Discretionary Block Data** = **`2905`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194851`**<br>• **Approval Number** = **`9SBGQL`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-019485.step1.purchase.json line 10](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019485.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**14 TCs** (Main)<br>TC-019669 → TD-TC-019669.step1.purchase.json, TD-TC-019669.step2.reversal.json<br>TC-019670 → TD-TC-019670.step1.purchase.json, TD-TC-019670.step2.reversal.json<br>TC-019671 → TD-TC-019671.step1.purchase.json, TD-TC-019671.step2.timeout-reversal.json<br>TC-019672 → TD-TC-019672.step1.purchase.json, TD-TC-019672.step2.timeout-reversal.json<br>TC-019673 → TD-TC-019673.step1.purchase.json, TD-TC-019673.step2.timeout-reversal.json<br>TC-019678 → TD-TC-019678.step1.purchase.json, TD-TC-019678.step2.timeout-reversal.json, TD-TC-019678.step3.timeout-reversal.json<br>TC-019679 → TD-TC-019679.step1.purchase.json, TD-TC-019679.step2.timeout-reversal.json<br>TC-019748 → TD-TC-019748.json<br>TC-019847 → TD-TC-019847.json<br>TC-019893 → TD-TC-019893.json<br>TC-019960 → TD-TC-019960.json<br>TC-019962 → TD-TC-019962.json<br>TC-019964 → TD-TC-019964.json<br>TC-019968 → TD-TC-019968.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019669** (BR19_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019669.step1.purchase.json`, `TD-TC-019669.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-019669.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560861284583305`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Encrypted PIN Block Data** = **`6056CE3198B8FB9D660A0060AD8E1FA9D934`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`196691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-019669.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560861284583305`**<br>• **Card Discretionary Block Data** = **`2709`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`AC67RV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-019669.step1.purchase.json line 27](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019669.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-019960 → TD-TC-019960.json<br>TC-019962 → TD-TC-019962.json<br>TC-019964 → TD-TC-019964.json<br>TC-019968 → TD-TC-019968.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019960** (BR19_TS6_TC1)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined"*<br>**Goal:** Required field Sequence Number omitted<br>**File:** `TD-TC-019960.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `102`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567639976749159`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Encrypted PIN Block Data** = **`055A215A8687961B233866418F66DC193BBF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-019960.json line 27](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019960.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-019962 → TD-TC-019962.json<br>TC-019963 → TD-TC-019963.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The card data is empty (Account Number and Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "For a card whose number has been manually entered, the expiration date is in MMYY format" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 12 Card Discretionary Block Data (Chapter 13): "Note: For all authorizations, merchants must send a value even for expired cards." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019962** (BR19_TS6_TC2)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined"*<br>**Goal:** Required field Account Number omitted<br>**File:** `TD-TC-019962.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Encrypted PIN Block Data** = **`6F34D067CBD1E40783B208D54E0B632241DD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-019962.json line 14](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019962.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber, CardDiscretionaryBlockData` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**317 TCs** (Main)<br>TC-019469 → TD-TC-019469.json<br>TC-019470 → TD-TC-019470.json<br>TC-019471 → TD-TC-019471.json<br>TC-019472 → TD-TC-019472.json<br>TC-019473 → TD-TC-019473.json<br>TC-019474 → TD-TC-019474.json<br>TC-019475 → TD-TC-019475.json<br>TC-019476 → TD-TC-019476.json<br>TC-019477 → TD-TC-019477.json<br>TC-019478 → TD-TC-019478.json<br>TC-019479 → TD-TC-019479.json<br>TC-019480 → TD-TC-019480.json<br>TC-019481 → TD-TC-019481.json<br>TC-019482 → TD-TC-019482.json<br>TC-019483 → TD-TC-019483.json<br>TC-019489 → TD-TC-019489.json<br>TC-019490 → TD-TC-019490.json<br>TC-019491 → TD-TC-019491.step1.purchase.json, TD-TC-019491.step2.reversal.json<br>TC-019492 → TD-TC-019492.step1.purchase.json, TD-TC-019492.step2.timeout-reversal.json<br>TC-019495 → TD-TC-019495.step1.purchase.json, TD-TC-019495.step2.timeout-reversal.json<br>TC-019496 → TD-TC-019496.step1.purchase.json, TD-TC-019496.step2.timeout-reversal.json<br>TC-019497 → TD-TC-019497.step1.purchase.json, TD-TC-019497.step2.timeout-reversal.json, TD-TC-019497.step3.timeout-reversal.json, TD-TC-019497.step4.timeout-reversal.json<br>TC-019498 → TD-TC-019498.step1.purchase.json, TD-TC-019498.step2.reversal.json, TD-TC-019498.step3.totals.json<br>TC-019499 → TD-TC-019499.step1.purchase.json, TD-TC-019499.step2.totals.json<br>TC-019500 → TD-TC-019500.json<br>TC-019501 → TD-TC-019501.json<br>TC-019502 → TD-TC-019502.json<br>TC-019503 → TD-TC-019503.json<br>TC-019504 → TD-TC-019504.json<br>TC-019505 → TD-TC-019505.json<br>TC-019507 → TD-TC-019507.json<br>TC-019508 → TD-TC-019508.json<br>TC-019509 → TD-TC-019509.json<br>TC-019511 → TD-TC-019511.json<br>TC-019512 → TD-TC-019512.json<br>TC-019513 → TD-TC-019513.json<br>TC-019514 → TD-TC-019514.json<br>TC-019515 → TD-TC-019515.json<br>TC-019516 → TD-TC-019516.json<br>TC-019517 → TD-TC-019517.json<br>TC-019518 → TD-TC-019518.json<br>TC-019519 → TD-TC-019519.json<br>TC-019520 → TD-TC-019520.json<br>TC-019521 → TD-TC-019521.json<br>TC-019522 → TD-TC-019522.json<br>TC-019523 → TD-TC-019523.json<br>TC-019524 → TD-TC-019524.json<br>TC-019525 → TD-TC-019525.json<br>TC-019526 → TD-TC-019526.json<br>TC-019532 → TD-TC-019532.json<br>TC-019533 → TD-TC-019533.json<br>TC-019534 → TD-TC-019534.json<br>TC-019535 → TD-TC-019535.step1.purchase.json, TD-TC-019535.step2.reversal.json<br>TC-019536 → TD-TC-019536.step1.purchase.json, TD-TC-019536.step2.timeout-reversal.json<br>TC-019539 → TD-TC-019539.step1.purchase.json, TD-TC-019539.step2.timeout-reversal.json<br>TC-019540 → TD-TC-019540.step1.purchase.json, TD-TC-019540.step2.timeout-reversal.json<br>TC-019541 → TD-TC-019541.step1.purchase.json, TD-TC-019541.step2.timeout-reversal.json, TD-TC-019541.step3.timeout-reversal.json, TD-TC-019541.step4.timeout-reversal.json<br>TC-019542 → TD-TC-019542.step1.purchase.json, TD-TC-019542.step2.reversal.json, TD-TC-019542.step3.totals.json<br>TC-019543 → TD-TC-019543.step1.purchase.json, TD-TC-019543.step2.totals.json<br>TC-019544 → TD-TC-019544.json<br>TC-019545 → TD-TC-019545.json<br>TC-019546 → TD-TC-019546.json<br>TC-019547 → TD-TC-019547.json<br>TC-019549 → TD-TC-019549.json<br>TC-019550 → TD-TC-019550.json<br>TC-019552 → TD-TC-019552.json<br>TC-019553 → TD-TC-019553.json<br>TC-019554 → TD-TC-019554.json<br>TC-019555 → TD-TC-019555.json<br>TC-019556 → TD-TC-019556.json<br>TC-019558 → TD-TC-019558.json<br>TC-019559 → TD-TC-019559.json<br>TC-019560 → TD-TC-019560.json<br>TC-019561 → TD-TC-019561.json<br>TC-019569 → TD-TC-019569.json<br>TC-019570 → TD-TC-019570.json<br>TC-019571 → TD-TC-019571.step1.purchase.json, TD-TC-019571.step2.reversal.json<br>TC-019572 → TD-TC-019572.step1.purchase.json, TD-TC-019572.step2.timeout-reversal.json<br>TC-019575 → TD-TC-019575.step1.purchase.json, TD-TC-019575.step2.timeout-reversal.json<br>TC-019576 → TD-TC-019576.step1.purchase.json, TD-TC-019576.step2.timeout-reversal.json<br>TC-019577 → TD-TC-019577.step1.purchase.json, TD-TC-019577.step2.timeout-reversal.json, TD-TC-019577.step3.timeout-reversal.json, TD-TC-019577.step4.timeout-reversal.json<br>TC-019578 → TD-TC-019578.step1.purchase.json, TD-TC-019578.step2.reversal.json, TD-TC-019578.step3.totals.json<br>TC-019579 → TD-TC-019579.step1.purchase.json, TD-TC-019579.step2.totals.json<br>TC-019581 → TD-TC-019581.json<br>TC-019582 → TD-TC-019582.json<br>TC-019585 → TD-TC-019585.json<br>TC-019587 → TD-TC-019587.json<br>TC-019588 → TD-TC-019588.json<br>TC-019589 → TD-TC-019589.json<br>TC-019590 → TD-TC-019590.json<br>TC-019591 → TD-TC-019591.json<br>TC-019593 → TD-TC-019593.json<br>TC-019594 → TD-TC-019594.json<br>TC-019595 → TD-TC-019595.json<br>TC-019596 → TD-TC-019596.json<br>TC-019604 → TD-TC-019604.json<br>TC-019605 → TD-TC-019605.json<br>TC-019606 → TD-TC-019606.step1.purchase.json, TD-TC-019606.step2.reversal.json<br>TC-019607 → TD-TC-019607.step1.purchase.json, TD-TC-019607.step2.timeout-reversal.json<br>TC-019610 → TD-TC-019610.step1.purchase.json, TD-TC-019610.step2.timeout-reversal.json<br>TC-019611 → TD-TC-019611.step1.purchase.json, TD-TC-019611.step2.timeout-reversal.json<br>TC-019612 → TD-TC-019612.step1.purchase.json, TD-TC-019612.step2.timeout-reversal.json, TD-TC-019612.step3.timeout-reversal.json, TD-TC-019612.step4.timeout-reversal.json<br>TC-019613 → TD-TC-019613.step1.purchase.json, TD-TC-019613.step2.reversal.json, TD-TC-019613.step3.totals.json<br>TC-019614 → TD-TC-019614.step1.purchase.json, TD-TC-019614.step2.totals.json<br>TC-019616 → TD-TC-019616.json<br>TC-019617 → TD-TC-019617.json<br>TC-019620 → TD-TC-019620.json<br>TC-019622 → TD-TC-019622.json<br>TC-019623 → TD-TC-019623.json<br>TC-019624 → TD-TC-019624.json<br>TC-019625 → TD-TC-019625.json<br>TC-019626 → TD-TC-019626.json<br>TC-019628 → TD-TC-019628.json<br>TC-019629 → TD-TC-019629.json<br>TC-019630 → TD-TC-019630.json<br>TC-019631 → TD-TC-019631.json<br>TC-019639 → TD-TC-019639.json<br>TC-019640 → TD-TC-019640.json<br>TC-019641 → TD-TC-019641.step1.purchase.json, TD-TC-019641.step2.reversal.json<br>TC-019642 → TD-TC-019642.step1.purchase.json, TD-TC-019642.step2.timeout-reversal.json<br>TC-019645 → TD-TC-019645.step1.purchase.json, TD-TC-019645.step2.timeout-reversal.json<br>TC-019646 → TD-TC-019646.step1.purchase.json, TD-TC-019646.step2.timeout-reversal.json<br>TC-019647 → TD-TC-019647.step1.purchase.json, TD-TC-019647.step2.timeout-reversal.json, TD-TC-019647.step3.timeout-reversal.json, TD-TC-019647.step4.timeout-reversal.json<br>TC-019648 → TD-TC-019648.step1.purchase.json, TD-TC-019648.step2.reversal.json, TD-TC-019648.step3.totals.json<br>TC-019649 → TD-TC-019649.step1.purchase.json, TD-TC-019649.step2.totals.json<br>TC-019651 → TD-TC-019651.json<br>TC-019652 → TD-TC-019652.json<br>TC-019655 → TD-TC-019655.json<br>TC-019657 → TD-TC-019657.json<br>TC-019658 → TD-TC-019658.json<br>TC-019659 → TD-TC-019659.json<br>TC-019660 → TD-TC-019660.json<br>TC-019661 → TD-TC-019661.json<br>TC-019663 → TD-TC-019663.json<br>TC-019664 → TD-TC-019664.json<br>TC-019665 → TD-TC-019665.json<br>TC-019666 → TD-TC-019666.json<br>TC-019674 → TD-TC-019674.json<br>TC-019675 → TD-TC-019675.json<br>TC-019676 → TD-TC-019676.step1.purchase.json, TD-TC-019676.step2.reversal.json<br>TC-019677 → TD-TC-019677.step1.purchase.json, TD-TC-019677.step2.timeout-reversal.json<br>TC-019680 → TD-TC-019680.step1.purchase.json, TD-TC-019680.step2.timeout-reversal.json<br>TC-019681 → TD-TC-019681.step1.purchase.json, TD-TC-019681.step2.timeout-reversal.json<br>TC-019682 → TD-TC-019682.step1.purchase.json, TD-TC-019682.step2.timeout-reversal.json, TD-TC-019682.step3.timeout-reversal.json, TD-TC-019682.step4.timeout-reversal.json<br>TC-019683 → TD-TC-019683.step1.purchase.json, TD-TC-019683.step2.reversal.json, TD-TC-019683.step3.totals.json<br>TC-019684 → TD-TC-019684.step1.purchase.json, TD-TC-019684.step2.totals.json<br>TC-019685 → TD-TC-019685.json<br>TC-019686 → TD-TC-019686.json<br>TC-019690 → TD-TC-019690.json<br>TC-019691 → TD-TC-019691.json<br>TC-019693 → TD-TC-019693.json<br>TC-019694 → TD-TC-019694.json<br>TC-019695 → TD-TC-019695.json<br>TC-019696 → TD-TC-019696.json<br>TC-019697 → TD-TC-019697.json<br>TC-019699 → TD-TC-019699.json<br>TC-019700 → TD-TC-019700.json<br>TC-019701 → TD-TC-019701.json<br>TC-019702 → TD-TC-019702.json<br>TC-019710 → TD-TC-019710.json<br>TC-019711 → TD-TC-019711.json<br>TC-019712 → TD-TC-019712.step1.purchase.json, TD-TC-019712.step2.reversal.json<br>TC-019713 → TD-TC-019713.step1.purchase.json, TD-TC-019713.step2.timeout-reversal.json<br>TC-019716 → TD-TC-019716.step1.purchase.json, TD-TC-019716.step2.timeout-reversal.json<br>TC-019717 → TD-TC-019717.step1.purchase.json, TD-TC-019717.step2.timeout-reversal.json<br>TC-019718 → TD-TC-019718.step1.purchase.json, TD-TC-019718.step2.timeout-reversal.json, TD-TC-019718.step3.timeout-reversal.json, TD-TC-019718.step4.timeout-reversal.json<br>TC-019719 → TD-TC-019719.step1.purchase.json, TD-TC-019719.step2.reversal.json, TD-TC-019719.step3.totals.json<br>TC-019720 → TD-TC-019720.step1.purchase.json, TD-TC-019720.step2.totals.json<br>TC-019722 → TD-TC-019722.json<br>TC-019723 → TD-TC-019723.json<br>TC-019726 → TD-TC-019726.step1.auth-only.json, TD-TC-019726.step2.cancellation.json<br>TC-019727 → TD-TC-019727.step1.auth-only.json, TD-TC-019727.step2.completion.json<br>TC-019728 → TD-TC-019728.json<br>TC-019733 → TD-TC-019733.step1.auth-only.json, TD-TC-019733.step2.cancellation.json<br>TC-019734 → TD-TC-019734.step1.auth-only.json, TD-TC-019734.step2.completion.json<br>TC-019735 → TD-TC-019735.step1.auth-only.json, TD-TC-019735.step2.completion.json, TD-TC-019735.step3.reversal.json<br>TC-019736 → TD-TC-019736.step1.auth-only.json, TD-TC-019736.step2.completion.json, TD-TC-019736.step3.timeout-reversal.json<br>TC-019737 → TD-TC-019737.step1.auth-only.json, TD-TC-019737.step2.completion.json<br>TC-019738 → TD-TC-019738.step1.auth-only.json, TD-TC-019738.step2.completion.json<br>TC-019739 → TD-TC-019739.step1.auth-only.json, TD-TC-019739.step2.completion.json<br>TC-019740 → TD-TC-019740.step1.auth-only.json, TD-TC-019740.step2.completion.json<br>TC-019742 → TD-TC-019742.step1.auth-only.json, TD-TC-019742.step2.cancellation.json, TD-TC-019742.step3.totals.json<br>TC-019743 → TD-TC-019743.step1.auth-only.json, TD-TC-019743.step2.completion.json, TD-TC-019743.step3.totals.json<br>TC-019744 → TD-TC-019744.step1.auth-only.json, TD-TC-019744.step2.totals.json<br>TC-019745 → TD-TC-019745.json<br>TC-019749 → TD-TC-019749.json<br>TC-019754 → TD-TC-019754.step1.auth-only.json, TD-TC-019754.step2.cancellation.json<br>TC-019755 → TD-TC-019755.step1.auth-only.json, TD-TC-019755.step2.completion.json<br>TC-019756 → TD-TC-019756.step1.auth-only.json, TD-TC-019756.step2.completion.json, TD-TC-019756.step3.reversal.json<br>TC-019757 → TD-TC-019757.step1.auth-only.json, TD-TC-019757.step2.completion.json, TD-TC-019757.step3.timeout-reversal.json<br>TC-019758 → TD-TC-019758.step1.auth-only.json, TD-TC-019758.step2.completion.json<br>TC-019759 → TD-TC-019759.step1.auth-only.json, TD-TC-019759.step2.completion.json<br>TC-019760 → TD-TC-019760.step1.auth-only.json, TD-TC-019760.step2.completion.json<br>TC-019761 → TD-TC-019761.step1.auth-only.json, TD-TC-019761.step2.completion.json<br>TC-019763 → TD-TC-019763.step1.auth-only.json, TD-TC-019763.step2.cancellation.json, TD-TC-019763.step3.totals.json<br>TC-019764 → TD-TC-019764.step1.auth-only.json, TD-TC-019764.step2.completion.json, TD-TC-019764.step3.totals.json<br>TC-019765 → TD-TC-019765.step1.auth-only.json, TD-TC-019765.step2.totals.json<br>TC-019766 → TD-TC-019766.json<br>TC-019769 → TD-TC-019769.json<br>TC-019774 → TD-TC-019774.step1.auth-only.json, TD-TC-019774.step2.cancellation.json<br>TC-019775 → TD-TC-019775.step1.auth-only.json, TD-TC-019775.step2.completion.json<br>TC-019776 → TD-TC-019776.step1.auth-only.json, TD-TC-019776.step2.completion.json, TD-TC-019776.step3.reversal.json<br>TC-019777 → TD-TC-019777.step1.auth-only.json, TD-TC-019777.step2.completion.json, TD-TC-019777.step3.timeout-reversal.json<br>TC-019778 → TD-TC-019778.step1.auth-only.json, TD-TC-019778.step2.completion.json<br>TC-019779 → TD-TC-019779.step1.auth-only.json, TD-TC-019779.step2.completion.json<br>TC-019781 → TD-TC-019781.step1.auth-only.json, TD-TC-019781.step2.cancellation.json, TD-TC-019781.step3.totals.json<br>TC-019782 → TD-TC-019782.step1.auth-only.json, TD-TC-019782.step2.completion.json, TD-TC-019782.step3.totals.json<br>TC-019783 → TD-TC-019783.step1.auth-only.json, TD-TC-019783.step2.totals.json<br>TC-019786 → TD-TC-019786.json<br>TC-019791 → TD-TC-019791.step1.auth-only.json, TD-TC-019791.step2.cancellation.json<br>TC-019792 → TD-TC-019792.step1.auth-only.json, TD-TC-019792.step2.completion.json<br>TC-019793 → TD-TC-019793.step1.auth-only.json, TD-TC-019793.step2.completion.json, TD-TC-019793.step3.reversal.json<br>TC-019794 → TD-TC-019794.step1.auth-only.json, TD-TC-019794.step2.completion.json, TD-TC-019794.step3.timeout-reversal.json<br>TC-019795 → TD-TC-019795.step1.auth-only.json, TD-TC-019795.step2.completion.json<br>TC-019796 → TD-TC-019796.step1.auth-only.json, TD-TC-019796.step2.completion.json<br>TC-019798 → TD-TC-019798.step1.auth-only.json, TD-TC-019798.step2.cancellation.json, TD-TC-019798.step3.totals.json<br>TC-019799 → TD-TC-019799.step1.auth-only.json, TD-TC-019799.step2.completion.json, TD-TC-019799.step3.totals.json<br>TC-019800 → TD-TC-019800.step1.auth-only.json, TD-TC-019800.step2.totals.json<br>TC-019803 → TD-TC-019803.json<br>TC-019808 → TD-TC-019808.step1.auth-only.json, TD-TC-019808.step2.cancellation.json<br>TC-019809 → TD-TC-019809.step1.auth-only.json, TD-TC-019809.step2.completion.json<br>TC-019810 → TD-TC-019810.step1.auth-only.json, TD-TC-019810.step2.completion.json, TD-TC-019810.step3.reversal.json<br>TC-019811 → TD-TC-019811.step1.auth-only.json, TD-TC-019811.step2.completion.json, TD-TC-019811.step3.timeout-reversal.json<br>TC-019812 → TD-TC-019812.step1.auth-only.json, TD-TC-019812.step2.completion.json<br>TC-019813 → TD-TC-019813.step1.auth-only.json, TD-TC-019813.step2.completion.json<br>TC-019815 → TD-TC-019815.step1.auth-only.json, TD-TC-019815.step2.cancellation.json, TD-TC-019815.step3.totals.json<br>TC-019816 → TD-TC-019816.step1.auth-only.json, TD-TC-019816.step2.completion.json, TD-TC-019816.step3.totals.json<br>TC-019817 → TD-TC-019817.step1.auth-only.json, TD-TC-019817.step2.totals.json<br>TC-019820 → TD-TC-019820.json<br>TC-019825 → TD-TC-019825.step1.auth-only.json, TD-TC-019825.step2.cancellation.json<br>TC-019826 → TD-TC-019826.step1.auth-only.json, TD-TC-019826.step2.completion.json<br>TC-019827 → TD-TC-019827.step1.auth-only.json, TD-TC-019827.step2.completion.json, TD-TC-019827.step3.reversal.json<br>TC-019828 → TD-TC-019828.step1.auth-only.json, TD-TC-019828.step2.completion.json, TD-TC-019828.step3.timeout-reversal.json<br>TC-019829 → TD-TC-019829.step1.auth-only.json, TD-TC-019829.step2.completion.json<br>TC-019830 → TD-TC-019830.step1.auth-only.json, TD-TC-019830.step2.completion.json<br>TC-019832 → TD-TC-019832.step1.auth-only.json, TD-TC-019832.step2.cancellation.json, TD-TC-019832.step3.totals.json<br>TC-019833 → TD-TC-019833.step1.auth-only.json, TD-TC-019833.step2.completion.json, TD-TC-019833.step3.totals.json<br>TC-019834 → TD-TC-019834.step1.auth-only.json, TD-TC-019834.step2.totals.json<br>TC-019837 → TD-TC-019837.step1.return.json, TD-TC-019837.step2.void-return.json<br>TC-019838 → TD-TC-019838.json<br>TC-019841 → TD-TC-019841.step1.return.json, TD-TC-019841.step2.void-return.json<br>TC-019843 → TD-TC-019843.step1.return.json, TD-TC-019843.step2.void-return.json, TD-TC-019843.step3.totals.json<br>TC-019844 → TD-TC-019844.step1.return.json, TD-TC-019844.step2.totals.json<br>TC-019845 → TD-TC-019845.json<br>TC-019848 → TD-TC-019848.json<br>TC-019851 → TD-TC-019851.step1.return.json, TD-TC-019851.step2.void-return.json<br>TC-019853 → TD-TC-019853.step1.return.json, TD-TC-019853.step2.void-return.json, TD-TC-019853.step3.totals.json<br>TC-019854 → TD-TC-019854.step1.return.json, TD-TC-019854.step2.totals.json<br>TC-019855 → TD-TC-019855.json<br>TC-019857 → TD-TC-019857.json<br>TC-019860 → TD-TC-019860.step1.return.json, TD-TC-019860.step2.void-return.json<br>TC-019862 → TD-TC-019862.step1.return.json, TD-TC-019862.step2.void-return.json, TD-TC-019862.step3.totals.json<br>TC-019863 → TD-TC-019863.step1.return.json, TD-TC-019863.step2.totals.json<br>TC-019865 → TD-TC-019865.json<br>TC-019868 → TD-TC-019868.step1.return.json, TD-TC-019868.step2.void-return.json<br>TC-019870 → TD-TC-019870.step1.return.json, TD-TC-019870.step2.void-return.json, TD-TC-019870.step3.totals.json<br>TC-019871 → TD-TC-019871.step1.return.json, TD-TC-019871.step2.totals.json<br>TC-019873 → TD-TC-019873.json<br>TC-019876 → TD-TC-019876.step1.return.json, TD-TC-019876.step2.void-return.json<br>TC-019878 → TD-TC-019878.step1.return.json, TD-TC-019878.step2.void-return.json, TD-TC-019878.step3.totals.json<br>TC-019879 → TD-TC-019879.step1.return.json, TD-TC-019879.step2.totals.json<br>TC-019881 → TD-TC-019881.json<br>TC-019884 → TD-TC-019884.step1.return.json, TD-TC-019884.step2.void-return.json<br>TC-019886 → TD-TC-019886.step1.return.json, TD-TC-019886.step2.void-return.json, TD-TC-019886.step3.totals.json<br>TC-019887 → TD-TC-019887.step1.return.json, TD-TC-019887.step2.totals.json<br>TC-019889 → TD-TC-019889.json<br>TC-019890 → TD-TC-019890.step1.balance-inquiry.json, TD-TC-019890.step2.totals.json<br>TC-019891 → TD-TC-019891.json<br>TC-019894 → TD-TC-019894.json<br>TC-019895 → TD-TC-019895.step1.balance-inquiry.json, TD-TC-019895.step2.totals.json<br>TC-019896 → TD-TC-019896.json<br>TC-019898 → TD-TC-019898.json<br>TC-019899 → TD-TC-019899.step1.balance-inquiry.json, TD-TC-019899.step2.totals.json<br>TC-019901 → TD-TC-019901.json<br>TC-019902 → TD-TC-019902.step1.balance-inquiry.json, TD-TC-019902.step2.totals.json<br>TC-019904 → TD-TC-019904.json<br>TC-019905 → TD-TC-019905.step1.balance-inquiry.json, TD-TC-019905.step2.totals.json<br>TC-019907 → TD-TC-019907.json<br>TC-019908 → TD-TC-019908.step1.balance-inquiry.json, TD-TC-019908.step2.totals.json<br>TC-019910 → TD-TC-019910.json<br>TC-019911 → TD-TC-019911.json<br>TC-019912 → TD-TC-019912.json<br>TC-019913 → TD-TC-019913.json<br>TC-019914 → TD-TC-019914.json<br>TC-019915 → TD-TC-019915.json<br>TC-019916 → TD-TC-019916.json<br>TC-019917 → TD-TC-019917.json<br>TC-019918 → TD-TC-019918.json<br>TC-019919 → TD-TC-019919.json<br>TC-019920 → TD-TC-019920.json<br>TC-019921 → TD-TC-019921.json<br>TC-019922 → TD-TC-019922.json<br>TC-019924 → TD-TC-019924.json<br>TC-019925 → TD-TC-019925.json<br>TC-019927 → TD-TC-019927.json<br>TC-019928 → TD-TC-019928.json<br>TC-019930 → TD-TC-019930.json<br>TC-019932 → TD-TC-019932.json<br>TC-019934 → TD-TC-019934.json<br>TC-019936 → TD-TC-019936.json<br>TC-019938 → TD-TC-019938.json<br>TC-019940 → TD-TC-019940.json<br>TC-019942 → TD-TC-019942.json<br>TC-019944 → TD-TC-019944.json<br>TC-019946 → TD-TC-019946.json<br>TC-019948 → TD-TC-019948.json<br>TC-019949 → TD-TC-019949.json<br>TC-019950 → TD-TC-019950.json<br>TC-019951 → TD-TC-019951.json<br>TC-019952 → TD-TC-019952.json<br>TC-019953 → TD-TC-019953.json<br>TC-019954 → TD-TC-019954.json<br>TC-019955 → TD-TC-019955.json<br>TC-019956 → TD-TC-019956.json<br>TC-019957 → TD-TC-019957.json<br>TC-019958 → TD-TC-019958.json<br>TC-019959 → TD-TC-019959.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-019468.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019469** (BR19_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019469.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5532514798281040`**<br>• **Card Discretionary Block Data** = **`29042013956149430110`**<br>• **Encrypted PIN Block Data** = **`4E36001CF5CBB5F7B1C8BD293CB94B648F1C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194691`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-019469.json line 10](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019469.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**37 TCs** (Main)<br>TC-019499 → TD-TC-019499.step1.purchase.json, TD-TC-019499.step2.totals.json<br>TC-019543 → TD-TC-019543.step1.purchase.json, TD-TC-019543.step2.totals.json<br>TC-019579 → TD-TC-019579.step1.purchase.json, TD-TC-019579.step2.totals.json<br>TC-019614 → TD-TC-019614.step1.purchase.json, TD-TC-019614.step2.totals.json<br>TC-019649 → TD-TC-019649.step1.purchase.json, TD-TC-019649.step2.totals.json<br>TC-019684 → TD-TC-019684.step1.purchase.json, TD-TC-019684.step2.totals.json<br>TC-019720 → TD-TC-019720.step1.purchase.json, TD-TC-019720.step2.totals.json<br>TC-019743 → TD-TC-019743.step1.auth-only.json, TD-TC-019743.step2.completion.json, TD-TC-019743.step3.totals.json<br>TC-019744 → TD-TC-019744.step1.auth-only.json, TD-TC-019744.step2.totals.json<br>TC-019764 → TD-TC-019764.step1.auth-only.json, TD-TC-019764.step2.completion.json, TD-TC-019764.step3.totals.json<br>TC-019765 → TD-TC-019765.step1.auth-only.json, TD-TC-019765.step2.totals.json<br>TC-019782 → TD-TC-019782.step1.auth-only.json, TD-TC-019782.step2.completion.json, TD-TC-019782.step3.totals.json<br>TC-019783 → TD-TC-019783.step1.auth-only.json, TD-TC-019783.step2.totals.json<br>TC-019799 → TD-TC-019799.step1.auth-only.json, TD-TC-019799.step2.completion.json, TD-TC-019799.step3.totals.json<br>TC-019800 → TD-TC-019800.step1.auth-only.json, TD-TC-019800.step2.totals.json<br>TC-019816 → TD-TC-019816.step1.auth-only.json, TD-TC-019816.step2.completion.json, TD-TC-019816.step3.totals.json<br>TC-019817 → TD-TC-019817.step1.auth-only.json, TD-TC-019817.step2.totals.json<br>TC-019833 → TD-TC-019833.step1.auth-only.json, TD-TC-019833.step2.completion.json, TD-TC-019833.step3.totals.json<br>TC-019834 → TD-TC-019834.step1.auth-only.json, TD-TC-019834.step2.totals.json<br>TC-019843 → TD-TC-019843.step1.return.json, TD-TC-019843.step2.void-return.json, TD-TC-019843.step3.totals.json<br>TC-019844 → TD-TC-019844.step1.return.json, TD-TC-019844.step2.totals.json<br>TC-019853 → TD-TC-019853.step1.return.json, TD-TC-019853.step2.void-return.json, TD-TC-019853.step3.totals.json<br>TC-019854 → TD-TC-019854.step1.return.json, TD-TC-019854.step2.totals.json<br>TC-019862 → TD-TC-019862.step1.return.json, TD-TC-019862.step2.void-return.json, TD-TC-019862.step3.totals.json<br>TC-019863 → TD-TC-019863.step1.return.json, TD-TC-019863.step2.totals.json<br>TC-019870 → TD-TC-019870.step1.return.json, TD-TC-019870.step2.void-return.json, TD-TC-019870.step3.totals.json<br>TC-019871 → TD-TC-019871.step1.return.json, TD-TC-019871.step2.totals.json<br>TC-019878 → TD-TC-019878.step1.return.json, TD-TC-019878.step2.void-return.json, TD-TC-019878.step3.totals.json<br>TC-019879 → TD-TC-019879.step1.return.json, TD-TC-019879.step2.totals.json<br>TC-019886 → TD-TC-019886.step1.return.json, TD-TC-019886.step2.void-return.json, TD-TC-019886.step3.totals.json<br>TC-019887 → TD-TC-019887.step1.return.json, TD-TC-019887.step2.totals.json<br>TC-019890 → TD-TC-019890.step1.balance-inquiry.json, TD-TC-019890.step2.totals.json<br>TC-019895 → TD-TC-019895.step1.balance-inquiry.json, TD-TC-019895.step2.totals.json<br>TC-019899 → TD-TC-019899.step1.balance-inquiry.json, TD-TC-019899.step2.totals.json<br>TC-019902 → TD-TC-019902.step1.balance-inquiry.json, TD-TC-019902.step2.totals.json<br>TC-019905 → TD-TC-019905.step1.balance-inquiry.json, TD-TC-019905.step2.totals.json<br>TC-019908 → TD-TC-019908.step1.balance-inquiry.json, TD-TC-019908.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019499** (BR19_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-019499.step1.purchase.json`, `TD-TC-019499.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-019499.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568291583127160`**<br>• **Card Discretionary Block Data** = **`28062017337422021010`**<br>• **Encrypted PIN Block Data** = **`675BFA0D0AB57BD9882B1298FA4069526F8E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019499.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`T8LVT8SB`**<br>• **Software Version** = **`AIK0E60T`**<br>• **Firmware Version** = **`4B16CHZE`**<br>• **Sequence Number** = **`194992`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-019499.step2.totals.json line 20](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019499.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-019655 → TD-TC-019655.json<br>TC-019657 → TD-TC-019657.json<br>TC-019658 → TD-TC-019658.json<br>TC-019659 → TD-TC-019659.json<br>TC-019660 → TD-TC-019660.json<br>TC-019661 → TD-TC-019661.json<br>TC-019663 → TD-TC-019663.json<br>TC-019664 → TD-TC-019664.json<br>TC-019665 → TD-TC-019665.json<br>TC-019666 → TD-TC-019666.json<br>TC-019674 → TD-TC-019674.json<br>TC-019675 → TD-TC-019675.json<br>TC-019676 → TD-TC-019676.step1.purchase.json, TD-TC-019676.step2.reversal.json<br>TC-019677 → TD-TC-019677.step1.purchase.json, TD-TC-019677.step2.timeout-reversal.json<br>TC-019680 → TD-TC-019680.step1.purchase.json, TD-TC-019680.step2.timeout-reversal.json<br>TC-019681 → TD-TC-019681.step1.purchase.json, TD-TC-019681.step2.timeout-reversal.json<br>TC-019682 → TD-TC-019682.step1.purchase.json, TD-TC-019682.step2.timeout-reversal.json, TD-TC-019682.step3.timeout-reversal.json, TD-TC-019682.step4.timeout-reversal.json<br>TC-019683 → TD-TC-019683.step1.purchase.json, TD-TC-019683.step2.reversal.json, TD-TC-019683.step3.totals.json<br>TC-019684 → TD-TC-019684.step1.purchase.json, TD-TC-019684.step2.totals.json<br>TC-019685 → TD-TC-019685.json<br>TC-019686 → TD-TC-019686.json<br>TC-019690 → TD-TC-019690.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019655** (BR19_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019655.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5568959140745308`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Encrypted PIN Block Data** = **`6F34D067CBD1E40783B208D54E0B632241DD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`196551`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-019655.json line 27](<../../../../30_11_11_full_run/accel_debit/test_data/TD-TC-019655.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**152 TCs** (Main)<br>TC-019491 → TD-TC-019491.step1.purchase.json, TD-TC-019491.step2.reversal.json<br>TC-019492 → TD-TC-019492.step1.purchase.json, TD-TC-019492.step2.timeout-reversal.json<br>TC-019493 → TD-TC-019493.step1.purchase.json, TD-TC-019493.step2.timeout-reversal.json, TD-TC-019493.step3.timeout-reversal.json<br>TC-019495 → TD-TC-019495.step1.purchase.json, TD-TC-019495.step2.timeout-reversal.json<br>TC-019496 → TD-TC-019496.step1.purchase.json, TD-TC-019496.step2.timeout-reversal.json<br>TC-019497 → TD-TC-019497.step1.purchase.json, TD-TC-019497.step2.timeout-reversal.json, TD-TC-019497.step3.timeout-reversal.json, TD-TC-019497.step4.timeout-reversal.json<br>TC-019498 → TD-TC-019498.step1.purchase.json, TD-TC-019498.step2.reversal.json, TD-TC-019498.step3.totals.json<br>TC-019511 → TD-TC-019511.json<br>TC-019535 → TD-TC-019535.step1.purchase.json, TD-TC-019535.step2.reversal.json<br>TC-019536 → TD-TC-019536.step1.purchase.json, TD-TC-019536.step2.timeout-reversal.json<br>TC-019537 → TD-TC-019537.step1.purchase.json, TD-TC-019537.step2.timeout-reversal.json, TD-TC-019537.step3.timeout-reversal.json<br>TC-019539 → TD-TC-019539.step1.purchase.json, TD-TC-019539.step2.timeout-reversal.json<br>TC-019540 → TD-TC-019540.step1.purchase.json, TD-TC-019540.step2.timeout-reversal.json<br>TC-019541 → TD-TC-019541.step1.purchase.json, TD-TC-019541.step2.timeout-reversal.json, TD-TC-019541.step3.timeout-reversal.json, TD-TC-019541.step4.timeout-reversal.json<br>TC-019542 → TD-TC-019542.step1.purchase.json, TD-TC-019542.step2.reversal.json, TD-TC-019542.step3.totals.json<br>TC-019571 → TD-TC-019571.step1.purchase.json, TD-TC-019571.step2.reversal.json<br>TC-019572 → TD-TC-019572.step1.purchase.json, TD-TC-019572.step2.timeout-reversal.json<br>TC-019573 → TD-TC-019573.step1.purchase.json, TD-TC-019573.step2.timeout-reversal.json, TD-TC-019573.step3.timeout-reversal.json<br>TC-019575 → TD-TC-019575.step1.purchase.json, TD-TC-019575.step2.timeout-reversal.json<br>TC-019576 → TD-TC-019576.step1.purchase.json, TD-TC-019576.step2.timeout-reversal.json<br>TC-019577 → TD-TC-019577.step1.purchase.json, TD-TC-019577.step2.timeout-reversal.json, TD-TC-019577.step3.timeout-reversal.json, TD-TC-019577.step4.timeout-reversal.json<br>TC-019578 → TD-TC-019578.step1.purchase.json, TD-TC-019578.step2.reversal.json, TD-TC-019578.step3.totals.json<br>TC-019606 → TD-TC-019606.step1.purchase.json, TD-TC-019606.step2.reversal.json<br>TC-019607 → TD-TC-019607.step1.purchase.json, TD-TC-019607.step2.timeout-reversal.json<br>TC-019608 → TD-TC-019608.step1.purchase.json, TD-TC-019608.step2.timeout-reversal.json, TD-TC-019608.step3.timeout-reversal.json<br>TC-019610 → TD-TC-019610.step1.purchase.json, TD-TC-019610.step2.timeout-reversal.json<br>TC-019611 → TD-TC-019611.step1.purchase.json, TD-TC-019611.step2.timeout-reversal.json<br>TC-019612 → TD-TC-019612.step1.purchase.json, TD-TC-019612.step2.timeout-reversal.json, TD-TC-019612.step3.timeout-reversal.json, TD-TC-019612.step4.timeout-reversal.json<br>TC-019613 → TD-TC-019613.step1.purchase.json, TD-TC-019613.step2.reversal.json, TD-TC-019613.step3.totals.json<br>TC-019641 → TD-TC-019641.step1.purchase.json, TD-TC-019641.step2.reversal.json<br>TC-019642 → TD-TC-019642.step1.purchase.json, TD-TC-019642.step2.timeout-reversal.json<br>TC-019643 → TD-TC-019643.step1.purchase.json, TD-TC-019643.step2.timeout-reversal.json, TD-TC-019643.step3.timeout-reversal.json<br>TC-019645 → TD-TC-019645.step1.purchase.json, TD-TC-019645.step2.timeout-reversal.json<br>TC-019646 → TD-TC-019646.step1.purchase.json, TD-TC-019646.step2.timeout-reversal.json<br>TC-019647 → TD-TC-019647.step1.purchase.json, TD-TC-019647.step2.timeout-reversal.json, TD-TC-019647.step3.timeout-reversal.json, TD-TC-019647.step4.timeout-reversal.json<br>TC-019648 → TD-TC-019648.step1.purchase.json, TD-TC-019648.step2.reversal.json, TD-TC-019648.step3.totals.json<br>TC-019676 → TD-TC-019676.step1.purchase.json, TD-TC-019676.step2.reversal.json<br>TC-019677 → TD-TC-019677.step1.purchase.json, TD-TC-019677.step2.timeout-reversal.json<br>TC-019678 → TD-TC-019678.step1.purchase.json, TD-TC-019678.step2.timeout-reversal.json, TD-TC-019678.step3.timeout-reversal.json<br>TC-019680 → TD-TC-019680.step1.purchase.json, TD-TC-019680.step2.timeout-reversal.json<br>TC-019681 → TD-TC-019681.step1.purchase.json, TD-TC-019681.step2.timeout-reversal.json<br>TC-019682 → TD-TC-019682.step1.purchase.json, TD-TC-019682.step2.timeout-reversal.json, TD-TC-019682.step3.timeout-reversal.json, TD-TC-019682.step4.timeout-reversal.json<br>TC-019683 → TD-TC-019683.step1.purchase.json, TD-TC-019683.step2.reversal.json, TD-TC-019683.step3.totals.json<br>TC-019712 → TD-TC-019712.step1.purchase.json, TD-TC-019712.step2.reversal.json<br>TC-019713 → TD-TC-019713.step1.purchase.json, TD-TC-019713.step2.timeout-reversal.json<br>TC-019714 → TD-TC-019714.step1.purchase.json, TD-TC-019714.step2.timeout-reversal.json, TD-TC-019714.step3.timeout-reversal.json<br>TC-019716 → TD-TC-019716.step1.purchase.json, TD-TC-019716.step2.timeout-reversal.json<br>TC-019717 → TD-TC-019717.step1.purchase.json, TD-TC-019717.step2.timeout-reversal.json<br>TC-019718 → TD-TC-019718.step1.purchase.json, TD-TC-019718.step2.timeout-reversal.json, TD-TC-019718.step3.timeout-reversal.json, TD-TC-019718.step4.timeout-reversal.json<br>TC-019719 → TD-TC-019719.step1.purchase.json, TD-TC-019719.step2.reversal.json, TD-TC-019719.step3.totals.json<br>TC-019726 → TD-TC-019726.step1.auth-only.json, TD-TC-019726.step2.cancellation.json<br>TC-019733 → TD-TC-019733.step1.auth-only.json, TD-TC-019733.step2.cancellation.json<br>TC-019735 → TD-TC-019735.step1.auth-only.json, TD-TC-019735.step2.completion.json, TD-TC-019735.step3.reversal.json<br>TC-019736 → TD-TC-019736.step1.auth-only.json, TD-TC-019736.step2.completion.json, TD-TC-019736.step3.timeout-reversal.json<br>TC-019741 → TD-TC-019741.step1.auth-only.json, TD-TC-019741.step2.cancellation.json, TD-TC-019741.step3.cancellation.json<br>TC-019742 → TD-TC-019742.step1.auth-only.json, TD-TC-019742.step2.cancellation.json, TD-TC-019742.step3.totals.json<br>TC-019754 → TD-TC-019754.step1.auth-only.json, TD-TC-019754.step2.cancellation.json<br>TC-019756 → TD-TC-019756.step1.auth-only.json, TD-TC-019756.step2.completion.json, TD-TC-019756.step3.reversal.json<br>TC-019757 → TD-TC-019757.step1.auth-only.json, TD-TC-019757.step2.completion.json, TD-TC-019757.step3.timeout-reversal.json<br>TC-019762 → TD-TC-019762.step1.auth-only.json, TD-TC-019762.step2.cancellation.json, TD-TC-019762.step3.cancellation.json<br>TC-019763 → TD-TC-019763.step1.auth-only.json, TD-TC-019763.step2.cancellation.json, TD-TC-019763.step3.totals.json<br>TC-019774 → TD-TC-019774.step1.auth-only.json, TD-TC-019774.step2.cancellation.json<br>TC-019776 → TD-TC-019776.step1.auth-only.json, TD-TC-019776.step2.completion.json, TD-TC-019776.step3.reversal.json<br>TC-019777 → TD-TC-019777.step1.auth-only.json, TD-TC-019777.step2.completion.json, TD-TC-019777.step3.timeout-reversal.json<br>TC-019780 → TD-TC-019780.step1.auth-only.json, TD-TC-019780.step2.cancellation.json, TD-TC-019780.step3.cancellation.json<br>TC-019781 → TD-TC-019781.step1.auth-only.json, TD-TC-019781.step2.cancellation.json, TD-TC-019781.step3.totals.json<br>TC-019791 → TD-TC-019791.step1.auth-only.json, TD-TC-019791.step2.cancellation.json<br>TC-019793 → TD-TC-019793.step1.auth-only.json, TD-TC-019793.step2.completion.json, TD-TC-019793.step3.reversal.json<br>TC-019794 → TD-TC-019794.step1.auth-only.json, TD-TC-019794.step2.completion.json, TD-TC-019794.step3.timeout-reversal.json<br>TC-019797 → TD-TC-019797.step1.auth-only.json, TD-TC-019797.step2.cancellation.json, TD-TC-019797.step3.cancellation.json<br>TC-019798 → TD-TC-019798.step1.auth-only.json, TD-TC-019798.step2.cancellation.json, TD-TC-019798.step3.totals.json<br>TC-019808 → TD-TC-019808.step1.auth-only.json, TD-TC-019808.step2.cancellation.json<br>TC-019810 → TD-TC-019810.step1.auth-only.json, TD-TC-019810.step2.completion.json, TD-TC-019810.step3.reversal.json<br>TC-019811 → TD-TC-019811.step1.auth-only.json, TD-TC-019811.step2.completion.json, TD-TC-019811.step3.timeout-reversal.json<br>TC-019814 → TD-TC-019814.step1.auth-only.json, TD-TC-019814.step2.cancellation.json, TD-TC-019814.step3.cancellation.json<br>TC-019815 → TD-TC-019815.step1.auth-only.json, TD-TC-019815.step2.cancellation.json, TD-TC-019815.step3.totals.json<br>TC-019825 → TD-TC-019825.step1.auth-only.json, TD-TC-019825.step2.cancellation.json<br>TC-019827 → TD-TC-019827.step1.auth-only.json, TD-TC-019827.step2.completion.json, TD-TC-019827.step3.reversal.json<br>TC-019828 → TD-TC-019828.step1.auth-only.json, TD-TC-019828.step2.completion.json, TD-TC-019828.step3.timeout-reversal.json<br>TC-019831 → TD-TC-019831.step1.auth-only.json, TD-TC-019831.step2.cancellation.json, TD-TC-019831.step3.cancellation.json<br>TC-019832 → TD-TC-019832.step1.auth-only.json, TD-TC-019832.step2.cancellation.json, TD-TC-019832.step3.totals.json<br>TC-019837 → TD-TC-019837.step1.return.json, TD-TC-019837.step2.void-return.json<br>TC-019838 → TD-TC-019838.json<br>TC-019839 → TD-TC-019839.step1.return.json, TD-TC-019839.step2.void-return.json<br>TC-019840 → TD-TC-019840.step1.return.json, TD-TC-019840.step2.void-return.json<br>TC-019841 → TD-TC-019841.step1.return.json, TD-TC-019841.step2.void-return.json<br>TC-019842 → TD-TC-019842.step1.return.json, TD-TC-019842.step2.void-return.json, TD-TC-019842.step3.void-return.json<br>TC-019843 → TD-TC-019843.step1.return.json, TD-TC-019843.step2.void-return.json, TD-TC-019843.step3.totals.json<br>TC-019844 → TD-TC-019844.step1.return.json, TD-TC-019844.step2.totals.json<br>TC-019845 → TD-TC-019845.json<br>TC-019848 → TD-TC-019848.json<br>TC-019849 → TD-TC-019849.step1.return.json, TD-TC-019849.step2.void-return.json<br>TC-019850 → TD-TC-019850.step1.return.json, TD-TC-019850.step2.void-return.json<br>TC-019851 → TD-TC-019851.step1.return.json, TD-TC-019851.step2.void-return.json<br>TC-019852 → TD-TC-019852.step1.return.json, TD-TC-019852.step2.void-return.json, TD-TC-019852.step3.void-return.json<br>TC-019853 → TD-TC-019853.step1.return.json, TD-TC-019853.step2.void-return.json, TD-TC-019853.step3.totals.json<br>TC-019854 → TD-TC-019854.step1.return.json, TD-TC-019854.step2.totals.json<br>TC-019855 → TD-TC-019855.json<br>TC-019857 → TD-TC-019857.json<br>TC-019858 → TD-TC-019858.step1.return.json, TD-TC-019858.step2.void-return.json<br>TC-019859 → TD-TC-019859.step1.return.json, TD-TC-019859.step2.void-return.json<br>TC-019860 → TD-TC-019860.step1.return.json, TD-TC-019860.step2.void-return.json<br>TC-019861 → TD-TC-019861.step1.return.json, TD-TC-019861.step2.void-return.json, TD-TC-019861.step3.void-return.json<br>TC-019862 → TD-TC-019862.step1.return.json, TD-TC-019862.step2.void-return.json, TD-TC-019862.step3.totals.json<br>TC-019863 → TD-TC-019863.step1.return.json, TD-TC-019863.step2.totals.json<br>TC-019865 → TD-TC-019865.json<br>TC-019866 → TD-TC-019866.step1.return.json, TD-TC-019866.step2.void-return.json<br>TC-019867 → TD-TC-019867.step1.return.json, TD-TC-019867.step2.void-return.json<br>TC-019868 → TD-TC-019868.step1.return.json, TD-TC-019868.step2.void-return.json<br>TC-019869 → TD-TC-019869.step1.return.json, TD-TC-019869.step2.void-return.json, TD-TC-019869.step3.void-return.json<br>TC-019870 → TD-TC-019870.step1.return.json, TD-TC-019870.step2.void-return.json, TD-TC-019870.step3.totals.json<br>TC-019871 → TD-TC-019871.step1.return.json, TD-TC-019871.step2.totals.json<br>TC-019873 → TD-TC-019873.json<br>TC-019874 → TD-TC-019874.step1.return.json, TD-TC-019874.step2.void-return.json<br>TC-019875 → TD-TC-019875.step1.return.json, TD-TC-019875.step2.void-return.json<br>TC-019876 → TD-TC-019876.step1.return.json, TD-TC-019876.step2.void-return.json<br>TC-019877 → TD-TC-019877.step1.return.json, TD-TC-019877.step2.void-return.json, TD-TC-019877.step3.void-return.json<br>TC-019878 → TD-TC-019878.step1.return.json, TD-TC-019878.step2.void-return.json, TD-TC-019878.step3.totals.json<br>TC-019879 → TD-TC-019879.step1.return.json, TD-TC-019879.step2.totals.json<br>TC-019881 → TD-TC-019881.json<br>TC-019882 → TD-TC-019882.step1.return.json, TD-TC-019882.step2.void-return.json<br>TC-019883 → TD-TC-019883.step1.return.json, TD-TC-019883.step2.void-return.json<br>TC-019884 → TD-TC-019884.step1.return.json, TD-TC-019884.step2.void-return.json<br>TC-019885 → TD-TC-019885.step1.return.json, TD-TC-019885.step2.void-return.json, TD-TC-019885.step3.void-return.json<br>TC-019886 → TD-TC-019886.step1.return.json, TD-TC-019886.step2.void-return.json, TD-TC-019886.step3.totals.json<br>TC-019887 → TD-TC-019887.step1.return.json, TD-TC-019887.step2.totals.json<br>TC-019889 → TD-TC-019889.json<br>TC-019890 → TD-TC-019890.step1.balance-inquiry.json, TD-TC-019890.step2.totals.json<br>TC-019891 → TD-TC-019891.json<br>TC-019894 → TD-TC-019894.json<br>TC-019895 → TD-TC-019895.step1.balance-inquiry.json, TD-TC-019895.step2.totals.json<br>TC-019896 → TD-TC-019896.json<br>TC-019898 → TD-TC-019898.json<br>TC-019899 → TD-TC-019899.step1.balance-inquiry.json, TD-TC-019899.step2.totals.json<br>TC-019901 → TD-TC-019901.json<br>TC-019902 → TD-TC-019902.step1.balance-inquiry.json, TD-TC-019902.step2.totals.json<br>TC-019904 → TD-TC-019904.json<br>TC-019905 → TD-TC-019905.step1.balance-inquiry.json, TD-TC-019905.step2.totals.json<br>TC-019907 → TD-TC-019907.json<br>TC-019908 → TD-TC-019908.step1.balance-inquiry.json, TD-TC-019908.step2.totals.json<br>TC-019923 → TD-TC-019923.step1.purchase.json, TD-TC-019923.step2.reversal.json, TD-TC-019923.step3.reversal.json<br>TC-019926 → TD-TC-019926.step1.purchase.json, TD-TC-019926.step2.reversal.json, TD-TC-019926.step3.reversal.json<br>TC-019929 → TD-TC-019929.step1.purchase.json, TD-TC-019929.step2.reversal.json, TD-TC-019929.step3.reversal.json<br>TC-019931 → TD-TC-019931.step1.purchase.json, TD-TC-019931.step2.reversal.json, TD-TC-019931.step3.reversal.json<br>TC-019933 → TD-TC-019933.step1.purchase.json, TD-TC-019933.step2.reversal.json, TD-TC-019933.step3.reversal.json<br>TC-019935 → TD-TC-019935.step1.purchase.json, TD-TC-019935.step2.reversal.json, TD-TC-019935.step3.reversal.json<br>TC-019948 → TD-TC-019948.json<br>TC-019949 → TD-TC-019949.json<br>TC-019950 → TD-TC-019950.json<br>TC-019951 → TD-TC-019951.json<br>TC-019952 → TD-TC-019952.json<br>TC-019953 → TD-TC-019953.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-019468.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019491** (BR19_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-019491.step1.purchase.json`, `TD-TC-019491.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-019491.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533013605309218`**<br>• **Card Discretionary Block Data** = **`32022017774145514010`**<br>• **Encrypted PIN Block Data** = **`10BF7C778BAA38CA6BBADBD22998ADB1792E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-019491.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5533013605309218`**<br>• **Card Discretionary Block Data** = **`3202`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194911`**<br>• **Approval Number** = **`ITBAYE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../../../../30_11_11_full_run/accel_debit/test_cases/test_cases.jsonl#L24>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-019470 → TD-TC-019470.json<br>TC-019477 → TD-TC-019477.json<br>TC-019478 → TD-TC-019478.json<br>TC-019489 → TD-TC-019489.json<br>TC-019513 → TD-TC-019513.json<br>TC-019520 → TD-TC-019520.json<br>TC-019521 → TD-TC-019521.json<br>TC-019532 → TD-TC-019532.json<br>TC-019550 → TD-TC-019550.json<br>TC-019558 → TD-TC-019558.json<br>TC-019569 → TD-TC-019569.json<br>TC-019585 → TD-TC-019585.json<br>TC-019593 → TD-TC-019593.json<br>TC-019604 → TD-TC-019604.json<br>TC-019620 → TD-TC-019620.json<br>TC-019628 → TD-TC-019628.json<br>TC-019639 → TD-TC-019639.json<br>TC-019655 → TD-TC-019655.json<br>TC-019663 → TD-TC-019663.json<br>TC-019674 → TD-TC-019674.json<br>TC-019691 → TD-TC-019691.json<br>TC-019699 → TD-TC-019699.json<br>TC-019710 → TD-TC-019710.json<br>TC-019960 → TD-TC-019960.json<br>TC-019961 → TD-TC-019961.json<br>TC-019962 → TD-TC-019962.json<br>TC-019963 → TD-TC-019963.json<br>TC-019964 → TD-TC-019964.json<br>TC-019965 → TD-TC-019965.json<br>TC-019966 → TD-TC-019966.json<br>TC-019968 → TD-TC-019968.json<br>TC-019969 → TD-TC-019969.json<br>TC-019970 → TD-TC-019970.json<br>TC-019971 → TD-TC-019971.json<br>TC-019972 → TD-TC-019972.json<br>TC-019973 → TD-TC-019973.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019470** (BR19_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-019470.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532514798281040`**<br>• **Card Discretionary Block Data** = **`29042013956149430110`**<br>• **Encrypted PIN Block Data** = **`4E36001CF5CBB5F7B1C8BD293CB94B648F1C`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`194701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 3](<../../../../30_11_11_full_run/accel_debit/test_cases/test_cases.jsonl#L3>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-019974 → TD-TC-019974.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019974** (BR19_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-019974.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533055405102640`**<br>• **Card Discretionary Block Data** = **`27072019992337295010`**<br>• **Encrypted PIN Block Data** = **`5BB0BCE962D098D38F72FD3AA89CC5D129F8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`199741`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 446](<../../../../30_11_11_full_run/accel_debit/test_cases/test_cases.jsonl#L446>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-019655`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `612bf4c6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019655** (BR19_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019655.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-019657`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-019655: Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `9f08812f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019657** (BR19_TS6_TC6)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-019657.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-019655: Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-019658`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-019655: Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `c4ce0e11`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019658** (BR19_TS6_TC7)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-019658.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-019655: Worklist main A3 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-019655`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `6a3bd4db`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019655** (BR19_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019655.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-019657`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-019655: Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `9bae76b8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019657** (BR19_TS6_TC6)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-019657.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-019655: Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-019658`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-019655: Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `eb18aa1e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019658** (BR19_TS6_TC7)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-019658.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-019655: Worklist main A4 (30-11): Opened TD-TC-019655/019657/019658.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-019468`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened TC-019468: the Purchase Reversal step accepts several Response Codes with no stated host setup (precedent C-04 → NEEDS_SME).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `0186abb3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019468** (BR19_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-019468.step1.purchase.json`, `TD-TC-019468.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (no host setup stated)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TC-019468: the Purchase Reversal step accepts several Response Codes with no stated host setup (precedent C-04 → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-019655`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C7 (30-11): Opened TD-TC-019655.json: COF entry mode 10 with expiry 1027 (declared stand-in); no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME).<br><br>**Action:** expiry format for entry mode 10<br><br>**Recorded review:** `8dca4827`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019655** (BR19_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-019655.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-019655.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1027 (Table 005 = 101, COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TD-TC-019655.json: COF entry mode 10 with expiry 1027 (declared stand-in); no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-019743`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C8 (30-11): Opened steps 1-2: the EMV contact Authorization Only is completed by a TT 0 follow-on without chip data; no rule found that decides whether the completion carries Segment 130 (S-xx precedent → NEEDS_SME).<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `389655ed`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019743** (BR19_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-019743.step1.auth-only.json`, `TD-TC-019743.step2.completion.json`, `TD-TC-019743.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `TD-TC-019743.step2.completion.json`<br><br>**Step 2: What the test data sends / setup.** `no Segment 130 on the completion of an EMV Authorization Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened steps 1-2: the EMV contact Authorization Only is completed by a TT 0 follow-on without chip data; no rule found that decides whether the completion carries Segment 130 (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-019743`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened step 3: the totals send only the DB label; the compendium excludes AO from the grand total but does not say whether an AO bucket remains after the authorization is completed - SME to confirm.<br><br>**Action:** AO bucket presence to confirm<br><br>**Recorded review:** `49ba3965`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019743** (BR19_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-019743.step1.auth-only.json`, `TD-TC-019743.step2.completion.json`, `TD-TC-019743.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `TD-TC-019743.step3.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket sent after AO + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened step 3: the totals send only the DB label; the compendium excludes AO from the grand total but does not say whether an AO bucket remains after the authorization is completed - SME to confirm. ⚠️<br><br>**Step 4: Action.** AO bucket presence to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-019844`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation.<br><br>**Action:** net -1500 for the DB bucket, sign not defined<br><br>**Recorded review:** `5375d068`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019844** (BR19_TS14_TC9)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-019844.step1.return.json`, `TD-TC-019844.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `TD-TC-019844.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000, grand total 00000000 after an approved 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation. ⚠️<br><br>**Step 4: Action.** net -1500 for the DB bucket, sign not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-019485 → TD-TC-019485.step1.purchase.json, TD-TC-019485.step2.reversal.json<br>TC-019488 → TD-TC-019488.step1.purchase.json, TD-TC-019488.step2.timeout-reversal.json<br>TC-019528 → TD-TC-019528.step1.purchase.json, TD-TC-019528.step2.reversal.json<br>TC-019531 → TD-TC-019531.step1.purchase.json, TD-TC-019531.step2.timeout-reversal.json<br>TC-019565 → TD-TC-019565.step1.purchase.json, TD-TC-019565.step2.reversal.json<br>TC-019568 → TD-TC-019568.step1.purchase.json, TD-TC-019568.step2.timeout-reversal.json<br>TC-019600 → TD-TC-019600.step1.purchase.json, TD-TC-019600.step2.reversal.json<br>TC-019603 → TD-TC-019603.step1.purchase.json, TD-TC-019603.step2.timeout-reversal.json<br>TC-019635 → TD-TC-019635.step1.purchase.json, TD-TC-019635.step2.reversal.json<br>TC-019638 → TD-TC-019638.step1.purchase.json, TD-TC-019638.step2.timeout-reversal.json<br>TC-019670 → TD-TC-019670.step1.purchase.json, TD-TC-019670.step2.reversal.json<br>TC-019673 → TD-TC-019673.step1.purchase.json, TD-TC-019673.step2.timeout-reversal.json<br>TC-019706 → TD-TC-019706.step1.purchase.json, TD-TC-019706.step2.reversal.json<br>TC-019709 → TD-TC-019709.step1.purchase.json, TD-TC-019709.step2.timeout-reversal.json<br>TC-019730 → TD-TC-019730.step1.auth-only.json, TD-TC-019730.step2.cancellation.json<br>TC-019732 → TD-TC-019732.step1.auth-only.json, TD-TC-019732.step2.completion.json<br>TC-019751 → TD-TC-019751.step1.auth-only.json, TD-TC-019751.step2.cancellation.json<br>TC-019753 → TD-TC-019753.step1.auth-only.json, TD-TC-019753.step2.completion.json<br>TC-019771 → TD-TC-019771.step1.auth-only.json, TD-TC-019771.step2.cancellation.json<br>TC-019773 → TD-TC-019773.step1.auth-only.json, TD-TC-019773.step2.completion.json<br>TC-019788 → TD-TC-019788.step1.auth-only.json, TD-TC-019788.step2.cancellation.json<br>TC-019790 → TD-TC-019790.step1.auth-only.json, TD-TC-019790.step2.completion.json<br>TC-019805 → TD-TC-019805.step1.auth-only.json, TD-TC-019805.step2.cancellation.json<br>TC-019807 → TD-TC-019807.step1.auth-only.json, TD-TC-019807.step2.completion.json<br>TC-019822 → TD-TC-019822.step1.auth-only.json, TD-TC-019822.step2.cancellation.json<br>TC-019824 → TD-TC-019824.step1.auth-only.json, TD-TC-019824.step2.completion.json<br>TC-019840 → TD-TC-019840.step1.return.json, TD-TC-019840.step2.void-return.json<br>TC-019850 → TD-TC-019850.step1.return.json, TD-TC-019850.step2.void-return.json<br>TC-019859 → TD-TC-019859.step1.return.json, TD-TC-019859.step2.void-return.json<br>TC-019867 → TD-TC-019867.step1.return.json, TD-TC-019867.step2.void-return.json<br>TC-019875 → TD-TC-019875.step1.return.json, TD-TC-019875.step2.void-return.json<br>TC-019883 → TD-TC-019883.step1.return.json, TD-TC-019883.step2.void-return.json<br>TC-019968 → TD-TC-019968.json<br>TC-019969 → TD-TC-019969.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019485** (BR19_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-019485.step1.purchase.json`, `TD-TC-019485.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-019485.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-019484`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened both steps: an Accel PIN debit purchase (EncryptedPINBlockData present) sends Appendix E financial Card Type 011 'Debit checking'; no rule found that requires 020 Credit here (ELEM-A-RULE-085 is only for signature-debit-eligible transactions), so this is not a second broken rule.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `e9404e57`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019484** (BR19_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-019484.step1.purchase.json`, `TD-TC-019484.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-019484.step1.purchase.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 (Card Type 011 = Debit checking, PIN block sent)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened both steps: an Accel PIN debit purchase (EncryptedPINBlockData present) sends Appendix E financial Card Type 011 'Debit checking'; no rule found that requires 020 Credit here (ELEM-A-RULE-085 is only for signature-debit-eligible transactions), so this is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-019510`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened TC-019510 and its TD; ATL105 2026-3 PDF p.95 (10-18) section 10.2.2 lists the POS transactions supported for debit card processing and Mail/Phone Reversal is not among them, so the 'not supported' premise rests on ATL105 text.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `3d5e5482`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019510** (BR19_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Accel Debit card (transaction not supported) → declined<br>**File:** `TD-TC-019510.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on an Accel Debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened TC-019510 and its TD; ATL105 2026-3 PDF p.95 (10-18) section 10.2.2 lists the POS transactions supported for debit card processing and Mail/Phone Reversal is not among them, so the 'not supported' premise rests on ATL105 text.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-019468`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened both steps and Appendix E (code E-2b 011 = Debit checking, Debit): a PIN debit purchase on an Accel Debit card uses a valid debit Card Type; no rule found requiring 020 Credit (ELEM-A-RULE-085 covers only signature-debit-eligible transactions).<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `381d7d95`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019468** (BR19_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-019468.step1.purchase.json`, `TD-TC-019468.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-019468.step1.purchase.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 (Card Type 011 = Debit checking, PIN block sent)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened both steps and Appendix E (code E-2b 011 = Debit checking, Debit): a PIN debit purchase on an Accel Debit card uses a valid debit Card Type; no rule found requiring 020 Credit (ELEM-A-RULE-085 covers only signature-debit-eligible transactions).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-019967`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened TD-TC-019967.json: the test's objective is omission of Segment 100 (only Seg 111 sent), so there is no 'different terminal' at all (precedent: C-07 on a Segment 100 omission test → REJECTED).<br><br>**Conclusion:** n/a<br><br>**Recorded review:** `f1b7c54f`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/accel_debit/Accel_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-019967** (BR19_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-019967.json`, status `ready`<br><br>**Step 1: What the TC carries.** `TD-TC-019967.json → Seg 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `None (Segment 100 omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-019967.json: the test's objective is omission of Segment 100 (only Seg 111 sent), so there is no 'different terminal' at all (precedent: C-07 on a Segment 100 omission test → REJECTED).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a

</td>
</tr>
</tbody>
</table>
