# Run Set 30-11-2026: Defect Sheet (STAR Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/star_debit/test_cases/test_cases.jsonl>) (447 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/star_debit/test_data>) (767 files)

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

**Main:** `atl105-full-generated-1f7559092f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `star_debit:main:20261201-155424-c399bb` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 446 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [STAR_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md>) · easy-read: [STAR_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md>)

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

12-20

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

21-23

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (8 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

12-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

21-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

2 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `star_debit@20261201-155424-c399bb`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**18 TCs** (Main)<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json<br>TC-015851 → TD-TC-015851.step1.auth-only.json, TD-TC-015851.step2.totals.json<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015872 → TD-TC-015872.step1.auth-only.json, TD-TC-015872.step2.totals.json<br>TC-015889 → TD-TC-015889.step1.auth-only.json, TD-TC-015889.step2.completion.json, TD-TC-015889.step3.totals.json<br>TC-015890 → TD-TC-015890.step1.auth-only.json, TD-TC-015890.step2.totals.json<br>TC-015906 → TD-TC-015906.step1.auth-only.json, TD-TC-015906.step2.completion.json, TD-TC-015906.step3.totals.json<br>TC-015907 → TD-TC-015907.step1.auth-only.json, TD-TC-015907.step2.totals.json<br>TC-015923 → TD-TC-015923.step1.auth-only.json, TD-TC-015923.step2.completion.json, TD-TC-015923.step3.totals.json<br>TC-015924 → TD-TC-015924.step1.auth-only.json, TD-TC-015924.step2.totals.json<br>TC-015940 → TD-TC-015940.step1.auth-only.json, TD-TC-015940.step2.completion.json, TD-TC-015940.step3.totals.json<br>TC-015941 → TD-TC-015941.step1.auth-only.json, TD-TC-015941.step2.totals.json<br>TC-015950 → TD-TC-015950.step1.return.json, TD-TC-015950.step2.void-return.json, TD-TC-015950.step3.totals.json<br>TC-015960 → TD-TC-015960.step1.return.json, TD-TC-015960.step2.void-return.json, TD-TC-015960.step3.totals.json<br>TC-015969 → TD-TC-015969.step1.return.json, TD-TC-015969.step2.void-return.json, TD-TC-015969.step3.totals.json<br>TC-015977 → TD-TC-015977.step1.return.json, TD-TC-015977.step2.void-return.json, TD-TC-015977.step3.totals.json<br>TC-015985 → TD-TC-015985.step1.return.json, TD-TC-015985.step2.void-return.json, TD-TC-015985.step3.totals.json<br>TC-015993 → TD-TC-015993.step1.return.json, TD-TC-015993.step2.void-return.json, TD-TC-015993.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-015850.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5533718868105000`**<br>• **Card Discretionary Block Data** = **`29072010457911223210`**<br>• **Encrypted PIN Block Data** = **`FB0F5B495F30E192664AE58B49F91F1B3BE1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`158501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015850.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533718868105000`**<br>• **Card Discretionary Block Data** = **`2907`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`158501`**<br>• **Approval Number** = **`MR95Q3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-015850.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DJOOK30I`**<br>• **Software Version** = **`W43SOZ3V`**<br>• **Firmware Version** = **`IRMVHXS5`**<br>• **Sequence Number** = **`158502`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-015850.step3.totals.json line 5](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015850.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**126 TCs** (Main)<br>TC-015591 → TD-TC-015591.step1.purchase.json, TD-TC-015591.step2.reversal.json<br>TC-015592 → TD-TC-015592.step1.purchase.json, TD-TC-015592.step2.timeout-reversal.json<br>TC-015593 → TD-TC-015593.step1.purchase.json, TD-TC-015593.step2.timeout-reversal.json<br>TC-015594 → TD-TC-015594.step1.purchase.json, TD-TC-015594.step2.timeout-reversal.json<br>TC-015599 → TD-TC-015599.step1.purchase.json, TD-TC-015599.step2.timeout-reversal.json, TD-TC-015599.step3.timeout-reversal.json<br>TC-015600 → TD-TC-015600.step1.purchase.json, TD-TC-015600.step2.timeout-reversal.json<br>TC-015616 → TD-TC-015616.json<br>TC-015633 → TD-TC-015633.step1.purchase.json, TD-TC-015633.step2.reversal.json<br>TC-015634 → TD-TC-015634.step1.purchase.json, TD-TC-015634.step2.reversal.json<br>TC-015635 → TD-TC-015635.step1.purchase.json, TD-TC-015635.step2.timeout-reversal.json<br>TC-015636 → TD-TC-015636.step1.purchase.json, TD-TC-015636.step2.timeout-reversal.json<br>TC-015637 → TD-TC-015637.step1.purchase.json, TD-TC-015637.step2.timeout-reversal.json<br>TC-015643 → TD-TC-015643.step1.purchase.json, TD-TC-015643.step2.timeout-reversal.json, TD-TC-015643.step3.timeout-reversal.json<br>TC-015644 → TD-TC-015644.step1.purchase.json, TD-TC-015644.step2.timeout-reversal.json<br>TC-015670 → TD-TC-015670.step1.purchase.json, TD-TC-015670.step2.reversal.json<br>TC-015671 → TD-TC-015671.step1.purchase.json, TD-TC-015671.step2.reversal.json<br>TC-015672 → TD-TC-015672.step1.purchase.json, TD-TC-015672.step2.timeout-reversal.json<br>TC-015673 → TD-TC-015673.step1.purchase.json, TD-TC-015673.step2.timeout-reversal.json<br>TC-015674 → TD-TC-015674.step1.purchase.json, TD-TC-015674.step2.timeout-reversal.json<br>TC-015679 → TD-TC-015679.step1.purchase.json, TD-TC-015679.step2.timeout-reversal.json, TD-TC-015679.step3.timeout-reversal.json<br>TC-015680 → TD-TC-015680.step1.purchase.json, TD-TC-015680.step2.timeout-reversal.json<br>TC-015705 → TD-TC-015705.step1.purchase.json, TD-TC-015705.step2.reversal.json<br>TC-015706 → TD-TC-015706.step1.purchase.json, TD-TC-015706.step2.reversal.json<br>TC-015707 → TD-TC-015707.step1.purchase.json, TD-TC-015707.step2.timeout-reversal.json<br>TC-015708 → TD-TC-015708.step1.purchase.json, TD-TC-015708.step2.timeout-reversal.json<br>TC-015709 → TD-TC-015709.step1.purchase.json, TD-TC-015709.step2.timeout-reversal.json<br>TC-015714 → TD-TC-015714.step1.purchase.json, TD-TC-015714.step2.timeout-reversal.json, TD-TC-015714.step3.timeout-reversal.json<br>TC-015715 → TD-TC-015715.step1.purchase.json, TD-TC-015715.step2.timeout-reversal.json<br>TC-015740 → TD-TC-015740.step1.purchase.json, TD-TC-015740.step2.reversal.json<br>TC-015741 → TD-TC-015741.step1.purchase.json, TD-TC-015741.step2.reversal.json<br>TC-015742 → TD-TC-015742.step1.purchase.json, TD-TC-015742.step2.timeout-reversal.json<br>TC-015743 → TD-TC-015743.step1.purchase.json, TD-TC-015743.step2.timeout-reversal.json<br>TC-015744 → TD-TC-015744.step1.purchase.json, TD-TC-015744.step2.timeout-reversal.json<br>TC-015749 → TD-TC-015749.step1.purchase.json, TD-TC-015749.step2.timeout-reversal.json, TD-TC-015749.step3.timeout-reversal.json<br>TC-015750 → TD-TC-015750.step1.purchase.json, TD-TC-015750.step2.timeout-reversal.json<br>TC-015775 → TD-TC-015775.step1.purchase.json, TD-TC-015775.step2.reversal.json<br>TC-015776 → TD-TC-015776.step1.purchase.json, TD-TC-015776.step2.reversal.json<br>TC-015777 → TD-TC-015777.step1.purchase.json, TD-TC-015777.step2.timeout-reversal.json<br>TC-015778 → TD-TC-015778.step1.purchase.json, TD-TC-015778.step2.timeout-reversal.json<br>TC-015779 → TD-TC-015779.step1.purchase.json, TD-TC-015779.step2.timeout-reversal.json<br>TC-015784 → TD-TC-015784.step1.purchase.json, TD-TC-015784.step2.timeout-reversal.json, TD-TC-015784.step3.timeout-reversal.json<br>TC-015785 → TD-TC-015785.step1.purchase.json, TD-TC-015785.step2.timeout-reversal.json<br>TC-015812 → TD-TC-015812.step1.purchase.json, TD-TC-015812.step2.reversal.json<br>TC-015813 → TD-TC-015813.step1.purchase.json, TD-TC-015813.step2.reversal.json<br>TC-015814 → TD-TC-015814.step1.purchase.json, TD-TC-015814.step2.timeout-reversal.json<br>TC-015815 → TD-TC-015815.step1.purchase.json, TD-TC-015815.step2.timeout-reversal.json<br>TC-015816 → TD-TC-015816.step1.purchase.json, TD-TC-015816.step2.timeout-reversal.json<br>TC-015821 → TD-TC-015821.step1.purchase.json, TD-TC-015821.step2.timeout-reversal.json, TD-TC-015821.step3.timeout-reversal.json<br>TC-015822 → TD-TC-015822.step1.purchase.json, TD-TC-015822.step2.timeout-reversal.json<br>TC-015836 → TD-TC-015836.step1.auth-only.json, TD-TC-015836.step2.cancellation.json<br>TC-015837 → TD-TC-015837.step1.auth-only.json, TD-TC-015837.step2.cancellation.json<br>TC-015838 → TD-TC-015838.step1.auth-only.json, TD-TC-015838.step2.completion.json<br>TC-015839 → TD-TC-015839.step1.auth-only.json, TD-TC-015839.step2.completion.json<br>TC-015848 → TD-TC-015848.step1.auth-only.json, TD-TC-015848.step2.cancellation.json, TD-TC-015848.step3.cancellation.json<br>TC-015853 → TD-TC-015853.step1.auth-only.json, TD-TC-015853.step2.completion.json<br>TC-015855 → TD-TC-015855.json<br>TC-015857 → TD-TC-015857.step1.auth-only.json, TD-TC-015857.step2.cancellation.json<br>TC-015858 → TD-TC-015858.step1.auth-only.json, TD-TC-015858.step2.cancellation.json<br>TC-015859 → TD-TC-015859.step1.auth-only.json, TD-TC-015859.step2.completion.json<br>TC-015860 → TD-TC-015860.step1.auth-only.json, TD-TC-015860.step2.completion.json<br>TC-015869 → TD-TC-015869.step1.auth-only.json, TD-TC-015869.step2.cancellation.json, TD-TC-015869.step3.cancellation.json<br>TC-015874 → TD-TC-015874.step1.auth-only.json, TD-TC-015874.step2.completion.json<br>TC-015877 → TD-TC-015877.step1.auth-only.json, TD-TC-015877.step2.cancellation.json<br>TC-015878 → TD-TC-015878.step1.auth-only.json, TD-TC-015878.step2.cancellation.json<br>TC-015879 → TD-TC-015879.step1.auth-only.json, TD-TC-015879.step2.completion.json<br>TC-015880 → TD-TC-015880.step1.auth-only.json, TD-TC-015880.step2.completion.json<br>TC-015887 → TD-TC-015887.step1.auth-only.json, TD-TC-015887.step2.cancellation.json, TD-TC-015887.step3.cancellation.json<br>TC-015891 → TD-TC-015891.step1.auth-only.json, TD-TC-015891.step2.completion.json<br>TC-015894 → TD-TC-015894.step1.auth-only.json, TD-TC-015894.step2.cancellation.json<br>TC-015895 → TD-TC-015895.step1.auth-only.json, TD-TC-015895.step2.cancellation.json<br>TC-015896 → TD-TC-015896.step1.auth-only.json, TD-TC-015896.step2.completion.json<br>TC-015897 → TD-TC-015897.step1.auth-only.json, TD-TC-015897.step2.completion.json<br>TC-015904 → TD-TC-015904.step1.auth-only.json, TD-TC-015904.step2.cancellation.json, TD-TC-015904.step3.cancellation.json<br>TC-015908 → TD-TC-015908.step1.auth-only.json, TD-TC-015908.step2.completion.json<br>TC-015911 → TD-TC-015911.step1.auth-only.json, TD-TC-015911.step2.cancellation.json<br>TC-015912 → TD-TC-015912.step1.auth-only.json, TD-TC-015912.step2.cancellation.json<br>TC-015913 → TD-TC-015913.step1.auth-only.json, TD-TC-015913.step2.completion.json<br>TC-015914 → TD-TC-015914.step1.auth-only.json, TD-TC-015914.step2.completion.json<br>TC-015921 → TD-TC-015921.step1.auth-only.json, TD-TC-015921.step2.cancellation.json, TD-TC-015921.step3.cancellation.json<br>TC-015925 → TD-TC-015925.step1.auth-only.json, TD-TC-015925.step2.completion.json<br>TC-015928 → TD-TC-015928.step1.auth-only.json, TD-TC-015928.step2.cancellation.json<br>TC-015929 → TD-TC-015929.step1.auth-only.json, TD-TC-015929.step2.cancellation.json<br>TC-015930 → TD-TC-015930.step1.auth-only.json, TD-TC-015930.step2.completion.json<br>TC-015931 → TD-TC-015931.step1.auth-only.json, TD-TC-015931.step2.completion.json<br>TC-015938 → TD-TC-015938.step1.auth-only.json, TD-TC-015938.step2.cancellation.json, TD-TC-015938.step3.cancellation.json<br>TC-015942 → TD-TC-015942.step1.auth-only.json, TD-TC-015942.step2.completion.json<br>TC-015946 → TD-TC-015946.step1.return.json, TD-TC-015946.step2.void-return.json<br>TC-015947 → TD-TC-015947.step1.return.json, TD-TC-015947.step2.void-return.json<br>TC-015949 → TD-TC-015949.step1.return.json, TD-TC-015949.step2.void-return.json, TD-TC-015949.step3.void-return.json<br>TC-015954 → TD-TC-015954.json<br>TC-015956 → TD-TC-015956.step1.return.json, TD-TC-015956.step2.void-return.json<br>TC-015957 → TD-TC-015957.step1.return.json, TD-TC-015957.step2.void-return.json<br>TC-015959 → TD-TC-015959.step1.return.json, TD-TC-015959.step2.void-return.json, TD-TC-015959.step3.void-return.json<br>TC-015965 → TD-TC-015965.step1.return.json, TD-TC-015965.step2.void-return.json<br>TC-015966 → TD-TC-015966.step1.return.json, TD-TC-015966.step2.void-return.json<br>TC-015968 → TD-TC-015968.step1.return.json, TD-TC-015968.step2.void-return.json, TD-TC-015968.step3.void-return.json<br>TC-015973 → TD-TC-015973.step1.return.json, TD-TC-015973.step2.void-return.json<br>TC-015974 → TD-TC-015974.step1.return.json, TD-TC-015974.step2.void-return.json<br>TC-015976 → TD-TC-015976.step1.return.json, TD-TC-015976.step2.void-return.json, TD-TC-015976.step3.void-return.json<br>TC-015981 → TD-TC-015981.step1.return.json, TD-TC-015981.step2.void-return.json<br>TC-015982 → TD-TC-015982.step1.return.json, TD-TC-015982.step2.void-return.json<br>TC-015984 → TD-TC-015984.step1.return.json, TD-TC-015984.step2.void-return.json, TD-TC-015984.step3.void-return.json<br>TC-015989 → TD-TC-015989.step1.return.json, TD-TC-015989.step2.void-return.json<br>TC-015990 → TD-TC-015990.step1.return.json, TD-TC-015990.step2.void-return.json<br>TC-015992 → TD-TC-015992.step1.return.json, TD-TC-015992.step2.void-return.json, TD-TC-015992.step3.void-return.json<br>TC-016000 → TD-TC-016000.json<br>TC-016030 → TD-TC-016030.step1.purchase.json, TD-TC-016030.step2.reversal.json, TD-TC-016030.step3.reversal.json<br>TC-016033 → TD-TC-016033.step1.purchase.json, TD-TC-016033.step2.reversal.json, TD-TC-016033.step3.reversal.json<br>TC-016036 → TD-TC-016036.step1.purchase.json, TD-TC-016036.step2.reversal.json, TD-TC-016036.step3.reversal.json<br>TC-016038 → TD-TC-016038.step1.purchase.json, TD-TC-016038.step2.reversal.json, TD-TC-016038.step3.reversal.json<br>TC-016040 → TD-TC-016040.step1.purchase.json, TD-TC-016040.step2.reversal.json, TD-TC-016040.step3.reversal.json<br>TC-016042 → TD-TC-016042.step1.purchase.json, TD-TC-016042.step2.reversal.json, TD-TC-016042.step3.reversal.json<br>TC-016067 → TD-TC-016067.json<br>TC-016068 → TD-TC-016068.json<br>TC-016069 → TD-TC-016069.json<br>TC-016070 → TD-TC-016070.json<br>TC-016071 → TD-TC-016071.json<br>TC-016072 → TD-TC-016072.json<br>TC-016073 → TD-TC-016073.json<br>TC-016075 → TD-TC-016075.json<br>TC-016076 → TD-TC-016076.json<br>TC-016077 → TD-TC-016077.json<br>TC-016078 → TD-TC-016078.json<br>TC-016079 → TD-TC-016079.json<br>TC-016080 → TD-TC-016080.json<br>TC-016081 → TD-TC-016081.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-015590.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015591** (BR10_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-015591.step1.purchase.json`, `TD-TC-015591.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015591.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5567717492113371`**<br>• **Card Discretionary Block Data** = **`30122012505337350210`**<br>• **Encrypted PIN Block Data** = **`33DCE4A8445259C0163FCC8F66898D12C0E4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015591.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5567717492113371`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155911`**<br>• **Approval Number** = **`F86D6K`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-015591.step1.purchase.json line 10](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015591.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**14 TCs** (Main)<br>TC-015775 → TD-TC-015775.step1.purchase.json, TD-TC-015775.step2.reversal.json<br>TC-015776 → TD-TC-015776.step1.purchase.json, TD-TC-015776.step2.reversal.json<br>TC-015777 → TD-TC-015777.step1.purchase.json, TD-TC-015777.step2.timeout-reversal.json<br>TC-015778 → TD-TC-015778.step1.purchase.json, TD-TC-015778.step2.timeout-reversal.json<br>TC-015779 → TD-TC-015779.step1.purchase.json, TD-TC-015779.step2.timeout-reversal.json<br>TC-015784 → TD-TC-015784.step1.purchase.json, TD-TC-015784.step2.timeout-reversal.json, TD-TC-015784.step3.timeout-reversal.json<br>TC-015785 → TD-TC-015785.step1.purchase.json, TD-TC-015785.step2.timeout-reversal.json<br>TC-015855 → TD-TC-015855.json<br>TC-015954 → TD-TC-015954.json<br>TC-016000 → TD-TC-016000.json<br>TC-016067 → TD-TC-016067.json<br>TC-016069 → TD-TC-016069.json<br>TC-016071 → TD-TC-016071.json<br>TC-016075 → TD-TC-016075.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015775** (BR10_TS6_TC15)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015775.step1.purchase.json`, `TD-TC-015775.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015775.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5564445972388890`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Encrypted PIN Block Data** = **`867C00081365FD31A6001FD11EC6C946DC90`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`157751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-015775.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5564445972388890`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`36ENQT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-015775.step1.purchase.json line 27](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015775.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-016067 → TD-TC-016067.json<br>TC-016069 → TD-TC-016069.json<br>TC-016071 → TD-TC-016071.json<br>TC-016075 → TD-TC-016075.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016067** (BR10_TS6_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined"*<br>**Goal:** Required field Sequence Number omitted<br>**File:** `TD-TC-016067.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `102`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567516176026085`**<br>• **Card Discretionary Block Data** = **`1032`**<br>• **Encrypted PIN Block Data** = **`171E2C17DEF63A90303F273A5E7635A24C44`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-016067.json line 27](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-016067.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-016069 → TD-TC-016069.json<br>TC-016070 → TD-TC-016070.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016069** (BR10_TS6_TC2)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined"*<br>**Goal:** Required field Account Number omitted<br>**File:** `TD-TC-016069.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Encrypted PIN Block Data** = **`FE5D3BE8FD94F0978333EEC2B83FB6D743E4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160691`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-016069.json line 14](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-016069.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber, CardDiscretionaryBlockData` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**318 TCs** (Main)<br>TC-015575 → TD-TC-015575.json<br>TC-015576 → TD-TC-015576.json<br>TC-015577 → TD-TC-015577.json<br>TC-015578 → TD-TC-015578.json<br>TC-015579 → TD-TC-015579.json<br>TC-015580 → TD-TC-015580.json<br>TC-015581 → TD-TC-015581.json<br>TC-015582 → TD-TC-015582.json<br>TC-015583 → TD-TC-015583.json<br>TC-015584 → TD-TC-015584.json<br>TC-015585 → TD-TC-015585.json<br>TC-015586 → TD-TC-015586.json<br>TC-015587 → TD-TC-015587.json<br>TC-015588 → TD-TC-015588.json<br>TC-015589 → TD-TC-015589.json<br>TC-015595 → TD-TC-015595.json<br>TC-015596 → TD-TC-015596.json<br>TC-015597 → TD-TC-015597.step1.purchase.json, TD-TC-015597.step2.reversal.json<br>TC-015598 → TD-TC-015598.step1.purchase.json, TD-TC-015598.step2.timeout-reversal.json<br>TC-015601 → TD-TC-015601.step1.purchase.json, TD-TC-015601.step2.timeout-reversal.json<br>TC-015602 → TD-TC-015602.step1.purchase.json, TD-TC-015602.step2.timeout-reversal.json<br>TC-015603 → TD-TC-015603.step1.purchase.json, TD-TC-015603.step2.timeout-reversal.json, TD-TC-015603.step3.timeout-reversal.json, TD-TC-015603.step4.timeout-reversal.json<br>TC-015604 → TD-TC-015604.step1.purchase.json, TD-TC-015604.step2.reversal.json, TD-TC-015604.step3.totals.json<br>TC-015605 → TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json<br>TC-015606 → TD-TC-015606.json<br>TC-015607 → TD-TC-015607.json<br>TC-015608 → TD-TC-015608.json<br>TC-015609 → TD-TC-015609.json<br>TC-015610 → TD-TC-015610.json<br>TC-015611 → TD-TC-015611.json<br>TC-015613 → TD-TC-015613.json<br>TC-015614 → TD-TC-015614.json<br>TC-015615 → TD-TC-015615.json<br>TC-015617 → TD-TC-015617.json<br>TC-015618 → TD-TC-015618.json<br>TC-015619 → TD-TC-015619.json<br>TC-015620 → TD-TC-015620.json<br>TC-015621 → TD-TC-015621.json<br>TC-015622 → TD-TC-015622.json<br>TC-015623 → TD-TC-015623.json<br>TC-015624 → TD-TC-015624.json<br>TC-015625 → TD-TC-015625.json<br>TC-015626 → TD-TC-015626.json<br>TC-015627 → TD-TC-015627.json<br>TC-015628 → TD-TC-015628.json<br>TC-015629 → TD-TC-015629.json<br>TC-015630 → TD-TC-015630.json<br>TC-015631 → TD-TC-015631.json<br>TC-015632 → TD-TC-015632.json<br>TC-015638 → TD-TC-015638.json<br>TC-015639 → TD-TC-015639.json<br>TC-015640 → TD-TC-015640.json<br>TC-015641 → TD-TC-015641.step1.purchase.json, TD-TC-015641.step2.reversal.json<br>TC-015642 → TD-TC-015642.step1.purchase.json, TD-TC-015642.step2.timeout-reversal.json<br>TC-015645 → TD-TC-015645.step1.purchase.json, TD-TC-015645.step2.timeout-reversal.json<br>TC-015646 → TD-TC-015646.step1.purchase.json, TD-TC-015646.step2.timeout-reversal.json<br>TC-015647 → TD-TC-015647.step1.purchase.json, TD-TC-015647.step2.timeout-reversal.json, TD-TC-015647.step3.timeout-reversal.json, TD-TC-015647.step4.timeout-reversal.json<br>TC-015648 → TD-TC-015648.step1.purchase.json, TD-TC-015648.step2.reversal.json, TD-TC-015648.step3.totals.json<br>TC-015649 → TD-TC-015649.step1.purchase.json, TD-TC-015649.step2.totals.json<br>TC-015650 → TD-TC-015650.json<br>TC-015651 → TD-TC-015651.json<br>TC-015652 → TD-TC-015652.json<br>TC-015653 → TD-TC-015653.json<br>TC-015655 → TD-TC-015655.json<br>TC-015656 → TD-TC-015656.json<br>TC-015658 → TD-TC-015658.json<br>TC-015659 → TD-TC-015659.json<br>TC-015660 → TD-TC-015660.json<br>TC-015661 → TD-TC-015661.json<br>TC-015662 → TD-TC-015662.json<br>TC-015664 → TD-TC-015664.json<br>TC-015665 → TD-TC-015665.json<br>TC-015666 → TD-TC-015666.json<br>TC-015667 → TD-TC-015667.json<br>TC-015675 → TD-TC-015675.json<br>TC-015676 → TD-TC-015676.json<br>TC-015677 → TD-TC-015677.step1.purchase.json, TD-TC-015677.step2.reversal.json<br>TC-015678 → TD-TC-015678.step1.purchase.json, TD-TC-015678.step2.timeout-reversal.json<br>TC-015681 → TD-TC-015681.step1.purchase.json, TD-TC-015681.step2.timeout-reversal.json<br>TC-015682 → TD-TC-015682.step1.purchase.json, TD-TC-015682.step2.timeout-reversal.json<br>TC-015683 → TD-TC-015683.step1.purchase.json, TD-TC-015683.step2.timeout-reversal.json, TD-TC-015683.step3.timeout-reversal.json, TD-TC-015683.step4.timeout-reversal.json<br>TC-015684 → TD-TC-015684.step1.purchase.json, TD-TC-015684.step2.reversal.json, TD-TC-015684.step3.totals.json<br>TC-015685 → TD-TC-015685.step1.purchase.json, TD-TC-015685.step2.totals.json<br>TC-015687 → TD-TC-015687.json<br>TC-015688 → TD-TC-015688.json<br>TC-015691 → TD-TC-015691.json<br>TC-015693 → TD-TC-015693.json<br>TC-015694 → TD-TC-015694.json<br>TC-015695 → TD-TC-015695.json<br>TC-015696 → TD-TC-015696.json<br>TC-015697 → TD-TC-015697.json<br>TC-015699 → TD-TC-015699.json<br>TC-015700 → TD-TC-015700.json<br>TC-015701 → TD-TC-015701.json<br>TC-015702 → TD-TC-015702.json<br>TC-015710 → TD-TC-015710.json<br>TC-015711 → TD-TC-015711.json<br>TC-015712 → TD-TC-015712.step1.purchase.json, TD-TC-015712.step2.reversal.json<br>TC-015713 → TD-TC-015713.step1.purchase.json, TD-TC-015713.step2.timeout-reversal.json<br>TC-015716 → TD-TC-015716.step1.purchase.json, TD-TC-015716.step2.timeout-reversal.json<br>TC-015717 → TD-TC-015717.step1.purchase.json, TD-TC-015717.step2.timeout-reversal.json<br>TC-015718 → TD-TC-015718.step1.purchase.json, TD-TC-015718.step2.timeout-reversal.json, TD-TC-015718.step3.timeout-reversal.json, TD-TC-015718.step4.timeout-reversal.json<br>TC-015719 → TD-TC-015719.step1.purchase.json, TD-TC-015719.step2.reversal.json, TD-TC-015719.step3.totals.json<br>TC-015720 → TD-TC-015720.step1.purchase.json, TD-TC-015720.step2.totals.json<br>TC-015722 → TD-TC-015722.json<br>TC-015723 → TD-TC-015723.json<br>TC-015726 → TD-TC-015726.json<br>TC-015728 → TD-TC-015728.json<br>TC-015729 → TD-TC-015729.json<br>TC-015730 → TD-TC-015730.json<br>TC-015731 → TD-TC-015731.json<br>TC-015732 → TD-TC-015732.json<br>TC-015734 → TD-TC-015734.json<br>TC-015735 → TD-TC-015735.json<br>TC-015736 → TD-TC-015736.json<br>TC-015737 → TD-TC-015737.json<br>TC-015745 → TD-TC-015745.json<br>TC-015746 → TD-TC-015746.json<br>TC-015747 → TD-TC-015747.step1.purchase.json, TD-TC-015747.step2.reversal.json<br>TC-015748 → TD-TC-015748.step1.purchase.json, TD-TC-015748.step2.timeout-reversal.json<br>TC-015751 → TD-TC-015751.step1.purchase.json, TD-TC-015751.step2.timeout-reversal.json<br>TC-015752 → TD-TC-015752.step1.purchase.json, TD-TC-015752.step2.timeout-reversal.json<br>TC-015753 → TD-TC-015753.step1.purchase.json, TD-TC-015753.step2.timeout-reversal.json, TD-TC-015753.step3.timeout-reversal.json, TD-TC-015753.step4.timeout-reversal.json<br>TC-015754 → TD-TC-015754.step1.purchase.json, TD-TC-015754.step2.reversal.json, TD-TC-015754.step3.totals.json<br>TC-015755 → TD-TC-015755.step1.purchase.json, TD-TC-015755.step2.totals.json<br>TC-015757 → TD-TC-015757.json<br>TC-015758 → TD-TC-015758.json<br>TC-015761 → TD-TC-015761.json<br>TC-015763 → TD-TC-015763.json<br>TC-015764 → TD-TC-015764.json<br>TC-015765 → TD-TC-015765.json<br>TC-015766 → TD-TC-015766.json<br>TC-015767 → TD-TC-015767.json<br>TC-015769 → TD-TC-015769.json<br>TC-015770 → TD-TC-015770.json<br>TC-015771 → TD-TC-015771.json<br>TC-015772 → TD-TC-015772.json<br>TC-015780 → TD-TC-015780.json<br>TC-015781 → TD-TC-015781.json<br>TC-015782 → TD-TC-015782.step1.purchase.json, TD-TC-015782.step2.reversal.json<br>TC-015783 → TD-TC-015783.step1.purchase.json, TD-TC-015783.step2.timeout-reversal.json<br>TC-015786 → TD-TC-015786.step1.purchase.json, TD-TC-015786.step2.timeout-reversal.json<br>TC-015787 → TD-TC-015787.step1.purchase.json, TD-TC-015787.step2.timeout-reversal.json<br>TC-015788 → TD-TC-015788.step1.purchase.json, TD-TC-015788.step2.timeout-reversal.json, TD-TC-015788.step3.timeout-reversal.json, TD-TC-015788.step4.timeout-reversal.json<br>TC-015789 → TD-TC-015789.step1.purchase.json, TD-TC-015789.step2.reversal.json, TD-TC-015789.step3.totals.json<br>TC-015790 → TD-TC-015790.step1.purchase.json, TD-TC-015790.step2.totals.json<br>TC-015791 → TD-TC-015791.json<br>TC-015792 → TD-TC-015792.json<br>TC-015796 → TD-TC-015796.json<br>TC-015797 → TD-TC-015797.json<br>TC-015798 → TD-TC-015798.json<br>TC-015800 → TD-TC-015800.json<br>TC-015801 → TD-TC-015801.json<br>TC-015802 → TD-TC-015802.json<br>TC-015803 → TD-TC-015803.json<br>TC-015804 → TD-TC-015804.json<br>TC-015806 → TD-TC-015806.json<br>TC-015807 → TD-TC-015807.json<br>TC-015808 → TD-TC-015808.json<br>TC-015809 → TD-TC-015809.json<br>TC-015817 → TD-TC-015817.json<br>TC-015818 → TD-TC-015818.json<br>TC-015819 → TD-TC-015819.step1.purchase.json, TD-TC-015819.step2.reversal.json<br>TC-015820 → TD-TC-015820.step1.purchase.json, TD-TC-015820.step2.timeout-reversal.json<br>TC-015823 → TD-TC-015823.step1.purchase.json, TD-TC-015823.step2.timeout-reversal.json<br>TC-015824 → TD-TC-015824.step1.purchase.json, TD-TC-015824.step2.timeout-reversal.json<br>TC-015825 → TD-TC-015825.step1.purchase.json, TD-TC-015825.step2.timeout-reversal.json, TD-TC-015825.step3.timeout-reversal.json, TD-TC-015825.step4.timeout-reversal.json<br>TC-015826 → TD-TC-015826.step1.purchase.json, TD-TC-015826.step2.reversal.json, TD-TC-015826.step3.totals.json<br>TC-015827 → TD-TC-015827.step1.purchase.json, TD-TC-015827.step2.totals.json<br>TC-015829 → TD-TC-015829.json<br>TC-015830 → TD-TC-015830.json<br>TC-015833 → TD-TC-015833.step1.auth-only.json, TD-TC-015833.step2.cancellation.json<br>TC-015834 → TD-TC-015834.step1.auth-only.json, TD-TC-015834.step2.completion.json<br>TC-015835 → TD-TC-015835.json<br>TC-015840 → TD-TC-015840.step1.auth-only.json, TD-TC-015840.step2.cancellation.json<br>TC-015841 → TD-TC-015841.step1.auth-only.json, TD-TC-015841.step2.completion.json<br>TC-015842 → TD-TC-015842.step1.auth-only.json, TD-TC-015842.step2.completion.json, TD-TC-015842.step3.reversal.json<br>TC-015843 → TD-TC-015843.step1.auth-only.json, TD-TC-015843.step2.completion.json, TD-TC-015843.step3.timeout-reversal.json<br>TC-015844 → TD-TC-015844.step1.auth-only.json, TD-TC-015844.step2.completion.json<br>TC-015845 → TD-TC-015845.step1.auth-only.json, TD-TC-015845.step2.completion.json<br>TC-015846 → TD-TC-015846.step1.auth-only.json, TD-TC-015846.step2.completion.json<br>TC-015847 → TD-TC-015847.step1.auth-only.json, TD-TC-015847.step2.completion.json<br>TC-015849 → TD-TC-015849.step1.auth-only.json, TD-TC-015849.step2.cancellation.json, TD-TC-015849.step3.totals.json<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json<br>TC-015851 → TD-TC-015851.step1.auth-only.json, TD-TC-015851.step2.totals.json<br>TC-015852 → TD-TC-015852.json<br>TC-015856 → TD-TC-015856.json<br>TC-015861 → TD-TC-015861.step1.auth-only.json, TD-TC-015861.step2.cancellation.json<br>TC-015862 → TD-TC-015862.step1.auth-only.json, TD-TC-015862.step2.completion.json<br>TC-015863 → TD-TC-015863.step1.auth-only.json, TD-TC-015863.step2.completion.json, TD-TC-015863.step3.reversal.json<br>TC-015864 → TD-TC-015864.step1.auth-only.json, TD-TC-015864.step2.completion.json, TD-TC-015864.step3.timeout-reversal.json<br>TC-015865 → TD-TC-015865.step1.auth-only.json, TD-TC-015865.step2.completion.json<br>TC-015866 → TD-TC-015866.step1.auth-only.json, TD-TC-015866.step2.completion.json<br>TC-015867 → TD-TC-015867.step1.auth-only.json, TD-TC-015867.step2.completion.json<br>TC-015868 → TD-TC-015868.step1.auth-only.json, TD-TC-015868.step2.completion.json<br>TC-015870 → TD-TC-015870.step1.auth-only.json, TD-TC-015870.step2.cancellation.json, TD-TC-015870.step3.totals.json<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015872 → TD-TC-015872.step1.auth-only.json, TD-TC-015872.step2.totals.json<br>TC-015873 → TD-TC-015873.json<br>TC-015876 → TD-TC-015876.json<br>TC-015881 → TD-TC-015881.step1.auth-only.json, TD-TC-015881.step2.cancellation.json<br>TC-015882 → TD-TC-015882.step1.auth-only.json, TD-TC-015882.step2.completion.json<br>TC-015883 → TD-TC-015883.step1.auth-only.json, TD-TC-015883.step2.completion.json, TD-TC-015883.step3.reversal.json<br>TC-015884 → TD-TC-015884.step1.auth-only.json, TD-TC-015884.step2.completion.json, TD-TC-015884.step3.timeout-reversal.json<br>TC-015885 → TD-TC-015885.step1.auth-only.json, TD-TC-015885.step2.completion.json<br>TC-015886 → TD-TC-015886.step1.auth-only.json, TD-TC-015886.step2.completion.json<br>TC-015888 → TD-TC-015888.step1.auth-only.json, TD-TC-015888.step2.cancellation.json, TD-TC-015888.step3.totals.json<br>TC-015889 → TD-TC-015889.step1.auth-only.json, TD-TC-015889.step2.completion.json, TD-TC-015889.step3.totals.json<br>TC-015890 → TD-TC-015890.step1.auth-only.json, TD-TC-015890.step2.totals.json<br>TC-015893 → TD-TC-015893.json<br>TC-015898 → TD-TC-015898.step1.auth-only.json, TD-TC-015898.step2.cancellation.json<br>TC-015899 → TD-TC-015899.step1.auth-only.json, TD-TC-015899.step2.completion.json<br>TC-015900 → TD-TC-015900.step1.auth-only.json, TD-TC-015900.step2.completion.json, TD-TC-015900.step3.reversal.json<br>TC-015901 → TD-TC-015901.step1.auth-only.json, TD-TC-015901.step2.completion.json, TD-TC-015901.step3.timeout-reversal.json<br>TC-015902 → TD-TC-015902.step1.auth-only.json, TD-TC-015902.step2.completion.json<br>TC-015903 → TD-TC-015903.step1.auth-only.json, TD-TC-015903.step2.completion.json<br>TC-015905 → TD-TC-015905.step1.auth-only.json, TD-TC-015905.step2.cancellation.json, TD-TC-015905.step3.totals.json<br>TC-015906 → TD-TC-015906.step1.auth-only.json, TD-TC-015906.step2.completion.json, TD-TC-015906.step3.totals.json<br>TC-015907 → TD-TC-015907.step1.auth-only.json, TD-TC-015907.step2.totals.json<br>TC-015910 → TD-TC-015910.json<br>TC-015915 → TD-TC-015915.step1.auth-only.json, TD-TC-015915.step2.cancellation.json<br>TC-015916 → TD-TC-015916.step1.auth-only.json, TD-TC-015916.step2.completion.json<br>TC-015917 → TD-TC-015917.step1.auth-only.json, TD-TC-015917.step2.completion.json, TD-TC-015917.step3.reversal.json<br>TC-015918 → TD-TC-015918.step1.auth-only.json, TD-TC-015918.step2.completion.json, TD-TC-015918.step3.timeout-reversal.json<br>TC-015919 → TD-TC-015919.step1.auth-only.json, TD-TC-015919.step2.completion.json<br>TC-015920 → TD-TC-015920.step1.auth-only.json, TD-TC-015920.step2.completion.json<br>TC-015922 → TD-TC-015922.step1.auth-only.json, TD-TC-015922.step2.cancellation.json, TD-TC-015922.step3.totals.json<br>TC-015923 → TD-TC-015923.step1.auth-only.json, TD-TC-015923.step2.completion.json, TD-TC-015923.step3.totals.json<br>TC-015924 → TD-TC-015924.step1.auth-only.json, TD-TC-015924.step2.totals.json<br>TC-015927 → TD-TC-015927.json<br>TC-015932 → TD-TC-015932.step1.auth-only.json, TD-TC-015932.step2.cancellation.json<br>TC-015933 → TD-TC-015933.step1.auth-only.json, TD-TC-015933.step2.completion.json<br>TC-015934 → TD-TC-015934.step1.auth-only.json, TD-TC-015934.step2.completion.json, TD-TC-015934.step3.reversal.json<br>TC-015935 → TD-TC-015935.step1.auth-only.json, TD-TC-015935.step2.completion.json, TD-TC-015935.step3.timeout-reversal.json<br>TC-015936 → TD-TC-015936.step1.auth-only.json, TD-TC-015936.step2.completion.json<br>TC-015937 → TD-TC-015937.step1.auth-only.json, TD-TC-015937.step2.completion.json<br>TC-015939 → TD-TC-015939.step1.auth-only.json, TD-TC-015939.step2.cancellation.json, TD-TC-015939.step3.totals.json<br>TC-015940 → TD-TC-015940.step1.auth-only.json, TD-TC-015940.step2.completion.json, TD-TC-015940.step3.totals.json<br>TC-015941 → TD-TC-015941.step1.auth-only.json, TD-TC-015941.step2.totals.json<br>TC-015944 → TD-TC-015944.step1.return.json, TD-TC-015944.step2.void-return.json<br>TC-015945 → TD-TC-015945.json<br>TC-015948 → TD-TC-015948.step1.return.json, TD-TC-015948.step2.void-return.json<br>TC-015950 → TD-TC-015950.step1.return.json, TD-TC-015950.step2.void-return.json, TD-TC-015950.step3.totals.json<br>TC-015951 → TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json<br>TC-015952 → TD-TC-015952.json<br>TC-015955 → TD-TC-015955.json<br>TC-015958 → TD-TC-015958.step1.return.json, TD-TC-015958.step2.void-return.json<br>TC-015960 → TD-TC-015960.step1.return.json, TD-TC-015960.step2.void-return.json, TD-TC-015960.step3.totals.json<br>TC-015961 → TD-TC-015961.step1.return.json, TD-TC-015961.step2.totals.json<br>TC-015962 → TD-TC-015962.json<br>TC-015964 → TD-TC-015964.json<br>TC-015967 → TD-TC-015967.step1.return.json, TD-TC-015967.step2.void-return.json<br>TC-015969 → TD-TC-015969.step1.return.json, TD-TC-015969.step2.void-return.json, TD-TC-015969.step3.totals.json<br>TC-015970 → TD-TC-015970.step1.return.json, TD-TC-015970.step2.totals.json<br>TC-015972 → TD-TC-015972.json<br>TC-015975 → TD-TC-015975.step1.return.json, TD-TC-015975.step2.void-return.json<br>TC-015977 → TD-TC-015977.step1.return.json, TD-TC-015977.step2.void-return.json, TD-TC-015977.step3.totals.json<br>TC-015978 → TD-TC-015978.step1.return.json, TD-TC-015978.step2.totals.json<br>TC-015980 → TD-TC-015980.json<br>TC-015983 → TD-TC-015983.step1.return.json, TD-TC-015983.step2.void-return.json<br>TC-015985 → TD-TC-015985.step1.return.json, TD-TC-015985.step2.void-return.json, TD-TC-015985.step3.totals.json<br>TC-015986 → TD-TC-015986.step1.return.json, TD-TC-015986.step2.totals.json<br>TC-015988 → TD-TC-015988.json<br>TC-015991 → TD-TC-015991.step1.return.json, TD-TC-015991.step2.void-return.json<br>TC-015993 → TD-TC-015993.step1.return.json, TD-TC-015993.step2.void-return.json, TD-TC-015993.step3.totals.json<br>TC-015994 → TD-TC-015994.step1.return.json, TD-TC-015994.step2.totals.json<br>TC-015996 → TD-TC-015996.json<br>TC-015997 → TD-TC-015997.step1.balance-inquiry.json, TD-TC-015997.step2.totals.json<br>TC-015998 → TD-TC-015998.json<br>TC-016001 → TD-TC-016001.json<br>TC-016002 → TD-TC-016002.step1.balance-inquiry.json, TD-TC-016002.step2.totals.json<br>TC-016003 → TD-TC-016003.json<br>TC-016005 → TD-TC-016005.json<br>TC-016006 → TD-TC-016006.step1.balance-inquiry.json, TD-TC-016006.step2.totals.json<br>TC-016008 → TD-TC-016008.json<br>TC-016009 → TD-TC-016009.step1.balance-inquiry.json, TD-TC-016009.step2.totals.json<br>TC-016011 → TD-TC-016011.json<br>TC-016012 → TD-TC-016012.step1.balance-inquiry.json, TD-TC-016012.step2.totals.json<br>TC-016014 → TD-TC-016014.json<br>TC-016015 → TD-TC-016015.step1.balance-inquiry.json, TD-TC-016015.step2.totals.json<br>TC-016017 → TD-TC-016017.json<br>TC-016018 → TD-TC-016018.json<br>TC-016019 → TD-TC-016019.json<br>TC-016020 → TD-TC-016020.json<br>TC-016021 → TD-TC-016021.json<br>TC-016022 → TD-TC-016022.json<br>TC-016023 → TD-TC-016023.json<br>TC-016024 → TD-TC-016024.json<br>TC-016025 → TD-TC-016025.json<br>TC-016026 → TD-TC-016026.json<br>TC-016027 → TD-TC-016027.json<br>TC-016028 → TD-TC-016028.json<br>TC-016029 → TD-TC-016029.json<br>TC-016031 → TD-TC-016031.json<br>TC-016032 → TD-TC-016032.json<br>TC-016034 → TD-TC-016034.json<br>TC-016035 → TD-TC-016035.json<br>TC-016037 → TD-TC-016037.json<br>TC-016039 → TD-TC-016039.json<br>TC-016041 → TD-TC-016041.json<br>TC-016043 → TD-TC-016043.json<br>TC-016045 → TD-TC-016045.json<br>TC-016047 → TD-TC-016047.json<br>TC-016049 → TD-TC-016049.json<br>TC-016051 → TD-TC-016051.json<br>TC-016053 → TD-TC-016053.json<br>TC-016055 → TD-TC-016055.json<br>TC-016056 → TD-TC-016056.json<br>TC-016057 → TD-TC-016057.json<br>TC-016058 → TD-TC-016058.json<br>TC-016059 → TD-TC-016059.json<br>TC-016060 → TD-TC-016060.json<br>TC-016061 → TD-TC-016061.json<br>TC-016062 → TD-TC-016062.json<br>TC-016063 → TD-TC-016063.json<br>TC-016064 → TD-TC-016064.json<br>TC-016065 → TD-TC-016065.json<br>TC-016066 → TD-TC-016066.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-015574.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015575** (BR10_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015575.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5563530815396084`**<br>• **Card Discretionary Block Data** = **`30112010694027480210`**<br>• **Encrypted PIN Block Data** = **`250107F6633A3C1FB973E2C74DC7CBC26607`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-015575.json line 10](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015575.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**37 TCs** (Main)<br>TC-015605 → TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json<br>TC-015649 → TD-TC-015649.step1.purchase.json, TD-TC-015649.step2.totals.json<br>TC-015685 → TD-TC-015685.step1.purchase.json, TD-TC-015685.step2.totals.json<br>TC-015720 → TD-TC-015720.step1.purchase.json, TD-TC-015720.step2.totals.json<br>TC-015755 → TD-TC-015755.step1.purchase.json, TD-TC-015755.step2.totals.json<br>TC-015790 → TD-TC-015790.step1.purchase.json, TD-TC-015790.step2.totals.json<br>TC-015827 → TD-TC-015827.step1.purchase.json, TD-TC-015827.step2.totals.json<br>TC-015850 → TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completion.json, TD-TC-015850.step3.totals.json<br>TC-015851 → TD-TC-015851.step1.auth-only.json, TD-TC-015851.step2.totals.json<br>TC-015871 → TD-TC-015871.step1.auth-only.json, TD-TC-015871.step2.completion.json, TD-TC-015871.step3.totals.json<br>TC-015872 → TD-TC-015872.step1.auth-only.json, TD-TC-015872.step2.totals.json<br>TC-015889 → TD-TC-015889.step1.auth-only.json, TD-TC-015889.step2.completion.json, TD-TC-015889.step3.totals.json<br>TC-015890 → TD-TC-015890.step1.auth-only.json, TD-TC-015890.step2.totals.json<br>TC-015906 → TD-TC-015906.step1.auth-only.json, TD-TC-015906.step2.completion.json, TD-TC-015906.step3.totals.json<br>TC-015907 → TD-TC-015907.step1.auth-only.json, TD-TC-015907.step2.totals.json<br>TC-015923 → TD-TC-015923.step1.auth-only.json, TD-TC-015923.step2.completion.json, TD-TC-015923.step3.totals.json<br>TC-015924 → TD-TC-015924.step1.auth-only.json, TD-TC-015924.step2.totals.json<br>TC-015940 → TD-TC-015940.step1.auth-only.json, TD-TC-015940.step2.completion.json, TD-TC-015940.step3.totals.json<br>TC-015941 → TD-TC-015941.step1.auth-only.json, TD-TC-015941.step2.totals.json<br>TC-015950 → TD-TC-015950.step1.return.json, TD-TC-015950.step2.void-return.json, TD-TC-015950.step3.totals.json<br>TC-015951 → TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json<br>TC-015960 → TD-TC-015960.step1.return.json, TD-TC-015960.step2.void-return.json, TD-TC-015960.step3.totals.json<br>TC-015961 → TD-TC-015961.step1.return.json, TD-TC-015961.step2.totals.json<br>TC-015969 → TD-TC-015969.step1.return.json, TD-TC-015969.step2.void-return.json, TD-TC-015969.step3.totals.json<br>TC-015970 → TD-TC-015970.step1.return.json, TD-TC-015970.step2.totals.json<br>TC-015977 → TD-TC-015977.step1.return.json, TD-TC-015977.step2.void-return.json, TD-TC-015977.step3.totals.json<br>TC-015978 → TD-TC-015978.step1.return.json, TD-TC-015978.step2.totals.json<br>TC-015985 → TD-TC-015985.step1.return.json, TD-TC-015985.step2.void-return.json, TD-TC-015985.step3.totals.json<br>TC-015986 → TD-TC-015986.step1.return.json, TD-TC-015986.step2.totals.json<br>TC-015993 → TD-TC-015993.step1.return.json, TD-TC-015993.step2.void-return.json, TD-TC-015993.step3.totals.json<br>TC-015994 → TD-TC-015994.step1.return.json, TD-TC-015994.step2.totals.json<br>TC-015997 → TD-TC-015997.step1.balance-inquiry.json, TD-TC-015997.step2.totals.json<br>TC-016002 → TD-TC-016002.step1.balance-inquiry.json, TD-TC-016002.step2.totals.json<br>TC-016006 → TD-TC-016006.step1.balance-inquiry.json, TD-TC-016006.step2.totals.json<br>TC-016009 → TD-TC-016009.step1.balance-inquiry.json, TD-TC-016009.step2.totals.json<br>TC-016012 → TD-TC-016012.step1.balance-inquiry.json, TD-TC-016012.step2.totals.json<br>TC-016015 → TD-TC-016015.step1.balance-inquiry.json, TD-TC-016015.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015605** (BR10_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-015605.step1.purchase.json`, `TD-TC-015605.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-015605.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533404817185126`**<br>• **Card Discretionary Block Data** = **`27092012739525064310`**<br>• **Encrypted PIN Block Data** = **`32BA684AFAA4B6E591403E72E0CB012355CD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`156051`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015605.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`5S6UGQ3D`**<br>• **Software Version** = **`CQ4M9N2D`**<br>• **Firmware Version** = **`XNH5G5EC`**<br>• **Sequence Number** = **`156052`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-015605.step2.totals.json line 20](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015605.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**23 TCs** (Main)<br>TC-015761 → TD-TC-015761.json<br>TC-015763 → TD-TC-015763.json<br>TC-015764 → TD-TC-015764.json<br>TC-015765 → TD-TC-015765.json<br>TC-015766 → TD-TC-015766.json<br>TC-015767 → TD-TC-015767.json<br>TC-015769 → TD-TC-015769.json<br>TC-015770 → TD-TC-015770.json<br>TC-015771 → TD-TC-015771.json<br>TC-015772 → TD-TC-015772.json<br>TC-015780 → TD-TC-015780.json<br>TC-015781 → TD-TC-015781.json<br>TC-015782 → TD-TC-015782.step1.purchase.json, TD-TC-015782.step2.reversal.json<br>TC-015783 → TD-TC-015783.step1.purchase.json, TD-TC-015783.step2.timeout-reversal.json<br>TC-015786 → TD-TC-015786.step1.purchase.json, TD-TC-015786.step2.timeout-reversal.json<br>TC-015787 → TD-TC-015787.step1.purchase.json, TD-TC-015787.step2.timeout-reversal.json<br>TC-015788 → TD-TC-015788.step1.purchase.json, TD-TC-015788.step2.timeout-reversal.json, TD-TC-015788.step3.timeout-reversal.json, TD-TC-015788.step4.timeout-reversal.json<br>TC-015789 → TD-TC-015789.step1.purchase.json, TD-TC-015789.step2.reversal.json, TD-TC-015789.step3.totals.json<br>TC-015790 → TD-TC-015790.step1.purchase.json, TD-TC-015790.step2.totals.json<br>TC-015791 → TD-TC-015791.json<br>TC-015792 → TD-TC-015792.json<br>TC-015796 → TD-TC-015796.json<br>TC-015797 → TD-TC-015797.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567244799838840`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Encrypted PIN Block Data** = **`FE5D3BE8FD94F0978333EEC2B83FB6D743E4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`157611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-015761.json line 27](<../../../../30_11_11_full_run/star_debit/test_data/TD-TC-015761.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**152 TCs** (Main)<br>TC-015597 → TD-TC-015597.step1.purchase.json, TD-TC-015597.step2.reversal.json<br>TC-015598 → TD-TC-015598.step1.purchase.json, TD-TC-015598.step2.timeout-reversal.json<br>TC-015599 → TD-TC-015599.step1.purchase.json, TD-TC-015599.step2.timeout-reversal.json, TD-TC-015599.step3.timeout-reversal.json<br>TC-015601 → TD-TC-015601.step1.purchase.json, TD-TC-015601.step2.timeout-reversal.json<br>TC-015602 → TD-TC-015602.step1.purchase.json, TD-TC-015602.step2.timeout-reversal.json<br>TC-015603 → TD-TC-015603.step1.purchase.json, TD-TC-015603.step2.timeout-reversal.json, TD-TC-015603.step3.timeout-reversal.json, TD-TC-015603.step4.timeout-reversal.json<br>TC-015604 → TD-TC-015604.step1.purchase.json, TD-TC-015604.step2.reversal.json, TD-TC-015604.step3.totals.json<br>TC-015617 → TD-TC-015617.json<br>TC-015641 → TD-TC-015641.step1.purchase.json, TD-TC-015641.step2.reversal.json<br>TC-015642 → TD-TC-015642.step1.purchase.json, TD-TC-015642.step2.timeout-reversal.json<br>TC-015643 → TD-TC-015643.step1.purchase.json, TD-TC-015643.step2.timeout-reversal.json, TD-TC-015643.step3.timeout-reversal.json<br>TC-015645 → TD-TC-015645.step1.purchase.json, TD-TC-015645.step2.timeout-reversal.json<br>TC-015646 → TD-TC-015646.step1.purchase.json, TD-TC-015646.step2.timeout-reversal.json<br>TC-015647 → TD-TC-015647.step1.purchase.json, TD-TC-015647.step2.timeout-reversal.json, TD-TC-015647.step3.timeout-reversal.json, TD-TC-015647.step4.timeout-reversal.json<br>TC-015648 → TD-TC-015648.step1.purchase.json, TD-TC-015648.step2.reversal.json, TD-TC-015648.step3.totals.json<br>TC-015677 → TD-TC-015677.step1.purchase.json, TD-TC-015677.step2.reversal.json<br>TC-015678 → TD-TC-015678.step1.purchase.json, TD-TC-015678.step2.timeout-reversal.json<br>TC-015679 → TD-TC-015679.step1.purchase.json, TD-TC-015679.step2.timeout-reversal.json, TD-TC-015679.step3.timeout-reversal.json<br>TC-015681 → TD-TC-015681.step1.purchase.json, TD-TC-015681.step2.timeout-reversal.json<br>TC-015682 → TD-TC-015682.step1.purchase.json, TD-TC-015682.step2.timeout-reversal.json<br>TC-015683 → TD-TC-015683.step1.purchase.json, TD-TC-015683.step2.timeout-reversal.json, TD-TC-015683.step3.timeout-reversal.json, TD-TC-015683.step4.timeout-reversal.json<br>TC-015684 → TD-TC-015684.step1.purchase.json, TD-TC-015684.step2.reversal.json, TD-TC-015684.step3.totals.json<br>TC-015712 → TD-TC-015712.step1.purchase.json, TD-TC-015712.step2.reversal.json<br>TC-015713 → TD-TC-015713.step1.purchase.json, TD-TC-015713.step2.timeout-reversal.json<br>TC-015714 → TD-TC-015714.step1.purchase.json, TD-TC-015714.step2.timeout-reversal.json, TD-TC-015714.step3.timeout-reversal.json<br>TC-015716 → TD-TC-015716.step1.purchase.json, TD-TC-015716.step2.timeout-reversal.json<br>TC-015717 → TD-TC-015717.step1.purchase.json, TD-TC-015717.step2.timeout-reversal.json<br>TC-015718 → TD-TC-015718.step1.purchase.json, TD-TC-015718.step2.timeout-reversal.json, TD-TC-015718.step3.timeout-reversal.json, TD-TC-015718.step4.timeout-reversal.json<br>TC-015719 → TD-TC-015719.step1.purchase.json, TD-TC-015719.step2.reversal.json, TD-TC-015719.step3.totals.json<br>TC-015747 → TD-TC-015747.step1.purchase.json, TD-TC-015747.step2.reversal.json<br>TC-015748 → TD-TC-015748.step1.purchase.json, TD-TC-015748.step2.timeout-reversal.json<br>TC-015749 → TD-TC-015749.step1.purchase.json, TD-TC-015749.step2.timeout-reversal.json, TD-TC-015749.step3.timeout-reversal.json<br>TC-015751 → TD-TC-015751.step1.purchase.json, TD-TC-015751.step2.timeout-reversal.json<br>TC-015752 → TD-TC-015752.step1.purchase.json, TD-TC-015752.step2.timeout-reversal.json<br>TC-015753 → TD-TC-015753.step1.purchase.json, TD-TC-015753.step2.timeout-reversal.json, TD-TC-015753.step3.timeout-reversal.json, TD-TC-015753.step4.timeout-reversal.json<br>TC-015754 → TD-TC-015754.step1.purchase.json, TD-TC-015754.step2.reversal.json, TD-TC-015754.step3.totals.json<br>TC-015782 → TD-TC-015782.step1.purchase.json, TD-TC-015782.step2.reversal.json<br>TC-015783 → TD-TC-015783.step1.purchase.json, TD-TC-015783.step2.timeout-reversal.json<br>TC-015784 → TD-TC-015784.step1.purchase.json, TD-TC-015784.step2.timeout-reversal.json, TD-TC-015784.step3.timeout-reversal.json<br>TC-015786 → TD-TC-015786.step1.purchase.json, TD-TC-015786.step2.timeout-reversal.json<br>TC-015787 → TD-TC-015787.step1.purchase.json, TD-TC-015787.step2.timeout-reversal.json<br>TC-015788 → TD-TC-015788.step1.purchase.json, TD-TC-015788.step2.timeout-reversal.json, TD-TC-015788.step3.timeout-reversal.json, TD-TC-015788.step4.timeout-reversal.json<br>TC-015789 → TD-TC-015789.step1.purchase.json, TD-TC-015789.step2.reversal.json, TD-TC-015789.step3.totals.json<br>TC-015819 → TD-TC-015819.step1.purchase.json, TD-TC-015819.step2.reversal.json<br>TC-015820 → TD-TC-015820.step1.purchase.json, TD-TC-015820.step2.timeout-reversal.json<br>TC-015821 → TD-TC-015821.step1.purchase.json, TD-TC-015821.step2.timeout-reversal.json, TD-TC-015821.step3.timeout-reversal.json<br>TC-015823 → TD-TC-015823.step1.purchase.json, TD-TC-015823.step2.timeout-reversal.json<br>TC-015824 → TD-TC-015824.step1.purchase.json, TD-TC-015824.step2.timeout-reversal.json<br>TC-015825 → TD-TC-015825.step1.purchase.json, TD-TC-015825.step2.timeout-reversal.json, TD-TC-015825.step3.timeout-reversal.json, TD-TC-015825.step4.timeout-reversal.json<br>TC-015826 → TD-TC-015826.step1.purchase.json, TD-TC-015826.step2.reversal.json, TD-TC-015826.step3.totals.json<br>TC-015833 → TD-TC-015833.step1.auth-only.json, TD-TC-015833.step2.cancellation.json<br>TC-015840 → TD-TC-015840.step1.auth-only.json, TD-TC-015840.step2.cancellation.json<br>TC-015842 → TD-TC-015842.step1.auth-only.json, TD-TC-015842.step2.completion.json, TD-TC-015842.step3.reversal.json<br>TC-015843 → TD-TC-015843.step1.auth-only.json, TD-TC-015843.step2.completion.json, TD-TC-015843.step3.timeout-reversal.json<br>TC-015848 → TD-TC-015848.step1.auth-only.json, TD-TC-015848.step2.cancellation.json, TD-TC-015848.step3.cancellation.json<br>TC-015849 → TD-TC-015849.step1.auth-only.json, TD-TC-015849.step2.cancellation.json, TD-TC-015849.step3.totals.json<br>TC-015861 → TD-TC-015861.step1.auth-only.json, TD-TC-015861.step2.cancellation.json<br>TC-015863 → TD-TC-015863.step1.auth-only.json, TD-TC-015863.step2.completion.json, TD-TC-015863.step3.reversal.json<br>TC-015864 → TD-TC-015864.step1.auth-only.json, TD-TC-015864.step2.completion.json, TD-TC-015864.step3.timeout-reversal.json<br>TC-015869 → TD-TC-015869.step1.auth-only.json, TD-TC-015869.step2.cancellation.json, TD-TC-015869.step3.cancellation.json<br>TC-015870 → TD-TC-015870.step1.auth-only.json, TD-TC-015870.step2.cancellation.json, TD-TC-015870.step3.totals.json<br>TC-015881 → TD-TC-015881.step1.auth-only.json, TD-TC-015881.step2.cancellation.json<br>TC-015883 → TD-TC-015883.step1.auth-only.json, TD-TC-015883.step2.completion.json, TD-TC-015883.step3.reversal.json<br>TC-015884 → TD-TC-015884.step1.auth-only.json, TD-TC-015884.step2.completion.json, TD-TC-015884.step3.timeout-reversal.json<br>TC-015887 → TD-TC-015887.step1.auth-only.json, TD-TC-015887.step2.cancellation.json, TD-TC-015887.step3.cancellation.json<br>TC-015888 → TD-TC-015888.step1.auth-only.json, TD-TC-015888.step2.cancellation.json, TD-TC-015888.step3.totals.json<br>TC-015898 → TD-TC-015898.step1.auth-only.json, TD-TC-015898.step2.cancellation.json<br>TC-015900 → TD-TC-015900.step1.auth-only.json, TD-TC-015900.step2.completion.json, TD-TC-015900.step3.reversal.json<br>TC-015901 → TD-TC-015901.step1.auth-only.json, TD-TC-015901.step2.completion.json, TD-TC-015901.step3.timeout-reversal.json<br>TC-015904 → TD-TC-015904.step1.auth-only.json, TD-TC-015904.step2.cancellation.json, TD-TC-015904.step3.cancellation.json<br>TC-015905 → TD-TC-015905.step1.auth-only.json, TD-TC-015905.step2.cancellation.json, TD-TC-015905.step3.totals.json<br>TC-015915 → TD-TC-015915.step1.auth-only.json, TD-TC-015915.step2.cancellation.json<br>TC-015917 → TD-TC-015917.step1.auth-only.json, TD-TC-015917.step2.completion.json, TD-TC-015917.step3.reversal.json<br>TC-015918 → TD-TC-015918.step1.auth-only.json, TD-TC-015918.step2.completion.json, TD-TC-015918.step3.timeout-reversal.json<br>TC-015921 → TD-TC-015921.step1.auth-only.json, TD-TC-015921.step2.cancellation.json, TD-TC-015921.step3.cancellation.json<br>TC-015922 → TD-TC-015922.step1.auth-only.json, TD-TC-015922.step2.cancellation.json, TD-TC-015922.step3.totals.json<br>TC-015932 → TD-TC-015932.step1.auth-only.json, TD-TC-015932.step2.cancellation.json<br>TC-015934 → TD-TC-015934.step1.auth-only.json, TD-TC-015934.step2.completion.json, TD-TC-015934.step3.reversal.json<br>TC-015935 → TD-TC-015935.step1.auth-only.json, TD-TC-015935.step2.completion.json, TD-TC-015935.step3.timeout-reversal.json<br>TC-015938 → TD-TC-015938.step1.auth-only.json, TD-TC-015938.step2.cancellation.json, TD-TC-015938.step3.cancellation.json<br>TC-015939 → TD-TC-015939.step1.auth-only.json, TD-TC-015939.step2.cancellation.json, TD-TC-015939.step3.totals.json<br>TC-015944 → TD-TC-015944.step1.return.json, TD-TC-015944.step2.void-return.json<br>TC-015945 → TD-TC-015945.json<br>TC-015946 → TD-TC-015946.step1.return.json, TD-TC-015946.step2.void-return.json<br>TC-015947 → TD-TC-015947.step1.return.json, TD-TC-015947.step2.void-return.json<br>TC-015948 → TD-TC-015948.step1.return.json, TD-TC-015948.step2.void-return.json<br>TC-015949 → TD-TC-015949.step1.return.json, TD-TC-015949.step2.void-return.json, TD-TC-015949.step3.void-return.json<br>TC-015950 → TD-TC-015950.step1.return.json, TD-TC-015950.step2.void-return.json, TD-TC-015950.step3.totals.json<br>TC-015951 → TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json<br>TC-015952 → TD-TC-015952.json<br>TC-015955 → TD-TC-015955.json<br>TC-015956 → TD-TC-015956.step1.return.json, TD-TC-015956.step2.void-return.json<br>TC-015957 → TD-TC-015957.step1.return.json, TD-TC-015957.step2.void-return.json<br>TC-015958 → TD-TC-015958.step1.return.json, TD-TC-015958.step2.void-return.json<br>TC-015959 → TD-TC-015959.step1.return.json, TD-TC-015959.step2.void-return.json, TD-TC-015959.step3.void-return.json<br>TC-015960 → TD-TC-015960.step1.return.json, TD-TC-015960.step2.void-return.json, TD-TC-015960.step3.totals.json<br>TC-015961 → TD-TC-015961.step1.return.json, TD-TC-015961.step2.totals.json<br>TC-015962 → TD-TC-015962.json<br>TC-015964 → TD-TC-015964.json<br>TC-015965 → TD-TC-015965.step1.return.json, TD-TC-015965.step2.void-return.json<br>TC-015966 → TD-TC-015966.step1.return.json, TD-TC-015966.step2.void-return.json<br>TC-015967 → TD-TC-015967.step1.return.json, TD-TC-015967.step2.void-return.json<br>TC-015968 → TD-TC-015968.step1.return.json, TD-TC-015968.step2.void-return.json, TD-TC-015968.step3.void-return.json<br>TC-015969 → TD-TC-015969.step1.return.json, TD-TC-015969.step2.void-return.json, TD-TC-015969.step3.totals.json<br>TC-015970 → TD-TC-015970.step1.return.json, TD-TC-015970.step2.totals.json<br>TC-015972 → TD-TC-015972.json<br>TC-015973 → TD-TC-015973.step1.return.json, TD-TC-015973.step2.void-return.json<br>TC-015974 → TD-TC-015974.step1.return.json, TD-TC-015974.step2.void-return.json<br>TC-015975 → TD-TC-015975.step1.return.json, TD-TC-015975.step2.void-return.json<br>TC-015976 → TD-TC-015976.step1.return.json, TD-TC-015976.step2.void-return.json, TD-TC-015976.step3.void-return.json<br>TC-015977 → TD-TC-015977.step1.return.json, TD-TC-015977.step2.void-return.json, TD-TC-015977.step3.totals.json<br>TC-015978 → TD-TC-015978.step1.return.json, TD-TC-015978.step2.totals.json<br>TC-015980 → TD-TC-015980.json<br>TC-015981 → TD-TC-015981.step1.return.json, TD-TC-015981.step2.void-return.json<br>TC-015982 → TD-TC-015982.step1.return.json, TD-TC-015982.step2.void-return.json<br>TC-015983 → TD-TC-015983.step1.return.json, TD-TC-015983.step2.void-return.json<br>TC-015984 → TD-TC-015984.step1.return.json, TD-TC-015984.step2.void-return.json, TD-TC-015984.step3.void-return.json<br>TC-015985 → TD-TC-015985.step1.return.json, TD-TC-015985.step2.void-return.json, TD-TC-015985.step3.totals.json<br>TC-015986 → TD-TC-015986.step1.return.json, TD-TC-015986.step2.totals.json<br>TC-015988 → TD-TC-015988.json<br>TC-015989 → TD-TC-015989.step1.return.json, TD-TC-015989.step2.void-return.json<br>TC-015990 → TD-TC-015990.step1.return.json, TD-TC-015990.step2.void-return.json<br>TC-015991 → TD-TC-015991.step1.return.json, TD-TC-015991.step2.void-return.json<br>TC-015992 → TD-TC-015992.step1.return.json, TD-TC-015992.step2.void-return.json, TD-TC-015992.step3.void-return.json<br>TC-015993 → TD-TC-015993.step1.return.json, TD-TC-015993.step2.void-return.json, TD-TC-015993.step3.totals.json<br>TC-015994 → TD-TC-015994.step1.return.json, TD-TC-015994.step2.totals.json<br>TC-015996 → TD-TC-015996.json<br>TC-015997 → TD-TC-015997.step1.balance-inquiry.json, TD-TC-015997.step2.totals.json<br>TC-015998 → TD-TC-015998.json<br>TC-016001 → TD-TC-016001.json<br>TC-016002 → TD-TC-016002.step1.balance-inquiry.json, TD-TC-016002.step2.totals.json<br>TC-016003 → TD-TC-016003.json<br>TC-016005 → TD-TC-016005.json<br>TC-016006 → TD-TC-016006.step1.balance-inquiry.json, TD-TC-016006.step2.totals.json<br>TC-016008 → TD-TC-016008.json<br>TC-016009 → TD-TC-016009.step1.balance-inquiry.json, TD-TC-016009.step2.totals.json<br>TC-016011 → TD-TC-016011.json<br>TC-016012 → TD-TC-016012.step1.balance-inquiry.json, TD-TC-016012.step2.totals.json<br>TC-016014 → TD-TC-016014.json<br>TC-016015 → TD-TC-016015.step1.balance-inquiry.json, TD-TC-016015.step2.totals.json<br>TC-016030 → TD-TC-016030.step1.purchase.json, TD-TC-016030.step2.reversal.json, TD-TC-016030.step3.reversal.json<br>TC-016033 → TD-TC-016033.step1.purchase.json, TD-TC-016033.step2.reversal.json, TD-TC-016033.step3.reversal.json<br>TC-016036 → TD-TC-016036.step1.purchase.json, TD-TC-016036.step2.reversal.json, TD-TC-016036.step3.reversal.json<br>TC-016038 → TD-TC-016038.step1.purchase.json, TD-TC-016038.step2.reversal.json, TD-TC-016038.step3.reversal.json<br>TC-016040 → TD-TC-016040.step1.purchase.json, TD-TC-016040.step2.reversal.json, TD-TC-016040.step3.reversal.json<br>TC-016042 → TD-TC-016042.step1.purchase.json, TD-TC-016042.step2.reversal.json, TD-TC-016042.step3.reversal.json<br>TC-016055 → TD-TC-016055.json<br>TC-016056 → TD-TC-016056.json<br>TC-016057 → TD-TC-016057.json<br>TC-016058 → TD-TC-016058.json<br>TC-016059 → TD-TC-016059.json<br>TC-016060 → TD-TC-016060.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-015574.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015597** (BR10_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-015597.step1.purchase.json`, `TD-TC-015597.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-015597.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532655517306525`**<br>• **Card Discretionary Block Data** = **`28032013948207825210`**<br>• **Encrypted PIN Block Data** = **`A1D0185C215035110AC012E3F1E3460002A2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015597.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532655517306525`**<br>• **Card Discretionary Block Data** = **`2803`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155971`**<br>• **Approval Number** = **`DQ90H4`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../../../../30_11_11_full_run/star_debit/test_cases/test_cases.jsonl#L24>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-015576 → TD-TC-015576.json<br>TC-015583 → TD-TC-015583.json<br>TC-015584 → TD-TC-015584.json<br>TC-015595 → TD-TC-015595.json<br>TC-015619 → TD-TC-015619.json<br>TC-015626 → TD-TC-015626.json<br>TC-015627 → TD-TC-015627.json<br>TC-015638 → TD-TC-015638.json<br>TC-015656 → TD-TC-015656.json<br>TC-015664 → TD-TC-015664.json<br>TC-015675 → TD-TC-015675.json<br>TC-015691 → TD-TC-015691.json<br>TC-015699 → TD-TC-015699.json<br>TC-015710 → TD-TC-015710.json<br>TC-015726 → TD-TC-015726.json<br>TC-015734 → TD-TC-015734.json<br>TC-015745 → TD-TC-015745.json<br>TC-015761 → TD-TC-015761.json<br>TC-015769 → TD-TC-015769.json<br>TC-015780 → TD-TC-015780.json<br>TC-015798 → TD-TC-015798.json<br>TC-015806 → TD-TC-015806.json<br>TC-015817 → TD-TC-015817.json<br>TC-016067 → TD-TC-016067.json<br>TC-016068 → TD-TC-016068.json<br>TC-016069 → TD-TC-016069.json<br>TC-016070 → TD-TC-016070.json<br>TC-016071 → TD-TC-016071.json<br>TC-016072 → TD-TC-016072.json<br>TC-016073 → TD-TC-016073.json<br>TC-016075 → TD-TC-016075.json<br>TC-016076 → TD-TC-016076.json<br>TC-016077 → TD-TC-016077.json<br>TC-016078 → TD-TC-016078.json<br>TC-016079 → TD-TC-016079.json<br>TC-016080 → TD-TC-016080.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015576** (BR10_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-015576.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5563530815396084`**<br>• **Card Discretionary Block Data** = **`30112010694027480210`**<br>• **Encrypted PIN Block Data** = **`250107F6633A3C1FB973E2C74DC7CBC26607`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 3](<../../../../30_11_11_full_run/star_debit/test_cases/test_cases.jsonl#L3>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-016081 → TD-TC-016081.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016081** (BR10_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-016081.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533115135442367`**<br>• **Card Discretionary Block Data** = **`32112010123822452910`**<br>• **Encrypted PIN Block Data** = **`6D2449DFF8565476E092631F3B45971B3F9F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`160811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 447](<../../../../30_11_11_full_run/star_debit/test_cases/test_cases.jsonl#L447>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-015761`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 039 (I-049/26).**<br><br>Worklist main A3 (30-11): opened TD-TC-015761/015763/015764.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 039 returned only when request had I-049/26<br><br>**Recorded review:** `03c5ec10`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `response Table 039 (I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): opened TD-TC-015761/015763/015764.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-015761`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 045 (I-049/27).**<br><br>Worklist main A4 (30-11): opened TD-TC-015761/015763/015764.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `e59a1f02`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `response Table 045 (I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-015761/015763/015764.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-015616`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-015616 and its TD; the premise rests on Mail/Phone Reversal being absent from the debit supported list (p.97, quoted in TC-015617 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME.<br><br>**Action:** a negative premise ATL105 states<br><br>**Recorded review:** `a97c4611`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015616** (BR10_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) → declined<br>**File:** `TD-TC-015616.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a STAR Debit card expected declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-015616 and its TD; the premise rests on Mail/Phone Reversal being absent from the debit supported list (p.97, quoted in TC-015617 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** a negative premise ATL105 states

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-015574`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-015574; the reversal step accepts several codes without a stated host setup - precedent C-04: NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `fed16ea9`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-015574; the reversal step accepts several codes without a stated host setup - precedent C-04: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-015761`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C7 (30-11): opened TD-TC-015761.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point.<br><br>**Action:** expiry format for stored credentials to confirm<br><br>**Recorded review:** `bd1faff8`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015761** (BR10_TS6_TC5)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015761.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0828 with T005 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-015761.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-015850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C8 (30-11): opened TD-TC-015850 step1/step2; step 1 is a chip auth with Segment 130, step 2 completion has none - no rule opened decides this for a follow-on completion, so BUYPASS must confirm.<br><br>**Action:** whether a completion of an EMV authorization carries Segment 130<br><br>**Recorded review:** `f755fb18`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `completion of a chip Authorization Only sent without Segment 130` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-015850 step1/step2; step 1 is a chip auth with Segment 130, step 2 completion has none - no rule opened decides this for a follow-on completion, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** whether a completion of an EMV authorization carries Segment 130

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-015850`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-015850 steps 1-3; CODE-RULE-053 excludes AO from the grand total but does not say whether a completed AO remains in its bucket, so BUYPASS must confirm.<br><br>**Action:** whether an AO bucket is sent after the authorization is completed<br><br>**Recorded review:** `9a67012c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015850** (BR10_TS8_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-015850.step1.auth-only.json`, `TD-TC-015850.step2.completion.json`, `TD-TC-015850.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket sent after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-015850 steps 1-3; CODE-RULE-053 excludes AO from the grand total but does not say whether a completed AO remains in its bucket, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** whether an AO bucket is sent after the authorization is completed

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-015951`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-015951 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm.<br><br>**Action:** representation of a negative net after a Merchandise Return<br><br>**Recorded review:** `0fe4432a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015951** (BR10_TS14_TC9)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-015951.step1.return.json`, `TD-TC-015951.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-015951 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** representation of a negative net after a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-015591 → TD-TC-015591.step1.purchase.json, TD-TC-015591.step2.reversal.json<br>TC-015594 → TD-TC-015594.step1.purchase.json, TD-TC-015594.step2.timeout-reversal.json<br>TC-015634 → TD-TC-015634.step1.purchase.json, TD-TC-015634.step2.reversal.json<br>TC-015637 → TD-TC-015637.step1.purchase.json, TD-TC-015637.step2.timeout-reversal.json<br>TC-015671 → TD-TC-015671.step1.purchase.json, TD-TC-015671.step2.reversal.json<br>TC-015674 → TD-TC-015674.step1.purchase.json, TD-TC-015674.step2.timeout-reversal.json<br>TC-015706 → TD-TC-015706.step1.purchase.json, TD-TC-015706.step2.reversal.json<br>TC-015709 → TD-TC-015709.step1.purchase.json, TD-TC-015709.step2.timeout-reversal.json<br>TC-015741 → TD-TC-015741.step1.purchase.json, TD-TC-015741.step2.reversal.json<br>TC-015744 → TD-TC-015744.step1.purchase.json, TD-TC-015744.step2.timeout-reversal.json<br>TC-015776 → TD-TC-015776.step1.purchase.json, TD-TC-015776.step2.reversal.json<br>TC-015779 → TD-TC-015779.step1.purchase.json, TD-TC-015779.step2.timeout-reversal.json<br>TC-015813 → TD-TC-015813.step1.purchase.json, TD-TC-015813.step2.reversal.json<br>TC-015816 → TD-TC-015816.step1.purchase.json, TD-TC-015816.step2.timeout-reversal.json<br>TC-015837 → TD-TC-015837.step1.auth-only.json, TD-TC-015837.step2.cancellation.json<br>TC-015839 → TD-TC-015839.step1.auth-only.json, TD-TC-015839.step2.completion.json<br>TC-015858 → TD-TC-015858.step1.auth-only.json, TD-TC-015858.step2.cancellation.json<br>TC-015860 → TD-TC-015860.step1.auth-only.json, TD-TC-015860.step2.completion.json<br>TC-015878 → TD-TC-015878.step1.auth-only.json, TD-TC-015878.step2.cancellation.json<br>TC-015880 → TD-TC-015880.step1.auth-only.json, TD-TC-015880.step2.completion.json<br>TC-015895 → TD-TC-015895.step1.auth-only.json, TD-TC-015895.step2.cancellation.json<br>TC-015897 → TD-TC-015897.step1.auth-only.json, TD-TC-015897.step2.completion.json<br>TC-015912 → TD-TC-015912.step1.auth-only.json, TD-TC-015912.step2.cancellation.json<br>TC-015914 → TD-TC-015914.step1.auth-only.json, TD-TC-015914.step2.completion.json<br>TC-015929 → TD-TC-015929.step1.auth-only.json, TD-TC-015929.step2.cancellation.json<br>TC-015931 → TD-TC-015931.step1.auth-only.json, TD-TC-015931.step2.completion.json<br>TC-015947 → TD-TC-015947.step1.return.json, TD-TC-015947.step2.void-return.json<br>TC-015957 → TD-TC-015957.step1.return.json, TD-TC-015957.step2.void-return.json<br>TC-015966 → TD-TC-015966.step1.return.json, TD-TC-015966.step2.void-return.json<br>TC-015974 → TD-TC-015974.step1.return.json, TD-TC-015974.step2.void-return.json<br>TC-015982 → TD-TC-015982.step1.return.json, TD-TC-015982.step2.void-return.json<br>TC-015990 → TD-TC-015990.step1.return.json, TD-TC-015990.step2.void-return.json<br>TC-016075 → TD-TC-016075.json<br>TC-016076 → TD-TC-016076.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015591** (BR10_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-015591.step1.purchase.json`, `TD-TC-015591.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-015591.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-015590`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-015590 step1/step2; Appendix E (code E-2b) lists 011 as Debit checking, the right card type for this STAR Debit BR, so the Prompt Code is not a second break - the validator assumed a credit card.<br><br>**Conclusion:** Card Type 011 is a valid debit card type; validator expected 020 (Credit)<br><br>**Recorded review:** `a1ef25f6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015590** (BR10_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015590.step1.purchase.json`, `TD-TC-015590.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (Card Type 011 = Debit checking)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-015590 step1/step2; Appendix E (code E-2b) lists 011 as Debit checking, the right card type for this STAR Debit BR, so the Prompt Code is not a second break - the validator assumed a credit card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 is a valid debit card type; validator expected 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-015574`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-015574 step1/step2; Appendix E (code E-2b) lists 011 as Debit checking, which fits a STAR Debit purchase and reversal, so the finding (built on a credit card assumption) is a false positive.<br><br>**Conclusion:** Card Type 011 is valid for STAR Debit; validator expected 020 (Credit)<br><br>**Recorded review:** `41269af0`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015574** (BR10_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-015574.step1.purchase.json`, `TD-TC-015574.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (Card Type 011 = Debit checking)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-015574 step1/step2; Appendix E (code E-2b) lists 011 as Debit checking, which fits a STAR Debit purchase and reversal, so the finding (built on a credit card assumption) is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 is valid for STAR Debit; validator expected 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-016074`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-016074.json; the test's objective is omission of the Standard Message Data Segment, so there is no 'different terminal' - precedent C-07 on Segment 100 omission: REJECTED.<br><br>**Conclusion:** no terminal check applies - the test omits Segment 100<br><br>**Recorded review:** `48e1952f`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_debit/STAR_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016074** (BR10_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016074.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `None (Segment 100 omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-016074.json; the test's objective is omission of the Standard Message Data Segment, so there is no 'different terminal' - precedent C-07 on Segment 100 omission: REJECTED.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no terminal check applies - the test omits Segment 100

</td>
</tr>
</tbody>
</table>
