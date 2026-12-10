# Run Set 30-11-2026: Defect Sheet (Shazam Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/shazam_debit/test_cases/test_cases.jsonl>) (412 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/shazam_debit/test_data>) (714 files)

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

**Main:** `atl105-full-generated-f6271caa31`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `shazam_debit:main:20261201-155219-cf91e5` (status `finalized`)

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

**Main:** [Shazam_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md>) · easy-read: [Shazam_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `shazam_debit@20261201-155219-cf91e5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**18 TCs** (Main)<br>TC-038272 → TD-TC-038272.step1.auth-only.json, TD-TC-038272.step2.completion.json, TD-TC-038272.step3.totals.json<br>TC-038273 → TD-TC-038273.step1.auth-only.json, TD-TC-038273.step2.totals.json<br>TC-038318 → TD-TC-038318.step1.auth-only.json, TD-TC-038318.step2.completion.json, TD-TC-038318.step3.totals.json<br>TC-038319 → TD-TC-038319.step1.auth-only.json, TD-TC-038319.step2.totals.json<br>TC-038354 → TD-TC-038354.step1.auth-only.json, TD-TC-038354.step2.completion.json, TD-TC-038354.step3.totals.json<br>TC-038355 → TD-TC-038355.step1.auth-only.json, TD-TC-038355.step2.totals.json<br>TC-038389 → TD-TC-038389.step1.auth-only.json, TD-TC-038389.step2.completion.json, TD-TC-038389.step3.totals.json<br>TC-038390 → TD-TC-038390.step1.auth-only.json, TD-TC-038390.step2.totals.json<br>TC-038424 → TD-TC-038424.step1.auth-only.json, TD-TC-038424.step2.completion.json, TD-TC-038424.step3.totals.json<br>TC-038425 → TD-TC-038425.step1.auth-only.json, TD-TC-038425.step2.totals.json<br>TC-038459 → TD-TC-038459.step1.auth-only.json, TD-TC-038459.step2.completion.json, TD-TC-038459.step3.totals.json<br>TC-038460 → TD-TC-038460.step1.auth-only.json, TD-TC-038460.step2.totals.json<br>TC-038473 → TD-TC-038473.step1.return.json, TD-TC-038473.step2.void-return.json, TD-TC-038473.step3.totals.json<br>TC-038482 → TD-TC-038482.step1.return.json, TD-TC-038482.step2.void-return.json, TD-TC-038482.step3.totals.json<br>TC-038491 → TD-TC-038491.step1.return.json, TD-TC-038491.step2.void-return.json, TD-TC-038491.step3.totals.json<br>TC-038499 → TD-TC-038499.step1.return.json, TD-TC-038499.step2.void-return.json, TD-TC-038499.step3.totals.json<br>TC-038507 → TD-TC-038507.step1.return.json, TD-TC-038507.step2.void-return.json, TD-TC-038507.step3.totals.json<br>TC-038515 → TD-TC-038515.step1.return.json, TD-TC-038515.step2.void-return.json, TD-TC-038515.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038272** (BR64_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-038272.step1.auth-only.json`, `TD-TC-038272.step2.completion.json`, `TD-TC-038272.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-038272.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5532440743868675`**<br>• **Card Discretionary Block Data** = **`28022017277683792810`**<br>• **Encrypted PIN Block Data** = **`5184CED7C64E1D80FB0B92BE58D1AF314C0E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`382721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038272.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532440743868675`**<br>• **Card Discretionary Block Data** = **`2802`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`382721`**<br>• **Approval Number** = **`WW3WQQ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-038272.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZWZQ668P`**<br>• **Software Version** = **`3156JSH8`**<br>• **Firmware Version** = **`USSA4L6M`**<br>• **Sequence Number** = **`382722`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-038272.step3.totals.json line 5](<../../../../30_11_11_full_run/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-038138 → TD-TC-038138.step1.purchase.json, TD-TC-038138.step2.reversal.json<br>TC-038139 → TD-TC-038139.step1.purchase.json, TD-TC-038139.step2.timeout-reversal.json<br>TC-038140 → TD-TC-038140.step1.purchase.json, TD-TC-038140.step2.timeout-reversal.json<br>TC-038141 → TD-TC-038141.step1.purchase.json, TD-TC-038141.step2.timeout-reversal.json<br>TC-038145 → TD-TC-038145.step1.purchase.json, TD-TC-038145.step2.timeout-reversal.json, TD-TC-038145.step3.timeout-reversal.json<br>TC-038146 → TD-TC-038146.step1.purchase.json, TD-TC-038146.step2.timeout-reversal.json<br>TC-038155 → TD-TC-038155.step1.purchase.json, TD-TC-038155.step2.reversal.json<br>TC-038156 → TD-TC-038156.step1.purchase.json, TD-TC-038156.step2.reversal.json<br>TC-038157 → TD-TC-038157.step1.purchase.json, TD-TC-038157.step2.timeout-reversal.json<br>TC-038158 → TD-TC-038158.step1.purchase.json, TD-TC-038158.step2.timeout-reversal.json<br>TC-038159 → TD-TC-038159.step1.purchase.json, TD-TC-038159.step2.timeout-reversal.json<br>TC-038163 → TD-TC-038163.step1.purchase.json, TD-TC-038163.step2.timeout-reversal.json, TD-TC-038163.step3.timeout-reversal.json<br>TC-038164 → TD-TC-038164.step1.purchase.json, TD-TC-038164.step2.timeout-reversal.json<br>TC-038173 → TD-TC-038173.step1.purchase.json, TD-TC-038173.step2.reversal.json<br>TC-038174 → TD-TC-038174.step1.purchase.json, TD-TC-038174.step2.reversal.json<br>TC-038175 → TD-TC-038175.step1.purchase.json, TD-TC-038175.step2.timeout-reversal.json<br>TC-038176 → TD-TC-038176.step1.purchase.json, TD-TC-038176.step2.timeout-reversal.json<br>TC-038177 → TD-TC-038177.step1.purchase.json, TD-TC-038177.step2.timeout-reversal.json<br>TC-038181 → TD-TC-038181.step1.purchase.json, TD-TC-038181.step2.timeout-reversal.json, TD-TC-038181.step3.timeout-reversal.json<br>TC-038182 → TD-TC-038182.step1.purchase.json, TD-TC-038182.step2.timeout-reversal.json<br>TC-038190 → TD-TC-038190.step1.purchase.json, TD-TC-038190.step2.reversal.json<br>TC-038191 → TD-TC-038191.step1.purchase.json, TD-TC-038191.step2.reversal.json<br>TC-038192 → TD-TC-038192.step1.purchase.json, TD-TC-038192.step2.timeout-reversal.json<br>TC-038193 → TD-TC-038193.step1.purchase.json, TD-TC-038193.step2.timeout-reversal.json<br>TC-038194 → TD-TC-038194.step1.purchase.json, TD-TC-038194.step2.timeout-reversal.json<br>TC-038198 → TD-TC-038198.step1.purchase.json, TD-TC-038198.step2.timeout-reversal.json, TD-TC-038198.step3.timeout-reversal.json<br>TC-038199 → TD-TC-038199.step1.purchase.json, TD-TC-038199.step2.timeout-reversal.json<br>TC-038207 → TD-TC-038207.step1.purchase.json, TD-TC-038207.step2.reversal.json<br>TC-038208 → TD-TC-038208.step1.purchase.json, TD-TC-038208.step2.reversal.json<br>TC-038209 → TD-TC-038209.step1.purchase.json, TD-TC-038209.step2.timeout-reversal.json<br>TC-038210 → TD-TC-038210.step1.purchase.json, TD-TC-038210.step2.timeout-reversal.json<br>TC-038211 → TD-TC-038211.step1.purchase.json, TD-TC-038211.step2.timeout-reversal.json<br>TC-038215 → TD-TC-038215.step1.purchase.json, TD-TC-038215.step2.timeout-reversal.json, TD-TC-038215.step3.timeout-reversal.json<br>TC-038216 → TD-TC-038216.step1.purchase.json, TD-TC-038216.step2.timeout-reversal.json<br>TC-038224 → TD-TC-038224.step1.purchase.json, TD-TC-038224.step2.reversal.json<br>TC-038225 → TD-TC-038225.step1.purchase.json, TD-TC-038225.step2.reversal.json<br>TC-038226 → TD-TC-038226.step1.purchase.json, TD-TC-038226.step2.timeout-reversal.json<br>TC-038227 → TD-TC-038227.step1.purchase.json, TD-TC-038227.step2.timeout-reversal.json<br>TC-038228 → TD-TC-038228.step1.purchase.json, TD-TC-038228.step2.timeout-reversal.json<br>TC-038232 → TD-TC-038232.step1.purchase.json, TD-TC-038232.step2.timeout-reversal.json, TD-TC-038232.step3.timeout-reversal.json<br>TC-038233 → TD-TC-038233.step1.purchase.json, TD-TC-038233.step2.timeout-reversal.json<br>TC-038257 → TD-TC-038257.step1.auth-only.json, TD-TC-038257.step2.cancellation.json<br>TC-038258 → TD-TC-038258.step1.auth-only.json, TD-TC-038258.step2.cancellation.json<br>TC-038259 → TD-TC-038259.step1.auth-only.json, TD-TC-038259.step2.completion.json<br>TC-038260 → TD-TC-038260.step1.auth-only.json, TD-TC-038260.step2.completion.json<br>TC-038270 → TD-TC-038270.step1.auth-only.json, TD-TC-038270.step2.cancellation.json, TD-TC-038270.step3.cancellation.json<br>TC-038278 → TD-TC-038278.step1.auth-only.json, TD-TC-038278.step2.completion.json<br>TC-038285 → TD-TC-038285.json<br>TC-038302 → TD-TC-038302.step1.auth-only.json, TD-TC-038302.step2.cancellation.json<br>TC-038303 → TD-TC-038303.step1.auth-only.json, TD-TC-038303.step2.cancellation.json<br>TC-038304 → TD-TC-038304.step1.auth-only.json, TD-TC-038304.step2.completion.json<br>TC-038305 → TD-TC-038305.step1.auth-only.json, TD-TC-038305.step2.completion.json<br>TC-038316 → TD-TC-038316.step1.auth-only.json, TD-TC-038316.step2.cancellation.json, TD-TC-038316.step3.cancellation.json<br>TC-038322 → TD-TC-038322.step1.auth-only.json, TD-TC-038322.step2.completion.json<br>TC-038341 → TD-TC-038341.step1.auth-only.json, TD-TC-038341.step2.cancellation.json<br>TC-038342 → TD-TC-038342.step1.auth-only.json, TD-TC-038342.step2.cancellation.json<br>TC-038343 → TD-TC-038343.step1.auth-only.json, TD-TC-038343.step2.completion.json<br>TC-038344 → TD-TC-038344.step1.auth-only.json, TD-TC-038344.step2.completion.json<br>TC-038352 → TD-TC-038352.step1.auth-only.json, TD-TC-038352.step2.cancellation.json, TD-TC-038352.step3.cancellation.json<br>TC-038357 → TD-TC-038357.step1.auth-only.json, TD-TC-038357.step2.completion.json<br>TC-038376 → TD-TC-038376.step1.auth-only.json, TD-TC-038376.step2.cancellation.json<br>TC-038377 → TD-TC-038377.step1.auth-only.json, TD-TC-038377.step2.cancellation.json<br>TC-038378 → TD-TC-038378.step1.auth-only.json, TD-TC-038378.step2.completion.json<br>TC-038379 → TD-TC-038379.step1.auth-only.json, TD-TC-038379.step2.completion.json<br>TC-038387 → TD-TC-038387.step1.auth-only.json, TD-TC-038387.step2.cancellation.json, TD-TC-038387.step3.cancellation.json<br>TC-038392 → TD-TC-038392.step1.auth-only.json, TD-TC-038392.step2.completion.json<br>TC-038411 → TD-TC-038411.step1.auth-only.json, TD-TC-038411.step2.cancellation.json<br>TC-038412 → TD-TC-038412.step1.auth-only.json, TD-TC-038412.step2.cancellation.json<br>TC-038413 → TD-TC-038413.step1.auth-only.json, TD-TC-038413.step2.completion.json<br>TC-038414 → TD-TC-038414.step1.auth-only.json, TD-TC-038414.step2.completion.json<br>TC-038422 → TD-TC-038422.step1.auth-only.json, TD-TC-038422.step2.cancellation.json, TD-TC-038422.step3.cancellation.json<br>TC-038427 → TD-TC-038427.step1.auth-only.json, TD-TC-038427.step2.completion.json<br>TC-038446 → TD-TC-038446.step1.auth-only.json, TD-TC-038446.step2.cancellation.json<br>TC-038447 → TD-TC-038447.step1.auth-only.json, TD-TC-038447.step2.cancellation.json<br>TC-038448 → TD-TC-038448.step1.auth-only.json, TD-TC-038448.step2.completion.json<br>TC-038449 → TD-TC-038449.step1.auth-only.json, TD-TC-038449.step2.completion.json<br>TC-038457 → TD-TC-038457.step1.auth-only.json, TD-TC-038457.step2.cancellation.json, TD-TC-038457.step3.cancellation.json<br>TC-038462 → TD-TC-038462.step1.auth-only.json, TD-TC-038462.step2.completion.json<br>TC-038469 → TD-TC-038469.step1.return.json, TD-TC-038469.step2.void-return.json<br>TC-038470 → TD-TC-038470.step1.return.json, TD-TC-038470.step2.void-return.json<br>TC-038472 → TD-TC-038472.step1.return.json, TD-TC-038472.step2.void-return.json, TD-TC-038472.step3.void-return.json<br>TC-038478 → TD-TC-038478.step1.return.json, TD-TC-038478.step2.void-return.json<br>TC-038479 → TD-TC-038479.step1.return.json, TD-TC-038479.step2.void-return.json<br>TC-038481 → TD-TC-038481.step1.return.json, TD-TC-038481.step2.void-return.json, TD-TC-038481.step3.void-return.json<br>TC-038487 → TD-TC-038487.step1.return.json, TD-TC-038487.step2.void-return.json<br>TC-038488 → TD-TC-038488.step1.return.json, TD-TC-038488.step2.void-return.json<br>TC-038490 → TD-TC-038490.step1.return.json, TD-TC-038490.step2.void-return.json, TD-TC-038490.step3.void-return.json<br>TC-038495 → TD-TC-038495.step1.return.json, TD-TC-038495.step2.void-return.json<br>TC-038496 → TD-TC-038496.step1.return.json, TD-TC-038496.step2.void-return.json<br>TC-038498 → TD-TC-038498.step1.return.json, TD-TC-038498.step2.void-return.json, TD-TC-038498.step3.void-return.json<br>TC-038503 → TD-TC-038503.step1.return.json, TD-TC-038503.step2.void-return.json<br>TC-038504 → TD-TC-038504.step1.return.json, TD-TC-038504.step2.void-return.json<br>TC-038506 → TD-TC-038506.step1.return.json, TD-TC-038506.step2.void-return.json, TD-TC-038506.step3.void-return.json<br>TC-038511 → TD-TC-038511.step1.return.json, TD-TC-038511.step2.void-return.json<br>TC-038512 → TD-TC-038512.step1.return.json, TD-TC-038512.step2.void-return.json<br>TC-038514 → TD-TC-038514.step1.return.json, TD-TC-038514.step2.void-return.json, TD-TC-038514.step3.void-return.json<br>TC-038551 → TD-TC-038551.step1.purchase.json, TD-TC-038551.step2.reversal.json, TD-TC-038551.step3.reversal.json<br>TC-038553 → TD-TC-038553.step1.purchase.json, TD-TC-038553.step2.reversal.json, TD-TC-038553.step3.reversal.json<br>TC-038555 → TD-TC-038555.step1.purchase.json, TD-TC-038555.step2.reversal.json, TD-TC-038555.step3.reversal.json<br>TC-038557 → TD-TC-038557.step1.purchase.json, TD-TC-038557.step2.reversal.json, TD-TC-038557.step3.reversal.json<br>TC-038559 → TD-TC-038559.step1.purchase.json, TD-TC-038559.step2.reversal.json, TD-TC-038559.step3.reversal.json<br>TC-038561 → TD-TC-038561.step1.purchase.json, TD-TC-038561.step2.reversal.json, TD-TC-038561.step3.reversal.json<br>TC-038588 → TD-TC-038588.json<br>TC-038590 → TD-TC-038590.json<br>TC-038591 → TD-TC-038591.json<br>TC-038592 → TD-TC-038592.json<br>TC-038593 → TD-TC-038593.json<br>TC-038595 → TD-TC-038595.json<br>TC-038596 → TD-TC-038596.json<br>TC-038597 → TD-TC-038597.json<br>TC-038598 → TD-TC-038598.json<br>TC-038601 → TD-TC-038601.json<br>TC-038602 → TD-TC-038602.json<br>TC-038603 → TD-TC-038603.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-038137.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038138** (BR64_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038138.step1.purchase.json`, `TD-TC-038138.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-038138.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5569884932090227`**<br>• **Card Discretionary Block Data** = **`29032019253618603210`**<br>• **Encrypted PIN Block Data** = **`5C73285E42B78CD7363AF0FACADD91E9F12F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038138.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5569884932090227`**<br>• **Card Discretionary Block Data** = **`2903`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381381`**<br>• **Approval Number** = **`ZC6M8K`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-038138.step1.purchase.json line 10](<../../../../30_11_11_full_run/shazam_debit/test_data/TD-TC-038138.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-038590 → TD-TC-038590.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038590** (BR64_TS20_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-038590.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `109`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Encrypted PIN Block Data** = **`2CC95EF5EF1F5C612334974299A3513567E7`**<br>• **Sequence Number** = **`385901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-038590.json line 15](<../../../../30_11_11_full_run/shazam_debit/test_data/TD-TC-038590.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**295 TCs** (Main)<br>TC-038136 → TD-TC-038136.json<br>TC-038142 → TD-TC-038142.json<br>TC-038143 → TD-TC-038143.step1.purchase.json, TD-TC-038143.step2.reversal.json<br>TC-038144 → TD-TC-038144.step1.purchase.json, TD-TC-038144.step2.timeout-reversal.json<br>TC-038147 → TD-TC-038147.step1.purchase.json, TD-TC-038147.step2.timeout-reversal.json<br>TC-038148 → TD-TC-038148.step1.purchase.json, TD-TC-038148.step2.timeout-reversal.json<br>TC-038149 → TD-TC-038149.step1.purchase.json, TD-TC-038149.step2.timeout-reversal.json, TD-TC-038149.step3.timeout-reversal.json, TD-TC-038149.step4.timeout-reversal.json<br>TC-038150 → TD-TC-038150.step1.purchase.json, TD-TC-038150.step2.reversal.json, TD-TC-038150.step3.totals.json<br>TC-038151 → TD-TC-038151.step1.purchase.json, TD-TC-038151.step2.totals.json<br>TC-038152 → TD-TC-038152.json<br>TC-038154 → TD-TC-038154.json<br>TC-038160 → TD-TC-038160.json<br>TC-038161 → TD-TC-038161.step1.purchase.json, TD-TC-038161.step2.reversal.json<br>TC-038162 → TD-TC-038162.step1.purchase.json, TD-TC-038162.step2.timeout-reversal.json<br>TC-038165 → TD-TC-038165.step1.purchase.json, TD-TC-038165.step2.timeout-reversal.json<br>TC-038166 → TD-TC-038166.step1.purchase.json, TD-TC-038166.step2.timeout-reversal.json<br>TC-038167 → TD-TC-038167.step1.purchase.json, TD-TC-038167.step2.timeout-reversal.json, TD-TC-038167.step3.timeout-reversal.json, TD-TC-038167.step4.timeout-reversal.json<br>TC-038168 → TD-TC-038168.step1.purchase.json, TD-TC-038168.step2.reversal.json, TD-TC-038168.step3.totals.json<br>TC-038169 → TD-TC-038169.step1.purchase.json, TD-TC-038169.step2.totals.json<br>TC-038170 → TD-TC-038170.json<br>TC-038172 → TD-TC-038172.json<br>TC-038178 → TD-TC-038178.json<br>TC-038179 → TD-TC-038179.step1.purchase.json, TD-TC-038179.step2.reversal.json<br>TC-038180 → TD-TC-038180.step1.purchase.json, TD-TC-038180.step2.timeout-reversal.json<br>TC-038183 → TD-TC-038183.step1.purchase.json, TD-TC-038183.step2.timeout-reversal.json<br>TC-038184 → TD-TC-038184.step1.purchase.json, TD-TC-038184.step2.timeout-reversal.json<br>TC-038185 → TD-TC-038185.step1.purchase.json, TD-TC-038185.step2.timeout-reversal.json, TD-TC-038185.step3.timeout-reversal.json, TD-TC-038185.step4.timeout-reversal.json<br>TC-038186 → TD-TC-038186.step1.purchase.json, TD-TC-038186.step2.reversal.json, TD-TC-038186.step3.totals.json<br>TC-038187 → TD-TC-038187.step1.purchase.json, TD-TC-038187.step2.totals.json<br>TC-038189 → TD-TC-038189.json<br>TC-038195 → TD-TC-038195.json<br>TC-038196 → TD-TC-038196.step1.purchase.json, TD-TC-038196.step2.reversal.json<br>TC-038197 → TD-TC-038197.step1.purchase.json, TD-TC-038197.step2.timeout-reversal.json<br>TC-038200 → TD-TC-038200.step1.purchase.json, TD-TC-038200.step2.timeout-reversal.json<br>TC-038201 → TD-TC-038201.step1.purchase.json, TD-TC-038201.step2.timeout-reversal.json<br>TC-038202 → TD-TC-038202.step1.purchase.json, TD-TC-038202.step2.timeout-reversal.json, TD-TC-038202.step3.timeout-reversal.json, TD-TC-038202.step4.timeout-reversal.json<br>TC-038203 → TD-TC-038203.step1.purchase.json, TD-TC-038203.step2.reversal.json, TD-TC-038203.step3.totals.json<br>TC-038204 → TD-TC-038204.step1.purchase.json, TD-TC-038204.step2.totals.json<br>TC-038206 → TD-TC-038206.json<br>TC-038212 → TD-TC-038212.json<br>TC-038213 → TD-TC-038213.step1.purchase.json, TD-TC-038213.step2.reversal.json<br>TC-038214 → TD-TC-038214.step1.purchase.json, TD-TC-038214.step2.timeout-reversal.json<br>TC-038217 → TD-TC-038217.step1.purchase.json, TD-TC-038217.step2.timeout-reversal.json<br>TC-038218 → TD-TC-038218.step1.purchase.json, TD-TC-038218.step2.timeout-reversal.json<br>TC-038219 → TD-TC-038219.step1.purchase.json, TD-TC-038219.step2.timeout-reversal.json, TD-TC-038219.step3.timeout-reversal.json, TD-TC-038219.step4.timeout-reversal.json<br>TC-038220 → TD-TC-038220.step1.purchase.json, TD-TC-038220.step2.reversal.json, TD-TC-038220.step3.totals.json<br>TC-038221 → TD-TC-038221.step1.purchase.json, TD-TC-038221.step2.totals.json<br>TC-038223 → TD-TC-038223.json<br>TC-038229 → TD-TC-038229.json<br>TC-038230 → TD-TC-038230.step1.purchase.json, TD-TC-038230.step2.reversal.json<br>TC-038231 → TD-TC-038231.step1.purchase.json, TD-TC-038231.step2.timeout-reversal.json<br>TC-038234 → TD-TC-038234.step1.purchase.json, TD-TC-038234.step2.timeout-reversal.json<br>TC-038235 → TD-TC-038235.step1.purchase.json, TD-TC-038235.step2.timeout-reversal.json<br>TC-038236 → TD-TC-038236.step1.purchase.json, TD-TC-038236.step2.timeout-reversal.json, TD-TC-038236.step3.timeout-reversal.json, TD-TC-038236.step4.timeout-reversal.json<br>TC-038237 → TD-TC-038237.step1.purchase.json, TD-TC-038237.step2.reversal.json, TD-TC-038237.step3.totals.json<br>TC-038238 → TD-TC-038238.step1.purchase.json, TD-TC-038238.step2.totals.json<br>TC-038240 → TD-TC-038240.step1.auth-only.json, TD-TC-038240.step2.cancellation.json<br>TC-038241 → TD-TC-038241.step1.auth-only.json, TD-TC-038241.step2.completion.json<br>TC-038242 → TD-TC-038242.json<br>TC-038243 → TD-TC-038243.json<br>TC-038244 → TD-TC-038244.json<br>TC-038245 → TD-TC-038245.json<br>TC-038246 → TD-TC-038246.json<br>TC-038247 → TD-TC-038247.json<br>TC-038248 → TD-TC-038248.json<br>TC-038249 → TD-TC-038249.json<br>TC-038250 → TD-TC-038250.json<br>TC-038251 → TD-TC-038251.json<br>TC-038252 → TD-TC-038252.json<br>TC-038253 → TD-TC-038253.json<br>TC-038254 → TD-TC-038254.json<br>TC-038255 → TD-TC-038255.json<br>TC-038256 → TD-TC-038256.json<br>TC-038261 → TD-TC-038261.json<br>TC-038262 → TD-TC-038262.step1.auth-only.json, TD-TC-038262.step2.cancellation.json<br>TC-038263 → TD-TC-038263.step1.auth-only.json, TD-TC-038263.step2.completion.json<br>TC-038264 → TD-TC-038264.step1.auth-only.json, TD-TC-038264.step2.completion.json, TD-TC-038264.step3.reversal.json<br>TC-038265 → TD-TC-038265.step1.auth-only.json, TD-TC-038265.step2.completion.json, TD-TC-038265.step3.timeout-reversal.json<br>TC-038266 → TD-TC-038266.step1.auth-only.json, TD-TC-038266.step2.completion.json<br>TC-038267 → TD-TC-038267.step1.auth-only.json, TD-TC-038267.step2.completion.json<br>TC-038268 → TD-TC-038268.step1.auth-only.json, TD-TC-038268.step2.completion.json<br>TC-038269 → TD-TC-038269.step1.auth-only.json, TD-TC-038269.step2.completion.json<br>TC-038271 → TD-TC-038271.step1.auth-only.json, TD-TC-038271.step2.cancellation.json, TD-TC-038271.step3.totals.json<br>TC-038272 → TD-TC-038272.step1.auth-only.json, TD-TC-038272.step2.completion.json, TD-TC-038272.step3.totals.json<br>TC-038273 → TD-TC-038273.step1.auth-only.json, TD-TC-038273.step2.totals.json<br>TC-038274 → TD-TC-038274.json<br>TC-038275 → TD-TC-038275.json<br>TC-038276 → TD-TC-038276.json<br>TC-038277 → TD-TC-038277.json<br>TC-038279 → TD-TC-038279.json<br>TC-038280 → TD-TC-038280.json<br>TC-038282 → TD-TC-038282.json<br>TC-038283 → TD-TC-038283.json<br>TC-038284 → TD-TC-038284.json<br>TC-038286 → TD-TC-038286.json<br>TC-038287 → TD-TC-038287.json<br>TC-038288 → TD-TC-038288.json<br>TC-038289 → TD-TC-038289.json<br>TC-038290 → TD-TC-038290.json<br>TC-038291 → TD-TC-038291.json<br>TC-038292 → TD-TC-038292.json<br>TC-038293 → TD-TC-038293.json<br>TC-038294 → TD-TC-038294.json<br>TC-038295 → TD-TC-038295.json<br>TC-038296 → TD-TC-038296.json<br>TC-038297 → TD-TC-038297.json<br>TC-038298 → TD-TC-038298.json<br>TC-038299 → TD-TC-038299.json<br>TC-038300 → TD-TC-038300.json<br>TC-038301 → TD-TC-038301.json<br>TC-038306 → TD-TC-038306.json<br>TC-038307 → TD-TC-038307.json<br>TC-038308 → TD-TC-038308.step1.auth-only.json, TD-TC-038308.step2.cancellation.json<br>TC-038309 → TD-TC-038309.step1.auth-only.json, TD-TC-038309.step2.completion.json<br>TC-038310 → TD-TC-038310.step1.auth-only.json, TD-TC-038310.step2.completion.json, TD-TC-038310.step3.reversal.json<br>TC-038311 → TD-TC-038311.step1.auth-only.json, TD-TC-038311.step2.completion.json, TD-TC-038311.step3.timeout-reversal.json<br>TC-038312 → TD-TC-038312.step1.auth-only.json, TD-TC-038312.step2.completion.json<br>TC-038313 → TD-TC-038313.step1.auth-only.json, TD-TC-038313.step2.completion.json<br>TC-038314 → TD-TC-038314.step1.auth-only.json, TD-TC-038314.step2.completion.json<br>TC-038315 → TD-TC-038315.step1.auth-only.json, TD-TC-038315.step2.completion.json<br>TC-038317 → TD-TC-038317.step1.auth-only.json, TD-TC-038317.step2.cancellation.json, TD-TC-038317.step3.totals.json<br>TC-038318 → TD-TC-038318.step1.auth-only.json, TD-TC-038318.step2.completion.json, TD-TC-038318.step3.totals.json<br>TC-038319 → TD-TC-038319.step1.auth-only.json, TD-TC-038319.step2.totals.json<br>TC-038320 → TD-TC-038320.json<br>TC-038321 → TD-TC-038321.json<br>TC-038323 → TD-TC-038323.json<br>TC-038324 → TD-TC-038324.json<br>TC-038326 → TD-TC-038326.json<br>TC-038327 → TD-TC-038327.json<br>TC-038329 → TD-TC-038329.json<br>TC-038330 → TD-TC-038330.json<br>TC-038331 → TD-TC-038331.json<br>TC-038332 → TD-TC-038332.json<br>TC-038333 → TD-TC-038333.json<br>TC-038335 → TD-TC-038335.json<br>TC-038336 → TD-TC-038336.json<br>TC-038337 → TD-TC-038337.json<br>TC-038338 → TD-TC-038338.json<br>TC-038345 → TD-TC-038345.json<br>TC-038346 → TD-TC-038346.step1.auth-only.json, TD-TC-038346.step2.cancellation.json<br>TC-038347 → TD-TC-038347.step1.auth-only.json, TD-TC-038347.step2.completion.json<br>TC-038348 → TD-TC-038348.step1.auth-only.json, TD-TC-038348.step2.completion.json, TD-TC-038348.step3.reversal.json<br>TC-038349 → TD-TC-038349.step1.auth-only.json, TD-TC-038349.step2.completion.json, TD-TC-038349.step3.timeout-reversal.json<br>TC-038350 → TD-TC-038350.step1.auth-only.json, TD-TC-038350.step2.completion.json<br>TC-038351 → TD-TC-038351.step1.auth-only.json, TD-TC-038351.step2.completion.json<br>TC-038353 → TD-TC-038353.step1.auth-only.json, TD-TC-038353.step2.cancellation.json, TD-TC-038353.step3.totals.json<br>TC-038354 → TD-TC-038354.step1.auth-only.json, TD-TC-038354.step2.completion.json, TD-TC-038354.step3.totals.json<br>TC-038355 → TD-TC-038355.step1.auth-only.json, TD-TC-038355.step2.totals.json<br>TC-038358 → TD-TC-038358.json<br>TC-038359 → TD-TC-038359.json<br>TC-038362 → TD-TC-038362.json<br>TC-038364 → TD-TC-038364.json<br>TC-038365 → TD-TC-038365.json<br>TC-038366 → TD-TC-038366.json<br>TC-038367 → TD-TC-038367.json<br>TC-038368 → TD-TC-038368.json<br>TC-038370 → TD-TC-038370.json<br>TC-038371 → TD-TC-038371.json<br>TC-038372 → TD-TC-038372.json<br>TC-038373 → TD-TC-038373.json<br>TC-038380 → TD-TC-038380.json<br>TC-038381 → TD-TC-038381.step1.auth-only.json, TD-TC-038381.step2.cancellation.json<br>TC-038382 → TD-TC-038382.step1.auth-only.json, TD-TC-038382.step2.completion.json<br>TC-038383 → TD-TC-038383.step1.auth-only.json, TD-TC-038383.step2.completion.json, TD-TC-038383.step3.reversal.json<br>TC-038384 → TD-TC-038384.step1.auth-only.json, TD-TC-038384.step2.completion.json, TD-TC-038384.step3.timeout-reversal.json<br>TC-038385 → TD-TC-038385.step1.auth-only.json, TD-TC-038385.step2.completion.json<br>TC-038386 → TD-TC-038386.step1.auth-only.json, TD-TC-038386.step2.completion.json<br>TC-038388 → TD-TC-038388.step1.auth-only.json, TD-TC-038388.step2.cancellation.json, TD-TC-038388.step3.totals.json<br>TC-038389 → TD-TC-038389.step1.auth-only.json, TD-TC-038389.step2.completion.json, TD-TC-038389.step3.totals.json<br>TC-038390 → TD-TC-038390.step1.auth-only.json, TD-TC-038390.step2.totals.json<br>TC-038393 → TD-TC-038393.json<br>TC-038394 → TD-TC-038394.json<br>TC-038397 → TD-TC-038397.json<br>TC-038399 → TD-TC-038399.json<br>TC-038400 → TD-TC-038400.json<br>TC-038401 → TD-TC-038401.json<br>TC-038402 → TD-TC-038402.json<br>TC-038403 → TD-TC-038403.json<br>TC-038405 → TD-TC-038405.json<br>TC-038406 → TD-TC-038406.json<br>TC-038407 → TD-TC-038407.json<br>TC-038408 → TD-TC-038408.json<br>TC-038415 → TD-TC-038415.json<br>TC-038416 → TD-TC-038416.step1.auth-only.json, TD-TC-038416.step2.cancellation.json<br>TC-038417 → TD-TC-038417.step1.auth-only.json, TD-TC-038417.step2.completion.json<br>TC-038418 → TD-TC-038418.step1.auth-only.json, TD-TC-038418.step2.completion.json, TD-TC-038418.step3.reversal.json<br>TC-038419 → TD-TC-038419.step1.auth-only.json, TD-TC-038419.step2.completion.json, TD-TC-038419.step3.timeout-reversal.json<br>TC-038420 → TD-TC-038420.step1.auth-only.json, TD-TC-038420.step2.completion.json<br>TC-038421 → TD-TC-038421.step1.auth-only.json, TD-TC-038421.step2.completion.json<br>TC-038423 → TD-TC-038423.step1.auth-only.json, TD-TC-038423.step2.cancellation.json, TD-TC-038423.step3.totals.json<br>TC-038424 → TD-TC-038424.step1.auth-only.json, TD-TC-038424.step2.completion.json, TD-TC-038424.step3.totals.json<br>TC-038425 → TD-TC-038425.step1.auth-only.json, TD-TC-038425.step2.totals.json<br>TC-038428 → TD-TC-038428.json<br>TC-038429 → TD-TC-038429.json<br>TC-038432 → TD-TC-038432.json<br>TC-038434 → TD-TC-038434.json<br>TC-038435 → TD-TC-038435.json<br>TC-038436 → TD-TC-038436.json<br>TC-038437 → TD-TC-038437.json<br>TC-038438 → TD-TC-038438.json<br>TC-038440 → TD-TC-038440.json<br>TC-038441 → TD-TC-038441.json<br>TC-038442 → TD-TC-038442.json<br>TC-038443 → TD-TC-038443.json<br>TC-038450 → TD-TC-038450.json<br>TC-038451 → TD-TC-038451.step1.auth-only.json, TD-TC-038451.step2.cancellation.json<br>TC-038452 → TD-TC-038452.step1.auth-only.json, TD-TC-038452.step2.completion.json<br>TC-038453 → TD-TC-038453.step1.auth-only.json, TD-TC-038453.step2.completion.json, TD-TC-038453.step3.reversal.json<br>TC-038454 → TD-TC-038454.step1.auth-only.json, TD-TC-038454.step2.completion.json, TD-TC-038454.step3.timeout-reversal.json<br>TC-038455 → TD-TC-038455.step1.auth-only.json, TD-TC-038455.step2.completion.json<br>TC-038456 → TD-TC-038456.step1.auth-only.json, TD-TC-038456.step2.completion.json<br>TC-038458 → TD-TC-038458.step1.auth-only.json, TD-TC-038458.step2.cancellation.json, TD-TC-038458.step3.totals.json<br>TC-038459 → TD-TC-038459.step1.auth-only.json, TD-TC-038459.step2.completion.json, TD-TC-038459.step3.totals.json<br>TC-038460 → TD-TC-038460.step1.auth-only.json, TD-TC-038460.step2.totals.json<br>TC-038463 → TD-TC-038463.json<br>TC-038464 → TD-TC-038464.json<br>TC-038467 → TD-TC-038467.step1.return.json, TD-TC-038467.step2.void-return.json<br>TC-038468 → TD-TC-038468.json<br>TC-038471 → TD-TC-038471.step1.return.json, TD-TC-038471.step2.void-return.json<br>TC-038473 → TD-TC-038473.step1.return.json, TD-TC-038473.step2.void-return.json, TD-TC-038473.step3.totals.json<br>TC-038474 → TD-TC-038474.step1.return.json, TD-TC-038474.step2.totals.json<br>TC-038475 → TD-TC-038475.json<br>TC-038477 → TD-TC-038477.json<br>TC-038480 → TD-TC-038480.step1.return.json, TD-TC-038480.step2.void-return.json<br>TC-038482 → TD-TC-038482.step1.return.json, TD-TC-038482.step2.void-return.json, TD-TC-038482.step3.totals.json<br>TC-038483 → TD-TC-038483.step1.return.json, TD-TC-038483.step2.totals.json<br>TC-038484 → TD-TC-038484.json<br>TC-038486 → TD-TC-038486.json<br>TC-038489 → TD-TC-038489.step1.return.json, TD-TC-038489.step2.void-return.json<br>TC-038491 → TD-TC-038491.step1.return.json, TD-TC-038491.step2.void-return.json, TD-TC-038491.step3.totals.json<br>TC-038492 → TD-TC-038492.step1.return.json, TD-TC-038492.step2.totals.json<br>TC-038494 → TD-TC-038494.json<br>TC-038497 → TD-TC-038497.step1.return.json, TD-TC-038497.step2.void-return.json<br>TC-038499 → TD-TC-038499.step1.return.json, TD-TC-038499.step2.void-return.json, TD-TC-038499.step3.totals.json<br>TC-038500 → TD-TC-038500.step1.return.json, TD-TC-038500.step2.totals.json<br>TC-038502 → TD-TC-038502.json<br>TC-038505 → TD-TC-038505.step1.return.json, TD-TC-038505.step2.void-return.json<br>TC-038507 → TD-TC-038507.step1.return.json, TD-TC-038507.step2.void-return.json, TD-TC-038507.step3.totals.json<br>TC-038508 → TD-TC-038508.step1.return.json, TD-TC-038508.step2.totals.json<br>TC-038510 → TD-TC-038510.json<br>TC-038513 → TD-TC-038513.step1.return.json, TD-TC-038513.step2.void-return.json<br>TC-038515 → TD-TC-038515.step1.return.json, TD-TC-038515.step2.void-return.json, TD-TC-038515.step3.totals.json<br>TC-038516 → TD-TC-038516.step1.return.json, TD-TC-038516.step2.totals.json<br>TC-038518 → TD-TC-038518.json<br>TC-038519 → TD-TC-038519.step1.balance-inquiry.json, TD-TC-038519.step2.totals.json<br>TC-038520 → TD-TC-038520.json<br>TC-038522 → TD-TC-038522.json<br>TC-038523 → TD-TC-038523.step1.balance-inquiry.json, TD-TC-038523.step2.totals.json<br>TC-038524 → TD-TC-038524.json<br>TC-038526 → TD-TC-038526.json<br>TC-038527 → TD-TC-038527.step1.balance-inquiry.json, TD-TC-038527.step2.totals.json<br>TC-038529 → TD-TC-038529.json<br>TC-038530 → TD-TC-038530.step1.balance-inquiry.json, TD-TC-038530.step2.totals.json<br>TC-038532 → TD-TC-038532.json<br>TC-038533 → TD-TC-038533.step1.balance-inquiry.json, TD-TC-038533.step2.totals.json<br>TC-038535 → TD-TC-038535.json<br>TC-038536 → TD-TC-038536.step1.balance-inquiry.json, TD-TC-038536.step2.totals.json<br>TC-038538 → TD-TC-038538.json<br>TC-038539 → TD-TC-038539.json<br>TC-038540 → TD-TC-038540.json<br>TC-038541 → TD-TC-038541.json<br>TC-038542 → TD-TC-038542.json<br>TC-038543 → TD-TC-038543.json<br>TC-038544 → TD-TC-038544.json<br>TC-038545 → TD-TC-038545.json<br>TC-038546 → TD-TC-038546.json<br>TC-038547 → TD-TC-038547.json<br>TC-038548 → TD-TC-038548.json<br>TC-038549 → TD-TC-038549.json<br>TC-038550 → TD-TC-038550.json<br>TC-038552 → TD-TC-038552.json<br>TC-038554 → TD-TC-038554.json<br>TC-038556 → TD-TC-038556.json<br>TC-038558 → TD-TC-038558.json<br>TC-038560 → TD-TC-038560.json<br>TC-038562 → TD-TC-038562.json<br>TC-038563 → TD-TC-038563.json<br>TC-038565 → TD-TC-038565.json<br>TC-038566 → TD-TC-038566.json<br>TC-038568 → TD-TC-038568.json<br>TC-038570 → TD-TC-038570.json<br>TC-038572 → TD-TC-038572.json<br>TC-038574 → TD-TC-038574.json<br>TC-038576 → TD-TC-038576.json<br>TC-038577 → TD-TC-038577.json<br>TC-038578 → TD-TC-038578.json<br>TC-038579 → TD-TC-038579.json<br>TC-038580 → TD-TC-038580.json<br>TC-038581 → TD-TC-038581.json<br>TC-038582 → TD-TC-038582.json<br>TC-038583 → TD-TC-038583.json<br>TC-038584 → TD-TC-038584.json<br>TC-038585 → TD-TC-038585.json<br>TC-038586 → TD-TC-038586.json<br>TC-038587 → TD-TC-038587.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-038135.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038136** (BR64_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038136.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560891025615330`**<br>• **Card Discretionary Block Data** = **`27022013479764960310`**<br>• **Encrypted PIN Block Data** = **`AE051C1B6C2F2E61E5534317AF9B14B12D34`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381361`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-038136.json line 10](<../../../../30_11_11_full_run/shazam_debit/test_data/TD-TC-038136.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-038151 → TD-TC-038151.step1.purchase.json, TD-TC-038151.step2.totals.json<br>TC-038169 → TD-TC-038169.step1.purchase.json, TD-TC-038169.step2.totals.json<br>TC-038187 → TD-TC-038187.step1.purchase.json, TD-TC-038187.step2.totals.json<br>TC-038204 → TD-TC-038204.step1.purchase.json, TD-TC-038204.step2.totals.json<br>TC-038221 → TD-TC-038221.step1.purchase.json, TD-TC-038221.step2.totals.json<br>TC-038238 → TD-TC-038238.step1.purchase.json, TD-TC-038238.step2.totals.json<br>TC-038272 → TD-TC-038272.step1.auth-only.json, TD-TC-038272.step2.completion.json, TD-TC-038272.step3.totals.json<br>TC-038273 → TD-TC-038273.step1.auth-only.json, TD-TC-038273.step2.totals.json<br>TC-038318 → TD-TC-038318.step1.auth-only.json, TD-TC-038318.step2.completion.json, TD-TC-038318.step3.totals.json<br>TC-038319 → TD-TC-038319.step1.auth-only.json, TD-TC-038319.step2.totals.json<br>TC-038354 → TD-TC-038354.step1.auth-only.json, TD-TC-038354.step2.completion.json, TD-TC-038354.step3.totals.json<br>TC-038355 → TD-TC-038355.step1.auth-only.json, TD-TC-038355.step2.totals.json<br>TC-038389 → TD-TC-038389.step1.auth-only.json, TD-TC-038389.step2.completion.json, TD-TC-038389.step3.totals.json<br>TC-038390 → TD-TC-038390.step1.auth-only.json, TD-TC-038390.step2.totals.json<br>TC-038424 → TD-TC-038424.step1.auth-only.json, TD-TC-038424.step2.completion.json, TD-TC-038424.step3.totals.json<br>TC-038425 → TD-TC-038425.step1.auth-only.json, TD-TC-038425.step2.totals.json<br>TC-038459 → TD-TC-038459.step1.auth-only.json, TD-TC-038459.step2.completion.json, TD-TC-038459.step3.totals.json<br>TC-038460 → TD-TC-038460.step1.auth-only.json, TD-TC-038460.step2.totals.json<br>TC-038473 → TD-TC-038473.step1.return.json, TD-TC-038473.step2.void-return.json, TD-TC-038473.step3.totals.json<br>TC-038474 → TD-TC-038474.step1.return.json, TD-TC-038474.step2.totals.json<br>TC-038482 → TD-TC-038482.step1.return.json, TD-TC-038482.step2.void-return.json, TD-TC-038482.step3.totals.json<br>TC-038483 → TD-TC-038483.step1.return.json, TD-TC-038483.step2.totals.json<br>TC-038491 → TD-TC-038491.step1.return.json, TD-TC-038491.step2.void-return.json, TD-TC-038491.step3.totals.json<br>TC-038492 → TD-TC-038492.step1.return.json, TD-TC-038492.step2.totals.json<br>TC-038499 → TD-TC-038499.step1.return.json, TD-TC-038499.step2.void-return.json, TD-TC-038499.step3.totals.json<br>TC-038500 → TD-TC-038500.step1.return.json, TD-TC-038500.step2.totals.json<br>TC-038507 → TD-TC-038507.step1.return.json, TD-TC-038507.step2.void-return.json, TD-TC-038507.step3.totals.json<br>TC-038508 → TD-TC-038508.step1.return.json, TD-TC-038508.step2.totals.json<br>TC-038515 → TD-TC-038515.step1.return.json, TD-TC-038515.step2.void-return.json, TD-TC-038515.step3.totals.json<br>TC-038516 → TD-TC-038516.step1.return.json, TD-TC-038516.step2.totals.json<br>TC-038519 → TD-TC-038519.step1.balance-inquiry.json, TD-TC-038519.step2.totals.json<br>TC-038523 → TD-TC-038523.step1.balance-inquiry.json, TD-TC-038523.step2.totals.json<br>TC-038527 → TD-TC-038527.step1.balance-inquiry.json, TD-TC-038527.step2.totals.json<br>TC-038530 → TD-TC-038530.step1.balance-inquiry.json, TD-TC-038530.step2.totals.json<br>TC-038533 → TD-TC-038533.step1.balance-inquiry.json, TD-TC-038533.step2.totals.json<br>TC-038536 → TD-TC-038536.step1.balance-inquiry.json, TD-TC-038536.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038151** (BR64_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-038151.step1.purchase.json`, `TD-TC-038151.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-038151.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562860205209170`**<br>• **Card Discretionary Block Data** = **`29092011420137493310`**<br>• **Encrypted PIN Block Data** = **`733A0435799E36368DBD005624557F60D1C1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381511`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038151.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`B4S3SDZU`**<br>• **Software Version** = **`G75AF3WW`**<br>• **Firmware Version** = **`DJSBA38R`**<br>• **Sequence Number** = **`381512`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-038151.step2.totals.json line 20](<../../../../30_11_11_full_run/shazam_debit/test_data/TD-TC-038151.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**145 TCs** (Main)<br>TC-038143 → TD-TC-038143.step1.purchase.json, TD-TC-038143.step2.reversal.json<br>TC-038144 → TD-TC-038144.step1.purchase.json, TD-TC-038144.step2.timeout-reversal.json<br>TC-038145 → TD-TC-038145.step1.purchase.json, TD-TC-038145.step2.timeout-reversal.json, TD-TC-038145.step3.timeout-reversal.json<br>TC-038147 → TD-TC-038147.step1.purchase.json, TD-TC-038147.step2.timeout-reversal.json<br>TC-038148 → TD-TC-038148.step1.purchase.json, TD-TC-038148.step2.timeout-reversal.json<br>TC-038149 → TD-TC-038149.step1.purchase.json, TD-TC-038149.step2.timeout-reversal.json, TD-TC-038149.step3.timeout-reversal.json, TD-TC-038149.step4.timeout-reversal.json<br>TC-038150 → TD-TC-038150.step1.purchase.json, TD-TC-038150.step2.reversal.json, TD-TC-038150.step3.totals.json<br>TC-038161 → TD-TC-038161.step1.purchase.json, TD-TC-038161.step2.reversal.json<br>TC-038162 → TD-TC-038162.step1.purchase.json, TD-TC-038162.step2.timeout-reversal.json<br>TC-038163 → TD-TC-038163.step1.purchase.json, TD-TC-038163.step2.timeout-reversal.json, TD-TC-038163.step3.timeout-reversal.json<br>TC-038165 → TD-TC-038165.step1.purchase.json, TD-TC-038165.step2.timeout-reversal.json<br>TC-038166 → TD-TC-038166.step1.purchase.json, TD-TC-038166.step2.timeout-reversal.json<br>TC-038167 → TD-TC-038167.step1.purchase.json, TD-TC-038167.step2.timeout-reversal.json, TD-TC-038167.step3.timeout-reversal.json, TD-TC-038167.step4.timeout-reversal.json<br>TC-038168 → TD-TC-038168.step1.purchase.json, TD-TC-038168.step2.reversal.json, TD-TC-038168.step3.totals.json<br>TC-038179 → TD-TC-038179.step1.purchase.json, TD-TC-038179.step2.reversal.json<br>TC-038180 → TD-TC-038180.step1.purchase.json, TD-TC-038180.step2.timeout-reversal.json<br>TC-038181 → TD-TC-038181.step1.purchase.json, TD-TC-038181.step2.timeout-reversal.json, TD-TC-038181.step3.timeout-reversal.json<br>TC-038183 → TD-TC-038183.step1.purchase.json, TD-TC-038183.step2.timeout-reversal.json<br>TC-038184 → TD-TC-038184.step1.purchase.json, TD-TC-038184.step2.timeout-reversal.json<br>TC-038185 → TD-TC-038185.step1.purchase.json, TD-TC-038185.step2.timeout-reversal.json, TD-TC-038185.step3.timeout-reversal.json, TD-TC-038185.step4.timeout-reversal.json<br>TC-038186 → TD-TC-038186.step1.purchase.json, TD-TC-038186.step2.reversal.json, TD-TC-038186.step3.totals.json<br>TC-038196 → TD-TC-038196.step1.purchase.json, TD-TC-038196.step2.reversal.json<br>TC-038197 → TD-TC-038197.step1.purchase.json, TD-TC-038197.step2.timeout-reversal.json<br>TC-038198 → TD-TC-038198.step1.purchase.json, TD-TC-038198.step2.timeout-reversal.json, TD-TC-038198.step3.timeout-reversal.json<br>TC-038200 → TD-TC-038200.step1.purchase.json, TD-TC-038200.step2.timeout-reversal.json<br>TC-038201 → TD-TC-038201.step1.purchase.json, TD-TC-038201.step2.timeout-reversal.json<br>TC-038202 → TD-TC-038202.step1.purchase.json, TD-TC-038202.step2.timeout-reversal.json, TD-TC-038202.step3.timeout-reversal.json, TD-TC-038202.step4.timeout-reversal.json<br>TC-038203 → TD-TC-038203.step1.purchase.json, TD-TC-038203.step2.reversal.json, TD-TC-038203.step3.totals.json<br>TC-038213 → TD-TC-038213.step1.purchase.json, TD-TC-038213.step2.reversal.json<br>TC-038214 → TD-TC-038214.step1.purchase.json, TD-TC-038214.step2.timeout-reversal.json<br>TC-038215 → TD-TC-038215.step1.purchase.json, TD-TC-038215.step2.timeout-reversal.json, TD-TC-038215.step3.timeout-reversal.json<br>TC-038217 → TD-TC-038217.step1.purchase.json, TD-TC-038217.step2.timeout-reversal.json<br>TC-038218 → TD-TC-038218.step1.purchase.json, TD-TC-038218.step2.timeout-reversal.json<br>TC-038219 → TD-TC-038219.step1.purchase.json, TD-TC-038219.step2.timeout-reversal.json, TD-TC-038219.step3.timeout-reversal.json, TD-TC-038219.step4.timeout-reversal.json<br>TC-038220 → TD-TC-038220.step1.purchase.json, TD-TC-038220.step2.reversal.json, TD-TC-038220.step3.totals.json<br>TC-038230 → TD-TC-038230.step1.purchase.json, TD-TC-038230.step2.reversal.json<br>TC-038231 → TD-TC-038231.step1.purchase.json, TD-TC-038231.step2.timeout-reversal.json<br>TC-038232 → TD-TC-038232.step1.purchase.json, TD-TC-038232.step2.timeout-reversal.json, TD-TC-038232.step3.timeout-reversal.json<br>TC-038234 → TD-TC-038234.step1.purchase.json, TD-TC-038234.step2.timeout-reversal.json<br>TC-038235 → TD-TC-038235.step1.purchase.json, TD-TC-038235.step2.timeout-reversal.json<br>TC-038236 → TD-TC-038236.step1.purchase.json, TD-TC-038236.step2.timeout-reversal.json, TD-TC-038236.step3.timeout-reversal.json, TD-TC-038236.step4.timeout-reversal.json<br>TC-038237 → TD-TC-038237.step1.purchase.json, TD-TC-038237.step2.reversal.json, TD-TC-038237.step3.totals.json<br>TC-038240 → TD-TC-038240.step1.auth-only.json, TD-TC-038240.step2.cancellation.json<br>TC-038262 → TD-TC-038262.step1.auth-only.json, TD-TC-038262.step2.cancellation.json<br>TC-038264 → TD-TC-038264.step1.auth-only.json, TD-TC-038264.step2.completion.json, TD-TC-038264.step3.reversal.json<br>TC-038265 → TD-TC-038265.step1.auth-only.json, TD-TC-038265.step2.completion.json, TD-TC-038265.step3.timeout-reversal.json<br>TC-038270 → TD-TC-038270.step1.auth-only.json, TD-TC-038270.step2.cancellation.json, TD-TC-038270.step3.cancellation.json<br>TC-038271 → TD-TC-038271.step1.auth-only.json, TD-TC-038271.step2.cancellation.json, TD-TC-038271.step3.totals.json<br>TC-038286 → TD-TC-038286.json<br>TC-038308 → TD-TC-038308.step1.auth-only.json, TD-TC-038308.step2.cancellation.json<br>TC-038310 → TD-TC-038310.step1.auth-only.json, TD-TC-038310.step2.completion.json, TD-TC-038310.step3.reversal.json<br>TC-038311 → TD-TC-038311.step1.auth-only.json, TD-TC-038311.step2.completion.json, TD-TC-038311.step3.timeout-reversal.json<br>TC-038316 → TD-TC-038316.step1.auth-only.json, TD-TC-038316.step2.cancellation.json, TD-TC-038316.step3.cancellation.json<br>TC-038317 → TD-TC-038317.step1.auth-only.json, TD-TC-038317.step2.cancellation.json, TD-TC-038317.step3.totals.json<br>TC-038346 → TD-TC-038346.step1.auth-only.json, TD-TC-038346.step2.cancellation.json<br>TC-038348 → TD-TC-038348.step1.auth-only.json, TD-TC-038348.step2.completion.json, TD-TC-038348.step3.reversal.json<br>TC-038349 → TD-TC-038349.step1.auth-only.json, TD-TC-038349.step2.completion.json, TD-TC-038349.step3.timeout-reversal.json<br>TC-038352 → TD-TC-038352.step1.auth-only.json, TD-TC-038352.step2.cancellation.json, TD-TC-038352.step3.cancellation.json<br>TC-038353 → TD-TC-038353.step1.auth-only.json, TD-TC-038353.step2.cancellation.json, TD-TC-038353.step3.totals.json<br>TC-038381 → TD-TC-038381.step1.auth-only.json, TD-TC-038381.step2.cancellation.json<br>TC-038383 → TD-TC-038383.step1.auth-only.json, TD-TC-038383.step2.completion.json, TD-TC-038383.step3.reversal.json<br>TC-038384 → TD-TC-038384.step1.auth-only.json, TD-TC-038384.step2.completion.json, TD-TC-038384.step3.timeout-reversal.json<br>TC-038387 → TD-TC-038387.step1.auth-only.json, TD-TC-038387.step2.cancellation.json, TD-TC-038387.step3.cancellation.json<br>TC-038388 → TD-TC-038388.step1.auth-only.json, TD-TC-038388.step2.cancellation.json, TD-TC-038388.step3.totals.json<br>TC-038416 → TD-TC-038416.step1.auth-only.json, TD-TC-038416.step2.cancellation.json<br>TC-038418 → TD-TC-038418.step1.auth-only.json, TD-TC-038418.step2.completion.json, TD-TC-038418.step3.reversal.json<br>TC-038419 → TD-TC-038419.step1.auth-only.json, TD-TC-038419.step2.completion.json, TD-TC-038419.step3.timeout-reversal.json<br>TC-038422 → TD-TC-038422.step1.auth-only.json, TD-TC-038422.step2.cancellation.json, TD-TC-038422.step3.cancellation.json<br>TC-038423 → TD-TC-038423.step1.auth-only.json, TD-TC-038423.step2.cancellation.json, TD-TC-038423.step3.totals.json<br>TC-038451 → TD-TC-038451.step1.auth-only.json, TD-TC-038451.step2.cancellation.json<br>TC-038453 → TD-TC-038453.step1.auth-only.json, TD-TC-038453.step2.completion.json, TD-TC-038453.step3.reversal.json<br>TC-038454 → TD-TC-038454.step1.auth-only.json, TD-TC-038454.step2.completion.json, TD-TC-038454.step3.timeout-reversal.json<br>TC-038457 → TD-TC-038457.step1.auth-only.json, TD-TC-038457.step2.cancellation.json, TD-TC-038457.step3.cancellation.json<br>TC-038458 → TD-TC-038458.step1.auth-only.json, TD-TC-038458.step2.cancellation.json, TD-TC-038458.step3.totals.json<br>TC-038467 → TD-TC-038467.step1.return.json, TD-TC-038467.step2.void-return.json<br>TC-038468 → TD-TC-038468.json<br>TC-038469 → TD-TC-038469.step1.return.json, TD-TC-038469.step2.void-return.json<br>TC-038470 → TD-TC-038470.step1.return.json, TD-TC-038470.step2.void-return.json<br>TC-038471 → TD-TC-038471.step1.return.json, TD-TC-038471.step2.void-return.json<br>TC-038472 → TD-TC-038472.step1.return.json, TD-TC-038472.step2.void-return.json, TD-TC-038472.step3.void-return.json<br>TC-038473 → TD-TC-038473.step1.return.json, TD-TC-038473.step2.void-return.json, TD-TC-038473.step3.totals.json<br>TC-038474 → TD-TC-038474.step1.return.json, TD-TC-038474.step2.totals.json<br>TC-038475 → TD-TC-038475.json<br>TC-038477 → TD-TC-038477.json<br>TC-038478 → TD-TC-038478.step1.return.json, TD-TC-038478.step2.void-return.json<br>TC-038479 → TD-TC-038479.step1.return.json, TD-TC-038479.step2.void-return.json<br>TC-038480 → TD-TC-038480.step1.return.json, TD-TC-038480.step2.void-return.json<br>TC-038481 → TD-TC-038481.step1.return.json, TD-TC-038481.step2.void-return.json, TD-TC-038481.step3.void-return.json<br>TC-038482 → TD-TC-038482.step1.return.json, TD-TC-038482.step2.void-return.json, TD-TC-038482.step3.totals.json<br>TC-038483 → TD-TC-038483.step1.return.json, TD-TC-038483.step2.totals.json<br>TC-038484 → TD-TC-038484.json<br>TC-038486 → TD-TC-038486.json<br>TC-038487 → TD-TC-038487.step1.return.json, TD-TC-038487.step2.void-return.json<br>TC-038488 → TD-TC-038488.step1.return.json, TD-TC-038488.step2.void-return.json<br>TC-038489 → TD-TC-038489.step1.return.json, TD-TC-038489.step2.void-return.json<br>TC-038490 → TD-TC-038490.step1.return.json, TD-TC-038490.step2.void-return.json, TD-TC-038490.step3.void-return.json<br>TC-038491 → TD-TC-038491.step1.return.json, TD-TC-038491.step2.void-return.json, TD-TC-038491.step3.totals.json<br>TC-038492 → TD-TC-038492.step1.return.json, TD-TC-038492.step2.totals.json<br>TC-038494 → TD-TC-038494.json<br>TC-038495 → TD-TC-038495.step1.return.json, TD-TC-038495.step2.void-return.json<br>TC-038496 → TD-TC-038496.step1.return.json, TD-TC-038496.step2.void-return.json<br>TC-038497 → TD-TC-038497.step1.return.json, TD-TC-038497.step2.void-return.json<br>TC-038498 → TD-TC-038498.step1.return.json, TD-TC-038498.step2.void-return.json, TD-TC-038498.step3.void-return.json<br>TC-038499 → TD-TC-038499.step1.return.json, TD-TC-038499.step2.void-return.json, TD-TC-038499.step3.totals.json<br>TC-038500 → TD-TC-038500.step1.return.json, TD-TC-038500.step2.totals.json<br>TC-038502 → TD-TC-038502.json<br>TC-038503 → TD-TC-038503.step1.return.json, TD-TC-038503.step2.void-return.json<br>TC-038504 → TD-TC-038504.step1.return.json, TD-TC-038504.step2.void-return.json<br>TC-038505 → TD-TC-038505.step1.return.json, TD-TC-038505.step2.void-return.json<br>TC-038506 → TD-TC-038506.step1.return.json, TD-TC-038506.step2.void-return.json, TD-TC-038506.step3.void-return.json<br>TC-038507 → TD-TC-038507.step1.return.json, TD-TC-038507.step2.void-return.json, TD-TC-038507.step3.totals.json<br>TC-038508 → TD-TC-038508.step1.return.json, TD-TC-038508.step2.totals.json<br>TC-038510 → TD-TC-038510.json<br>TC-038511 → TD-TC-038511.step1.return.json, TD-TC-038511.step2.void-return.json<br>TC-038512 → TD-TC-038512.step1.return.json, TD-TC-038512.step2.void-return.json<br>TC-038513 → TD-TC-038513.step1.return.json, TD-TC-038513.step2.void-return.json<br>TC-038514 → TD-TC-038514.step1.return.json, TD-TC-038514.step2.void-return.json, TD-TC-038514.step3.void-return.json<br>TC-038515 → TD-TC-038515.step1.return.json, TD-TC-038515.step2.void-return.json, TD-TC-038515.step3.totals.json<br>TC-038516 → TD-TC-038516.step1.return.json, TD-TC-038516.step2.totals.json<br>TC-038518 → TD-TC-038518.json<br>TC-038519 → TD-TC-038519.step1.balance-inquiry.json, TD-TC-038519.step2.totals.json<br>TC-038520 → TD-TC-038520.json<br>TC-038522 → TD-TC-038522.json<br>TC-038523 → TD-TC-038523.step1.balance-inquiry.json, TD-TC-038523.step2.totals.json<br>TC-038524 → TD-TC-038524.json<br>TC-038526 → TD-TC-038526.json<br>TC-038527 → TD-TC-038527.step1.balance-inquiry.json, TD-TC-038527.step2.totals.json<br>TC-038529 → TD-TC-038529.json<br>TC-038530 → TD-TC-038530.step1.balance-inquiry.json, TD-TC-038530.step2.totals.json<br>TC-038532 → TD-TC-038532.json<br>TC-038533 → TD-TC-038533.step1.balance-inquiry.json, TD-TC-038533.step2.totals.json<br>TC-038535 → TD-TC-038535.json<br>TC-038536 → TD-TC-038536.step1.balance-inquiry.json, TD-TC-038536.step2.totals.json<br>TC-038551 → TD-TC-038551.step1.purchase.json, TD-TC-038551.step2.reversal.json, TD-TC-038551.step3.reversal.json<br>TC-038553 → TD-TC-038553.step1.purchase.json, TD-TC-038553.step2.reversal.json, TD-TC-038553.step3.reversal.json<br>TC-038555 → TD-TC-038555.step1.purchase.json, TD-TC-038555.step2.reversal.json, TD-TC-038555.step3.reversal.json<br>TC-038557 → TD-TC-038557.step1.purchase.json, TD-TC-038557.step2.reversal.json, TD-TC-038557.step3.reversal.json<br>TC-038559 → TD-TC-038559.step1.purchase.json, TD-TC-038559.step2.reversal.json, TD-TC-038559.step3.reversal.json<br>TC-038561 → TD-TC-038561.step1.purchase.json, TD-TC-038561.step2.reversal.json, TD-TC-038561.step3.reversal.json<br>TC-038576 → TD-TC-038576.json<br>TC-038577 → TD-TC-038577.json<br>TC-038578 → TD-TC-038578.json<br>TC-038579 → TD-TC-038579.json<br>TC-038580 → TD-TC-038580.json<br>TC-038581 → TD-TC-038581.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-038135.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038143** (BR64_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-038143.step1.purchase.json`, `TD-TC-038143.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-038143.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561034969763753`**<br>• **Card Discretionary Block Data** = **`30012013169586161510`**<br>• **Encrypted PIN Block Data** = **`7D6B2B01A99419B7A41AE6CD8FB890B70EB5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038143.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561034969763753`**<br>• **Card Discretionary Block Data** = **`3001`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381431`**<br>• **Approval Number** = **`R06I4X`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/shazam_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-038243 → TD-TC-038243.json<br>TC-038250 → TD-TC-038250.json<br>TC-038251 → TD-TC-038251.json<br>TC-038261 → TD-TC-038261.json<br>TC-038288 → TD-TC-038288.json<br>TC-038295 → TD-TC-038295.json<br>TC-038296 → TD-TC-038296.json<br>TC-038306 → TD-TC-038306.json<br>TC-038327 → TD-TC-038327.json<br>TC-038335 → TD-TC-038335.json<br>TC-038345 → TD-TC-038345.json<br>TC-038362 → TD-TC-038362.json<br>TC-038370 → TD-TC-038370.json<br>TC-038380 → TD-TC-038380.json<br>TC-038397 → TD-TC-038397.json<br>TC-038405 → TD-TC-038405.json<br>TC-038415 → TD-TC-038415.json<br>TC-038432 → TD-TC-038432.json<br>TC-038440 → TD-TC-038440.json<br>TC-038450 → TD-TC-038450.json<br>TC-038588 → TD-TC-038588.json<br>TC-038590 → TD-TC-038590.json<br>TC-038591 → TD-TC-038591.json<br>TC-038592 → TD-TC-038592.json<br>TC-038593 → TD-TC-038593.json<br>TC-038595 → TD-TC-038595.json<br>TC-038596 → TD-TC-038596.json<br>TC-038597 → TD-TC-038597.json<br>TC-038598 → TD-TC-038598.json<br>TC-038601 → TD-TC-038601.json<br>TC-038602 → TD-TC-038602.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038243** (BR64_TS7_TC5)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-038243.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560889318374581`**<br>• **Card Discretionary Block Data** = **`29072018523793578510`**<br>• **Encrypted PIN Block Data** = **`92808C0C15BC7B132F5480B010E810334142`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`382431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 103](<../../../../30_11_11_full_run/shazam_debit/test_cases/test_cases.jsonl#L103>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-038603 → TD-TC-038603.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038603** (BR64_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-038603.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532461979065992`**<br>• **Card Discretionary Block Data** = **`28042012678325322910`**<br>• **Encrypted PIN Block Data** = **`0737E41E81A48E956CEE908BEA04EBF3FFF8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386031`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 412](<../../../../30_11_11_full_run/shazam_debit/test_cases/test_cases.jsonl#L412>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-038135`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-038135 and its test data; several acceptable codes without a stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `aef4d663`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038135** (BR64_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-038135.step1.purchase.json`, `TD-TC-038135.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 2`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-038135 and its test data; several acceptable codes without a stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-038272`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C7 (30-11): opened TD-TC-038272.step2.completion.json: no Segment 130 after an EMV contact Auth Only; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `e63172e5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038272** (BR64_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-038272.step1.auth-only.json`, `TD-TC-038272.step2.completion.json`, `TD-TC-038272.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-038272.step2.completion.json: no Segment 130 after an EMV contact Auth Only; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-038272`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C8 (30-11): opened TD-TC-038272.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `81585443`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038272** (BR64_TS7_TC34)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-038272.step1.auth-only.json`, `TD-TC-038272.step2.completion.json`, `TD-TC-038272.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-038272.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-038474`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-038474 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `a2811b4f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038474** (BR64_TS13_TC9)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-038474.step1.return.json`, `TD-TC-038474.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-038474 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-038138 → TD-TC-038138.step1.purchase.json, TD-TC-038138.step2.reversal.json<br>TC-038141 → TD-TC-038141.step1.purchase.json, TD-TC-038141.step2.timeout-reversal.json<br>TC-038156 → TD-TC-038156.step1.purchase.json, TD-TC-038156.step2.reversal.json<br>TC-038159 → TD-TC-038159.step1.purchase.json, TD-TC-038159.step2.timeout-reversal.json<br>TC-038174 → TD-TC-038174.step1.purchase.json, TD-TC-038174.step2.reversal.json<br>TC-038177 → TD-TC-038177.step1.purchase.json, TD-TC-038177.step2.timeout-reversal.json<br>TC-038191 → TD-TC-038191.step1.purchase.json, TD-TC-038191.step2.reversal.json<br>TC-038194 → TD-TC-038194.step1.purchase.json, TD-TC-038194.step2.timeout-reversal.json<br>TC-038208 → TD-TC-038208.step1.purchase.json, TD-TC-038208.step2.reversal.json<br>TC-038211 → TD-TC-038211.step1.purchase.json, TD-TC-038211.step2.timeout-reversal.json<br>TC-038225 → TD-TC-038225.step1.purchase.json, TD-TC-038225.step2.reversal.json<br>TC-038228 → TD-TC-038228.step1.purchase.json, TD-TC-038228.step2.timeout-reversal.json<br>TC-038258 → TD-TC-038258.step1.auth-only.json, TD-TC-038258.step2.cancellation.json<br>TC-038260 → TD-TC-038260.step1.auth-only.json, TD-TC-038260.step2.completion.json<br>TC-038303 → TD-TC-038303.step1.auth-only.json, TD-TC-038303.step2.cancellation.json<br>TC-038305 → TD-TC-038305.step1.auth-only.json, TD-TC-038305.step2.completion.json<br>TC-038342 → TD-TC-038342.step1.auth-only.json, TD-TC-038342.step2.cancellation.json<br>TC-038344 → TD-TC-038344.step1.auth-only.json, TD-TC-038344.step2.completion.json<br>TC-038377 → TD-TC-038377.step1.auth-only.json, TD-TC-038377.step2.cancellation.json<br>TC-038379 → TD-TC-038379.step1.auth-only.json, TD-TC-038379.step2.completion.json<br>TC-038412 → TD-TC-038412.step1.auth-only.json, TD-TC-038412.step2.cancellation.json<br>TC-038414 → TD-TC-038414.step1.auth-only.json, TD-TC-038414.step2.completion.json<br>TC-038447 → TD-TC-038447.step1.auth-only.json, TD-TC-038447.step2.cancellation.json<br>TC-038449 → TD-TC-038449.step1.auth-only.json, TD-TC-038449.step2.completion.json<br>TC-038470 → TD-TC-038470.step1.return.json, TD-TC-038470.step2.void-return.json<br>TC-038479 → TD-TC-038479.step1.return.json, TD-TC-038479.step2.void-return.json<br>TC-038488 → TD-TC-038488.step1.return.json, TD-TC-038488.step2.void-return.json<br>TC-038496 → TD-TC-038496.step1.return.json, TD-TC-038496.step2.void-return.json<br>TC-038504 → TD-TC-038504.step1.return.json, TD-TC-038504.step2.void-return.json<br>TC-038512 → TD-TC-038512.step1.return.json, TD-TC-038512.step2.void-return.json<br>TC-038595 → TD-TC-038595.json<br>TC-038596 → TD-TC-038596.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038138** (BR64_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038138.step1.purchase.json`, `TD-TC-038138.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-038138.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-038137`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-038137 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, so the Prompt Code is valid for this Shazam Debit card; the Sequence Number change is the only intended break<br><br>**Conclusion:** validator expects card type 020 Credit<br><br>**Recorded review:** `a94c94c5`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038137** (BR64_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-038137.step1.purchase.json`, `TD-TC-038137.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (card type 011)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-038137 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, so the Prompt Code is valid for this Shazam Debit card; the Sequence Number change is the only intended break<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-038285`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TD-TC-038285.json and spec p.95 (10.2.2): the debit supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator: premise not in ATL105<br><br>**Recorded review:** `d7fd1450`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038285** (BR64_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) → declined<br>**File:** `TD-TC-038285.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C011 (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Shazam Debit card type 011, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-038285.json and spec p.95 (10.2.2): the debit supported list does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: premise not in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-038135`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-038135 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, valid for this Shazam Debit card<br><br>**Conclusion:** validator expects card type 020 Credit<br><br>**Recorded review:** `25da6b38`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038135** (BR64_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-038135.step1.purchase.json`, `TD-TC-038135.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011 (card type 011)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-038135 steps 1-2 and Appendix E-2b on compendium p.274: 011 is the documented Debit checking card type, valid for this Shazam Debit card<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-038594`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-038594.json: the negative test (N-C7) omits Standard Message Data Segment 100 (only Segment 111 is sent), so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is omission of Segment 100<br><br>**Recorded review:** `bd649988`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_debit/Shazam_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038594** (BR64_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-038594.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-038594.json: the negative test (N-C7) omits Standard Message Data Segment 100 (only Segment 111 is sent), so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is omission of Segment 100

</td>
</tr>
</tbody>
</table>
