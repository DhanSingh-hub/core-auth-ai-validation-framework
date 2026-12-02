# Run Set 30-11-2026: Defect Sheet (A Toda Hora Banco Popular Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-67b2e403aa`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_banco_popular_debit:main:20261130-221439-f82b6b` (status `finalized`)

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

**Main:** [A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `a_toda_hora_banco_popular_debit@20261130-221439-f82b6b`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-027204 → TD-TC-027204.step1.auth-only.json, TD-TC-027204.step2.completion.json, TD-TC-027204.step3.totals.json<br>TC-027205 → TD-TC-027205.step1.auth-only.json, TD-TC-027205.step2.totals.json<br>TC-027243 → TD-TC-027243.step1.auth-only.json, TD-TC-027243.step2.completion.json, TD-TC-027243.step3.totals.json<br>TC-027244 → TD-TC-027244.step1.auth-only.json, TD-TC-027244.step2.totals.json<br>TC-027278 → TD-TC-027278.step1.auth-only.json, TD-TC-027278.step2.completion.json, TD-TC-027278.step3.totals.json<br>TC-027279 → TD-TC-027279.step1.auth-only.json, TD-TC-027279.step2.totals.json<br>TC-027313 → TD-TC-027313.step1.auth-only.json, TD-TC-027313.step2.completion.json, TD-TC-027313.step3.totals.json<br>TC-027314 → TD-TC-027314.step1.auth-only.json, TD-TC-027314.step2.totals.json<br>TC-027326 → TD-TC-027326.step1.return.json, TD-TC-027326.step2.void-return.json, TD-TC-027326.step3.totals.json<br>TC-027335 → TD-TC-027335.step1.return.json, TD-TC-027335.step2.void-return.json, TD-TC-027335.step3.totals.json<br>TC-027344 → TD-TC-027344.step1.return.json, TD-TC-027344.step2.void-return.json, TD-TC-027344.step3.totals.json<br>TC-027353 → TD-TC-027353.step1.return.json, TD-TC-027353.step2.void-return.json, TD-TC-027353.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027204** (BR36_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-027204.step1.auth-only.json`, `TD-TC-027204.step2.completion.json`, `TD-TC-027204.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027204.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5561135117407068`**<br>• **Card Discretionary Block Data** = **`31071014639174385410`**<br>• **Encrypted PIN Block Data** = **`896D7D0D6115940289F64D292AB9B1012797`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`272041`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-027204.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561135117407068`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`272041`**<br>• **Approval Number** = **`UJ8FTW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-027204.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`661FDL3R`**<br>• **Software Version** = **`X7U1CY1Q`**<br>• **Firmware Version** = **`FQSF0J42`**<br>• **Sequence Number** = **`272042`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-027204.step3.totals.json line 5](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data/TD-TC-027204.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-027104 → TD-TC-027104.step1.purchase.json, TD-TC-027104.step2.reversal.json<br>TC-027105 → TD-TC-027105.step1.purchase.json, TD-TC-027105.step2.timeout-reversal.json<br>TC-027106 → TD-TC-027106.step1.purchase.json, TD-TC-027106.step2.timeout-reversal.json<br>TC-027107 → TD-TC-027107.step1.purchase.json, TD-TC-027107.step2.timeout-reversal.json<br>TC-027111 → TD-TC-027111.step1.purchase.json, TD-TC-027111.step2.timeout-reversal.json, TD-TC-027111.step3.timeout-reversal.json<br>TC-027112 → TD-TC-027112.step1.purchase.json, TD-TC-027112.step2.timeout-reversal.json<br>TC-027121 → TD-TC-027121.step1.purchase.json, TD-TC-027121.step2.reversal.json<br>TC-027122 → TD-TC-027122.step1.purchase.json, TD-TC-027122.step2.reversal.json<br>TC-027123 → TD-TC-027123.step1.purchase.json, TD-TC-027123.step2.timeout-reversal.json<br>TC-027124 → TD-TC-027124.step1.purchase.json, TD-TC-027124.step2.timeout-reversal.json<br>TC-027125 → TD-TC-027125.step1.purchase.json, TD-TC-027125.step2.timeout-reversal.json<br>TC-027129 → TD-TC-027129.step1.purchase.json, TD-TC-027129.step2.timeout-reversal.json, TD-TC-027129.step3.timeout-reversal.json<br>TC-027130 → TD-TC-027130.step1.purchase.json, TD-TC-027130.step2.timeout-reversal.json<br>TC-027139 → TD-TC-027139.step1.purchase.json, TD-TC-027139.step2.reversal.json<br>TC-027140 → TD-TC-027140.step1.purchase.json, TD-TC-027140.step2.reversal.json<br>TC-027141 → TD-TC-027141.step1.purchase.json, TD-TC-027141.step2.timeout-reversal.json<br>TC-027142 → TD-TC-027142.step1.purchase.json, TD-TC-027142.step2.timeout-reversal.json<br>TC-027143 → TD-TC-027143.step1.purchase.json, TD-TC-027143.step2.timeout-reversal.json<br>TC-027147 → TD-TC-027147.step1.purchase.json, TD-TC-027147.step2.timeout-reversal.json, TD-TC-027147.step3.timeout-reversal.json<br>TC-027148 → TD-TC-027148.step1.purchase.json, TD-TC-027148.step2.timeout-reversal.json<br>TC-027157 → TD-TC-027157.step1.purchase.json, TD-TC-027157.step2.reversal.json<br>TC-027158 → TD-TC-027158.step1.purchase.json, TD-TC-027158.step2.reversal.json<br>TC-027159 → TD-TC-027159.step1.purchase.json, TD-TC-027159.step2.timeout-reversal.json<br>TC-027160 → TD-TC-027160.step1.purchase.json, TD-TC-027160.step2.timeout-reversal.json<br>TC-027161 → TD-TC-027161.step1.purchase.json, TD-TC-027161.step2.timeout-reversal.json<br>TC-027165 → TD-TC-027165.step1.purchase.json, TD-TC-027165.step2.timeout-reversal.json, TD-TC-027165.step3.timeout-reversal.json<br>TC-027166 → TD-TC-027166.step1.purchase.json, TD-TC-027166.step2.timeout-reversal.json<br>TC-027190 → TD-TC-027190.step1.auth-only.json, TD-TC-027190.step2.cancellation.json<br>TC-027191 → TD-TC-027191.step1.auth-only.json, TD-TC-027191.step2.cancellation.json<br>TC-027192 → TD-TC-027192.step1.auth-only.json, TD-TC-027192.step2.completion.json<br>TC-027193 → TD-TC-027193.step1.auth-only.json, TD-TC-027193.step2.completion.json<br>TC-027202 → TD-TC-027202.step1.auth-only.json, TD-TC-027202.step2.cancellation.json, TD-TC-027202.step3.cancellation.json<br>TC-027206 → TD-TC-027206.step1.auth-only.json, TD-TC-027206.step2.completion.json<br>TC-027213 → TD-TC-027213.json<br>TC-027229 → TD-TC-027229.step1.auth-only.json, TD-TC-027229.step2.cancellation.json<br>TC-027230 → TD-TC-027230.step1.auth-only.json, TD-TC-027230.step2.cancellation.json<br>TC-027231 → TD-TC-027231.step1.auth-only.json, TD-TC-027231.step2.completion.json<br>TC-027232 → TD-TC-027232.step1.auth-only.json, TD-TC-027232.step2.completion.json<br>TC-027241 → TD-TC-027241.step1.auth-only.json, TD-TC-027241.step2.cancellation.json, TD-TC-027241.step3.cancellation.json<br>TC-027245 → TD-TC-027245.step1.auth-only.json, TD-TC-027245.step2.completion.json<br>TC-027264 → TD-TC-027264.step1.auth-only.json, TD-TC-027264.step2.cancellation.json<br>TC-027265 → TD-TC-027265.step1.auth-only.json, TD-TC-027265.step2.cancellation.json<br>TC-027266 → TD-TC-027266.step1.auth-only.json, TD-TC-027266.step2.completion.json<br>TC-027267 → TD-TC-027267.step1.auth-only.json, TD-TC-027267.step2.completion.json<br>TC-027276 → TD-TC-027276.step1.auth-only.json, TD-TC-027276.step2.cancellation.json, TD-TC-027276.step3.cancellation.json<br>TC-027280 → TD-TC-027280.step1.auth-only.json, TD-TC-027280.step2.completion.json<br>TC-027299 → TD-TC-027299.step1.auth-only.json, TD-TC-027299.step2.cancellation.json<br>TC-027300 → TD-TC-027300.step1.auth-only.json, TD-TC-027300.step2.cancellation.json<br>TC-027301 → TD-TC-027301.step1.auth-only.json, TD-TC-027301.step2.completion.json<br>TC-027302 → TD-TC-027302.step1.auth-only.json, TD-TC-027302.step2.completion.json<br>TC-027311 → TD-TC-027311.step1.auth-only.json, TD-TC-027311.step2.cancellation.json, TD-TC-027311.step3.cancellation.json<br>TC-027315 → TD-TC-027315.step1.auth-only.json, TD-TC-027315.step2.completion.json<br>TC-027322 → TD-TC-027322.step1.return.json, TD-TC-027322.step2.void-return.json<br>TC-027323 → TD-TC-027323.step1.return.json, TD-TC-027323.step2.void-return.json<br>TC-027325 → TD-TC-027325.step1.return.json, TD-TC-027325.step2.void-return.json, TD-TC-027325.step3.void-return.json<br>TC-027331 → TD-TC-027331.step1.return.json, TD-TC-027331.step2.void-return.json<br>TC-027332 → TD-TC-027332.step1.return.json, TD-TC-027332.step2.void-return.json<br>TC-027334 → TD-TC-027334.step1.return.json, TD-TC-027334.step2.void-return.json, TD-TC-027334.step3.void-return.json<br>TC-027340 → TD-TC-027340.step1.return.json, TD-TC-027340.step2.void-return.json<br>TC-027341 → TD-TC-027341.step1.return.json, TD-TC-027341.step2.void-return.json<br>TC-027343 → TD-TC-027343.step1.return.json, TD-TC-027343.step2.void-return.json, TD-TC-027343.step3.void-return.json<br>TC-027349 → TD-TC-027349.step1.return.json, TD-TC-027349.step2.void-return.json<br>TC-027350 → TD-TC-027350.step1.return.json, TD-TC-027350.step2.void-return.json<br>TC-027352 → TD-TC-027352.step1.return.json, TD-TC-027352.step2.void-return.json, TD-TC-027352.step3.void-return.json<br>TC-027382 → TD-TC-027382.step1.purchase.json, TD-TC-027382.step2.reversal.json, TD-TC-027382.step3.reversal.json<br>TC-027384 → TD-TC-027384.step1.purchase.json, TD-TC-027384.step2.reversal.json, TD-TC-027384.step3.reversal.json<br>TC-027386 → TD-TC-027386.step1.purchase.json, TD-TC-027386.step2.reversal.json, TD-TC-027386.step3.reversal.json<br>TC-027388 → TD-TC-027388.step1.purchase.json, TD-TC-027388.step2.reversal.json, TD-TC-027388.step3.reversal.json<br>TC-027407 → TD-TC-027407.json<br>TC-027408 → TD-TC-027408.json<br>TC-027409 → TD-TC-027409.json<br>TC-027411 → TD-TC-027411.json<br>TC-027413 → TD-TC-027413.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-027103.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027104** (BR36_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027104.step1.purchase.json`, `TD-TC-027104.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027104.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560875872995556`**<br>• **Card Discretionary Block Data** = **`27011017747923810910`**<br>• **Encrypted PIN Block Data** = **`9E578A7B5A27108B441C05ECBABD6F765858`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271041`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-027104.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560875872995556`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271041`**<br>• **Approval Number** = **`B17984`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-027104.step1.purchase.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data/TD-TC-027104.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-027408 → TD-TC-027408.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027408** (BR36_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-027408.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5532739207640318`**<br>• **Card Discretionary Block Data** = **`29071011455755820710`**<br>• **Encrypted PIN Block Data** = **`09B78AC8DF0552B1CC5FB0D3B7D9FD0A6575`**<br>• **Sequence Number** = **`274081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-027408.json line 27](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data/TD-TC-027408.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-027102 → TD-TC-027102.json<br>TC-027108 → TD-TC-027108.json<br>TC-027109 → TD-TC-027109.step1.purchase.json, TD-TC-027109.step2.reversal.json<br>TC-027110 → TD-TC-027110.step1.purchase.json, TD-TC-027110.step2.timeout-reversal.json<br>TC-027113 → TD-TC-027113.step1.purchase.json, TD-TC-027113.step2.timeout-reversal.json<br>TC-027114 → TD-TC-027114.step1.purchase.json, TD-TC-027114.step2.timeout-reversal.json<br>TC-027115 → TD-TC-027115.step1.purchase.json, TD-TC-027115.step2.timeout-reversal.json, TD-TC-027115.step3.timeout-reversal.json, TD-TC-027115.step4.timeout-reversal.json<br>TC-027116 → TD-TC-027116.step1.purchase.json, TD-TC-027116.step2.reversal.json, TD-TC-027116.step3.totals.json<br>TC-027117 → TD-TC-027117.step1.purchase.json, TD-TC-027117.step2.totals.json<br>TC-027120 → TD-TC-027120.json<br>TC-027126 → TD-TC-027126.json<br>TC-027127 → TD-TC-027127.step1.purchase.json, TD-TC-027127.step2.reversal.json<br>TC-027128 → TD-TC-027128.step1.purchase.json, TD-TC-027128.step2.timeout-reversal.json<br>TC-027131 → TD-TC-027131.step1.purchase.json, TD-TC-027131.step2.timeout-reversal.json<br>TC-027132 → TD-TC-027132.step1.purchase.json, TD-TC-027132.step2.timeout-reversal.json<br>TC-027133 → TD-TC-027133.step1.purchase.json, TD-TC-027133.step2.timeout-reversal.json, TD-TC-027133.step3.timeout-reversal.json, TD-TC-027133.step4.timeout-reversal.json<br>TC-027134 → TD-TC-027134.step1.purchase.json, TD-TC-027134.step2.reversal.json, TD-TC-027134.step3.totals.json<br>TC-027135 → TD-TC-027135.step1.purchase.json, TD-TC-027135.step2.totals.json<br>TC-027138 → TD-TC-027138.json<br>TC-027144 → TD-TC-027144.json<br>TC-027145 → TD-TC-027145.step1.purchase.json, TD-TC-027145.step2.reversal.json<br>TC-027146 → TD-TC-027146.step1.purchase.json, TD-TC-027146.step2.timeout-reversal.json<br>TC-027149 → TD-TC-027149.step1.purchase.json, TD-TC-027149.step2.timeout-reversal.json<br>TC-027150 → TD-TC-027150.step1.purchase.json, TD-TC-027150.step2.timeout-reversal.json<br>TC-027151 → TD-TC-027151.step1.purchase.json, TD-TC-027151.step2.timeout-reversal.json, TD-TC-027151.step3.timeout-reversal.json, TD-TC-027151.step4.timeout-reversal.json<br>TC-027152 → TD-TC-027152.step1.purchase.json, TD-TC-027152.step2.reversal.json, TD-TC-027152.step3.totals.json<br>TC-027153 → TD-TC-027153.step1.purchase.json, TD-TC-027153.step2.totals.json<br>TC-027156 → TD-TC-027156.json<br>TC-027162 → TD-TC-027162.json<br>TC-027163 → TD-TC-027163.step1.purchase.json, TD-TC-027163.step2.reversal.json<br>TC-027164 → TD-TC-027164.step1.purchase.json, TD-TC-027164.step2.timeout-reversal.json<br>TC-027167 → TD-TC-027167.step1.purchase.json, TD-TC-027167.step2.timeout-reversal.json<br>TC-027168 → TD-TC-027168.step1.purchase.json, TD-TC-027168.step2.timeout-reversal.json<br>TC-027169 → TD-TC-027169.step1.purchase.json, TD-TC-027169.step2.timeout-reversal.json, TD-TC-027169.step3.timeout-reversal.json, TD-TC-027169.step4.timeout-reversal.json<br>TC-027170 → TD-TC-027170.step1.purchase.json, TD-TC-027170.step2.reversal.json, TD-TC-027170.step3.totals.json<br>TC-027171 → TD-TC-027171.step1.purchase.json, TD-TC-027171.step2.totals.json<br>TC-027174 → TD-TC-027174.step1.auth-only.json, TD-TC-027174.step2.cancellation.json<br>TC-027175 → TD-TC-027175.step1.auth-only.json, TD-TC-027175.step2.completion.json<br>TC-027176 → TD-TC-027176.json<br>TC-027178 → TD-TC-027178.json<br>TC-027179 → TD-TC-027179.json<br>TC-027180 → TD-TC-027180.json<br>TC-027181 → TD-TC-027181.json<br>TC-027182 → TD-TC-027182.json<br>TC-027184 → TD-TC-027184.json<br>TC-027185 → TD-TC-027185.json<br>TC-027186 → TD-TC-027186.json<br>TC-027187 → TD-TC-027187.json<br>TC-027194 → TD-TC-027194.json<br>TC-027196 → TD-TC-027196.step1.auth-only.json, TD-TC-027196.step2.cancellation.json<br>TC-027197 → TD-TC-027197.step1.auth-only.json, TD-TC-027197.step2.completion.json<br>TC-027198 → TD-TC-027198.step1.auth-only.json, TD-TC-027198.step2.completion.json, TD-TC-027198.step3.reversal.json<br>TC-027199 → TD-TC-027199.step1.auth-only.json, TD-TC-027199.step2.completion.json, TD-TC-027199.step3.timeout-reversal.json<br>TC-027200 → TD-TC-027200.step1.auth-only.json, TD-TC-027200.step2.completion.json<br>TC-027201 → TD-TC-027201.step1.auth-only.json, TD-TC-027201.step2.completion.json<br>TC-027203 → TD-TC-027203.step1.auth-only.json, TD-TC-027203.step2.cancellation.json, TD-TC-027203.step3.totals.json<br>TC-027204 → TD-TC-027204.step1.auth-only.json, TD-TC-027204.step2.completion.json, TD-TC-027204.step3.totals.json<br>TC-027205 → TD-TC-027205.step1.auth-only.json, TD-TC-027205.step2.totals.json<br>TC-027207 → TD-TC-027207.json<br>TC-027208 → TD-TC-027208.json<br>TC-027211 → TD-TC-027211.json<br>TC-027212 → TD-TC-027212.json<br>TC-027214 → TD-TC-027214.json<br>TC-027215 → TD-TC-027215.json<br>TC-027217 → TD-TC-027217.json<br>TC-027218 → TD-TC-027218.json<br>TC-027219 → TD-TC-027219.json<br>TC-027220 → TD-TC-027220.json<br>TC-027221 → TD-TC-027221.json<br>TC-027223 → TD-TC-027223.json<br>TC-027224 → TD-TC-027224.json<br>TC-027225 → TD-TC-027225.json<br>TC-027226 → TD-TC-027226.json<br>TC-027233 → TD-TC-027233.json<br>TC-027235 → TD-TC-027235.step1.auth-only.json, TD-TC-027235.step2.cancellation.json<br>TC-027236 → TD-TC-027236.step1.auth-only.json, TD-TC-027236.step2.completion.json<br>TC-027237 → TD-TC-027237.step1.auth-only.json, TD-TC-027237.step2.completion.json, TD-TC-027237.step3.reversal.json<br>TC-027238 → TD-TC-027238.step1.auth-only.json, TD-TC-027238.step2.completion.json, TD-TC-027238.step3.timeout-reversal.json<br>TC-027239 → TD-TC-027239.step1.auth-only.json, TD-TC-027239.step2.completion.json<br>TC-027240 → TD-TC-027240.step1.auth-only.json, TD-TC-027240.step2.completion.json<br>TC-027242 → TD-TC-027242.step1.auth-only.json, TD-TC-027242.step2.cancellation.json, TD-TC-027242.step3.totals.json<br>TC-027243 → TD-TC-027243.step1.auth-only.json, TD-TC-027243.step2.completion.json, TD-TC-027243.step3.totals.json<br>TC-027244 → TD-TC-027244.step1.auth-only.json, TD-TC-027244.step2.totals.json<br>TC-027246 → TD-TC-027246.json<br>TC-027247 → TD-TC-027247.json<br>TC-027250 → TD-TC-027250.json<br>TC-027252 → TD-TC-027252.json<br>TC-027253 → TD-TC-027253.json<br>TC-027254 → TD-TC-027254.json<br>TC-027255 → TD-TC-027255.json<br>TC-027256 → TD-TC-027256.json<br>TC-027258 → TD-TC-027258.json<br>TC-027259 → TD-TC-027259.json<br>TC-027260 → TD-TC-027260.json<br>TC-027261 → TD-TC-027261.json<br>TC-027268 → TD-TC-027268.json<br>TC-027270 → TD-TC-027270.step1.auth-only.json, TD-TC-027270.step2.cancellation.json<br>TC-027271 → TD-TC-027271.step1.auth-only.json, TD-TC-027271.step2.completion.json<br>TC-027272 → TD-TC-027272.step1.auth-only.json, TD-TC-027272.step2.completion.json, TD-TC-027272.step3.reversal.json<br>TC-027273 → TD-TC-027273.step1.auth-only.json, TD-TC-027273.step2.completion.json, TD-TC-027273.step3.timeout-reversal.json<br>TC-027274 → TD-TC-027274.step1.auth-only.json, TD-TC-027274.step2.completion.json<br>TC-027275 → TD-TC-027275.step1.auth-only.json, TD-TC-027275.step2.completion.json<br>TC-027277 → TD-TC-027277.step1.auth-only.json, TD-TC-027277.step2.cancellation.json, TD-TC-027277.step3.totals.json<br>TC-027278 → TD-TC-027278.step1.auth-only.json, TD-TC-027278.step2.completion.json, TD-TC-027278.step3.totals.json<br>TC-027279 → TD-TC-027279.step1.auth-only.json, TD-TC-027279.step2.totals.json<br>TC-027281 → TD-TC-027281.json<br>TC-027282 → TD-TC-027282.json<br>TC-027285 → TD-TC-027285.json<br>TC-027287 → TD-TC-027287.json<br>TC-027288 → TD-TC-027288.json<br>TC-027289 → TD-TC-027289.json<br>TC-027290 → TD-TC-027290.json<br>TC-027291 → TD-TC-027291.json<br>TC-027293 → TD-TC-027293.json<br>TC-027294 → TD-TC-027294.json<br>TC-027295 → TD-TC-027295.json<br>TC-027296 → TD-TC-027296.json<br>TC-027303 → TD-TC-027303.json<br>TC-027305 → TD-TC-027305.step1.auth-only.json, TD-TC-027305.step2.cancellation.json<br>TC-027306 → TD-TC-027306.step1.auth-only.json, TD-TC-027306.step2.completion.json<br>TC-027307 → TD-TC-027307.step1.auth-only.json, TD-TC-027307.step2.completion.json, TD-TC-027307.step3.reversal.json<br>TC-027308 → TD-TC-027308.step1.auth-only.json, TD-TC-027308.step2.completion.json, TD-TC-027308.step3.timeout-reversal.json<br>TC-027309 → TD-TC-027309.step1.auth-only.json, TD-TC-027309.step2.completion.json<br>TC-027310 → TD-TC-027310.step1.auth-only.json, TD-TC-027310.step2.completion.json<br>TC-027312 → TD-TC-027312.step1.auth-only.json, TD-TC-027312.step2.cancellation.json, TD-TC-027312.step3.totals.json<br>TC-027313 → TD-TC-027313.step1.auth-only.json, TD-TC-027313.step2.completion.json, TD-TC-027313.step3.totals.json<br>TC-027314 → TD-TC-027314.step1.auth-only.json, TD-TC-027314.step2.totals.json<br>TC-027316 → TD-TC-027316.json<br>TC-027317 → TD-TC-027317.json<br>TC-027320 → TD-TC-027320.step1.return.json, TD-TC-027320.step2.void-return.json<br>TC-027321 → TD-TC-027321.json<br>TC-027324 → TD-TC-027324.step1.return.json, TD-TC-027324.step2.void-return.json<br>TC-027326 → TD-TC-027326.step1.return.json, TD-TC-027326.step2.void-return.json, TD-TC-027326.step3.totals.json<br>TC-027327 → TD-TC-027327.step1.return.json, TD-TC-027327.step2.totals.json<br>TC-027330 → TD-TC-027330.json<br>TC-027333 → TD-TC-027333.step1.return.json, TD-TC-027333.step2.void-return.json<br>TC-027335 → TD-TC-027335.step1.return.json, TD-TC-027335.step2.void-return.json, TD-TC-027335.step3.totals.json<br>TC-027336 → TD-TC-027336.step1.return.json, TD-TC-027336.step2.totals.json<br>TC-027339 → TD-TC-027339.json<br>TC-027342 → TD-TC-027342.step1.return.json, TD-TC-027342.step2.void-return.json<br>TC-027344 → TD-TC-027344.step1.return.json, TD-TC-027344.step2.void-return.json, TD-TC-027344.step3.totals.json<br>TC-027345 → TD-TC-027345.step1.return.json, TD-TC-027345.step2.totals.json<br>TC-027348 → TD-TC-027348.json<br>TC-027351 → TD-TC-027351.step1.return.json, TD-TC-027351.step2.void-return.json<br>TC-027353 → TD-TC-027353.step1.return.json, TD-TC-027353.step2.void-return.json, TD-TC-027353.step3.totals.json<br>TC-027354 → TD-TC-027354.step1.return.json, TD-TC-027354.step2.totals.json<br>TC-027357 → TD-TC-027357.json<br>TC-027358 → TD-TC-027358.step1.balance-inquiry.json, TD-TC-027358.step2.totals.json<br>TC-027361 → TD-TC-027361.json<br>TC-027362 → TD-TC-027362.step1.balance-inquiry.json, TD-TC-027362.step2.totals.json<br>TC-027365 → TD-TC-027365.json<br>TC-027366 → TD-TC-027366.step1.balance-inquiry.json, TD-TC-027366.step2.totals.json<br>TC-027369 → TD-TC-027369.json<br>TC-027370 → TD-TC-027370.step1.balance-inquiry.json, TD-TC-027370.step2.totals.json<br>TC-027373 → TD-TC-027373.json<br>TC-027374 → TD-TC-027374.json<br>TC-027375 → TD-TC-027375.json<br>TC-027376 → TD-TC-027376.json<br>TC-027377 → TD-TC-027377.json<br>TC-027378 → TD-TC-027378.json<br>TC-027379 → TD-TC-027379.json<br>TC-027380 → TD-TC-027380.json<br>TC-027381 → TD-TC-027381.json<br>TC-027383 → TD-TC-027383.json<br>TC-027385 → TD-TC-027385.json<br>TC-027387 → TD-TC-027387.json<br>TC-027389 → TD-TC-027389.json<br>TC-027391 → TD-TC-027391.json<br>TC-027393 → TD-TC-027393.json<br>TC-027395 → TD-TC-027395.json<br>TC-027397 → TD-TC-027397.json<br>TC-027398 → TD-TC-027398.json<br>TC-027399 → TD-TC-027399.json<br>TC-027400 → TD-TC-027400.json<br>TC-027401 → TD-TC-027401.json<br>TC-027402 → TD-TC-027402.json<br>TC-027403 → TD-TC-027403.json<br>TC-027404 → TD-TC-027404.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-027101.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027102** (BR36_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027102.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5565745727971604`**<br>• **Card Discretionary Block Data** = **`29121019225125974410`**<br>• **Encrypted PIN Block Data** = **`09327E40CF1CAFF6CA96AFF3DA0AA7186C9A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-027102.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data/TD-TC-027102.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-027117 → TD-TC-027117.step1.purchase.json, TD-TC-027117.step2.totals.json<br>TC-027135 → TD-TC-027135.step1.purchase.json, TD-TC-027135.step2.totals.json<br>TC-027153 → TD-TC-027153.step1.purchase.json, TD-TC-027153.step2.totals.json<br>TC-027171 → TD-TC-027171.step1.purchase.json, TD-TC-027171.step2.totals.json<br>TC-027204 → TD-TC-027204.step1.auth-only.json, TD-TC-027204.step2.completion.json, TD-TC-027204.step3.totals.json<br>TC-027205 → TD-TC-027205.step1.auth-only.json, TD-TC-027205.step2.totals.json<br>TC-027243 → TD-TC-027243.step1.auth-only.json, TD-TC-027243.step2.completion.json, TD-TC-027243.step3.totals.json<br>TC-027244 → TD-TC-027244.step1.auth-only.json, TD-TC-027244.step2.totals.json<br>TC-027278 → TD-TC-027278.step1.auth-only.json, TD-TC-027278.step2.completion.json, TD-TC-027278.step3.totals.json<br>TC-027279 → TD-TC-027279.step1.auth-only.json, TD-TC-027279.step2.totals.json<br>TC-027313 → TD-TC-027313.step1.auth-only.json, TD-TC-027313.step2.completion.json, TD-TC-027313.step3.totals.json<br>TC-027314 → TD-TC-027314.step1.auth-only.json, TD-TC-027314.step2.totals.json<br>TC-027326 → TD-TC-027326.step1.return.json, TD-TC-027326.step2.void-return.json, TD-TC-027326.step3.totals.json<br>TC-027327 → TD-TC-027327.step1.return.json, TD-TC-027327.step2.totals.json<br>TC-027335 → TD-TC-027335.step1.return.json, TD-TC-027335.step2.void-return.json, TD-TC-027335.step3.totals.json<br>TC-027336 → TD-TC-027336.step1.return.json, TD-TC-027336.step2.totals.json<br>TC-027344 → TD-TC-027344.step1.return.json, TD-TC-027344.step2.void-return.json, TD-TC-027344.step3.totals.json<br>TC-027345 → TD-TC-027345.step1.return.json, TD-TC-027345.step2.totals.json<br>TC-027353 → TD-TC-027353.step1.return.json, TD-TC-027353.step2.void-return.json, TD-TC-027353.step3.totals.json<br>TC-027354 → TD-TC-027354.step1.return.json, TD-TC-027354.step2.totals.json<br>TC-027358 → TD-TC-027358.step1.balance-inquiry.json, TD-TC-027358.step2.totals.json<br>TC-027362 → TD-TC-027362.step1.balance-inquiry.json, TD-TC-027362.step2.totals.json<br>TC-027366 → TD-TC-027366.step1.balance-inquiry.json, TD-TC-027366.step2.totals.json<br>TC-027370 → TD-TC-027370.step1.balance-inquiry.json, TD-TC-027370.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027117** (BR36_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-027117.step1.purchase.json`, `TD-TC-027117.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027117.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560934076420331`**<br>• **Card Discretionary Block Data** = **`27121018693362255510`**<br>• **Encrypted PIN Block Data** = **`3AEDF04E6D89D275EF295F14A4F9FF28957F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-027117.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`D8ICRTQ6`**<br>• **Software Version** = **`X2DSIAZ8`**<br>• **Firmware Version** = **`7BK93YYK`**<br>• **Sequence Number** = **`271172`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-027117.step2.totals.json line 20](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_data/TD-TC-027117.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-027109 → TD-TC-027109.step1.purchase.json, TD-TC-027109.step2.reversal.json<br>TC-027110 → TD-TC-027110.step1.purchase.json, TD-TC-027110.step2.timeout-reversal.json<br>TC-027111 → TD-TC-027111.step1.purchase.json, TD-TC-027111.step2.timeout-reversal.json, TD-TC-027111.step3.timeout-reversal.json<br>TC-027113 → TD-TC-027113.step1.purchase.json, TD-TC-027113.step2.timeout-reversal.json<br>TC-027114 → TD-TC-027114.step1.purchase.json, TD-TC-027114.step2.timeout-reversal.json<br>TC-027115 → TD-TC-027115.step1.purchase.json, TD-TC-027115.step2.timeout-reversal.json, TD-TC-027115.step3.timeout-reversal.json, TD-TC-027115.step4.timeout-reversal.json<br>TC-027116 → TD-TC-027116.step1.purchase.json, TD-TC-027116.step2.reversal.json, TD-TC-027116.step3.totals.json<br>TC-027127 → TD-TC-027127.step1.purchase.json, TD-TC-027127.step2.reversal.json<br>TC-027128 → TD-TC-027128.step1.purchase.json, TD-TC-027128.step2.timeout-reversal.json<br>TC-027129 → TD-TC-027129.step1.purchase.json, TD-TC-027129.step2.timeout-reversal.json, TD-TC-027129.step3.timeout-reversal.json<br>TC-027131 → TD-TC-027131.step1.purchase.json, TD-TC-027131.step2.timeout-reversal.json<br>TC-027132 → TD-TC-027132.step1.purchase.json, TD-TC-027132.step2.timeout-reversal.json<br>TC-027133 → TD-TC-027133.step1.purchase.json, TD-TC-027133.step2.timeout-reversal.json, TD-TC-027133.step3.timeout-reversal.json, TD-TC-027133.step4.timeout-reversal.json<br>TC-027134 → TD-TC-027134.step1.purchase.json, TD-TC-027134.step2.reversal.json, TD-TC-027134.step3.totals.json<br>TC-027145 → TD-TC-027145.step1.purchase.json, TD-TC-027145.step2.reversal.json<br>TC-027146 → TD-TC-027146.step1.purchase.json, TD-TC-027146.step2.timeout-reversal.json<br>TC-027147 → TD-TC-027147.step1.purchase.json, TD-TC-027147.step2.timeout-reversal.json, TD-TC-027147.step3.timeout-reversal.json<br>TC-027149 → TD-TC-027149.step1.purchase.json, TD-TC-027149.step2.timeout-reversal.json<br>TC-027150 → TD-TC-027150.step1.purchase.json, TD-TC-027150.step2.timeout-reversal.json<br>TC-027151 → TD-TC-027151.step1.purchase.json, TD-TC-027151.step2.timeout-reversal.json, TD-TC-027151.step3.timeout-reversal.json, TD-TC-027151.step4.timeout-reversal.json<br>TC-027152 → TD-TC-027152.step1.purchase.json, TD-TC-027152.step2.reversal.json, TD-TC-027152.step3.totals.json<br>TC-027163 → TD-TC-027163.step1.purchase.json, TD-TC-027163.step2.reversal.json<br>TC-027164 → TD-TC-027164.step1.purchase.json, TD-TC-027164.step2.timeout-reversal.json<br>TC-027165 → TD-TC-027165.step1.purchase.json, TD-TC-027165.step2.timeout-reversal.json, TD-TC-027165.step3.timeout-reversal.json<br>TC-027167 → TD-TC-027167.step1.purchase.json, TD-TC-027167.step2.timeout-reversal.json<br>TC-027168 → TD-TC-027168.step1.purchase.json, TD-TC-027168.step2.timeout-reversal.json<br>TC-027169 → TD-TC-027169.step1.purchase.json, TD-TC-027169.step2.timeout-reversal.json, TD-TC-027169.step3.timeout-reversal.json, TD-TC-027169.step4.timeout-reversal.json<br>TC-027170 → TD-TC-027170.step1.purchase.json, TD-TC-027170.step2.reversal.json, TD-TC-027170.step3.totals.json<br>TC-027174 → TD-TC-027174.step1.auth-only.json, TD-TC-027174.step2.cancellation.json<br>TC-027196 → TD-TC-027196.step1.auth-only.json, TD-TC-027196.step2.cancellation.json<br>TC-027198 → TD-TC-027198.step1.auth-only.json, TD-TC-027198.step2.completion.json, TD-TC-027198.step3.reversal.json<br>TC-027199 → TD-TC-027199.step1.auth-only.json, TD-TC-027199.step2.completion.json, TD-TC-027199.step3.timeout-reversal.json<br>TC-027202 → TD-TC-027202.step1.auth-only.json, TD-TC-027202.step2.cancellation.json, TD-TC-027202.step3.cancellation.json<br>TC-027203 → TD-TC-027203.step1.auth-only.json, TD-TC-027203.step2.cancellation.json, TD-TC-027203.step3.totals.json<br>TC-027214 → TD-TC-027214.json<br>TC-027235 → TD-TC-027235.step1.auth-only.json, TD-TC-027235.step2.cancellation.json<br>TC-027237 → TD-TC-027237.step1.auth-only.json, TD-TC-027237.step2.completion.json, TD-TC-027237.step3.reversal.json<br>TC-027238 → TD-TC-027238.step1.auth-only.json, TD-TC-027238.step2.completion.json, TD-TC-027238.step3.timeout-reversal.json<br>TC-027241 → TD-TC-027241.step1.auth-only.json, TD-TC-027241.step2.cancellation.json, TD-TC-027241.step3.cancellation.json<br>TC-027242 → TD-TC-027242.step1.auth-only.json, TD-TC-027242.step2.cancellation.json, TD-TC-027242.step3.totals.json<br>TC-027270 → TD-TC-027270.step1.auth-only.json, TD-TC-027270.step2.cancellation.json<br>TC-027272 → TD-TC-027272.step1.auth-only.json, TD-TC-027272.step2.completion.json, TD-TC-027272.step3.reversal.json<br>TC-027273 → TD-TC-027273.step1.auth-only.json, TD-TC-027273.step2.completion.json, TD-TC-027273.step3.timeout-reversal.json<br>TC-027276 → TD-TC-027276.step1.auth-only.json, TD-TC-027276.step2.cancellation.json, TD-TC-027276.step3.cancellation.json<br>TC-027277 → TD-TC-027277.step1.auth-only.json, TD-TC-027277.step2.cancellation.json, TD-TC-027277.step3.totals.json<br>TC-027305 → TD-TC-027305.step1.auth-only.json, TD-TC-027305.step2.cancellation.json<br>TC-027307 → TD-TC-027307.step1.auth-only.json, TD-TC-027307.step2.completion.json, TD-TC-027307.step3.reversal.json<br>TC-027308 → TD-TC-027308.step1.auth-only.json, TD-TC-027308.step2.completion.json, TD-TC-027308.step3.timeout-reversal.json<br>TC-027311 → TD-TC-027311.step1.auth-only.json, TD-TC-027311.step2.cancellation.json, TD-TC-027311.step3.cancellation.json<br>TC-027312 → TD-TC-027312.step1.auth-only.json, TD-TC-027312.step2.cancellation.json, TD-TC-027312.step3.totals.json<br>TC-027320 → TD-TC-027320.step1.return.json, TD-TC-027320.step2.void-return.json<br>TC-027321 → TD-TC-027321.json<br>TC-027322 → TD-TC-027322.step1.return.json, TD-TC-027322.step2.void-return.json<br>TC-027323 → TD-TC-027323.step1.return.json, TD-TC-027323.step2.void-return.json<br>TC-027324 → TD-TC-027324.step1.return.json, TD-TC-027324.step2.void-return.json<br>TC-027325 → TD-TC-027325.step1.return.json, TD-TC-027325.step2.void-return.json, TD-TC-027325.step3.void-return.json<br>TC-027326 → TD-TC-027326.step1.return.json, TD-TC-027326.step2.void-return.json, TD-TC-027326.step3.totals.json<br>TC-027327 → TD-TC-027327.step1.return.json, TD-TC-027327.step2.totals.json<br>TC-027330 → TD-TC-027330.json<br>TC-027331 → TD-TC-027331.step1.return.json, TD-TC-027331.step2.void-return.json<br>TC-027332 → TD-TC-027332.step1.return.json, TD-TC-027332.step2.void-return.json<br>TC-027333 → TD-TC-027333.step1.return.json, TD-TC-027333.step2.void-return.json<br>TC-027334 → TD-TC-027334.step1.return.json, TD-TC-027334.step2.void-return.json, TD-TC-027334.step3.void-return.json<br>TC-027335 → TD-TC-027335.step1.return.json, TD-TC-027335.step2.void-return.json, TD-TC-027335.step3.totals.json<br>TC-027336 → TD-TC-027336.step1.return.json, TD-TC-027336.step2.totals.json<br>TC-027339 → TD-TC-027339.json<br>TC-027340 → TD-TC-027340.step1.return.json, TD-TC-027340.step2.void-return.json<br>TC-027341 → TD-TC-027341.step1.return.json, TD-TC-027341.step2.void-return.json<br>TC-027342 → TD-TC-027342.step1.return.json, TD-TC-027342.step2.void-return.json<br>TC-027343 → TD-TC-027343.step1.return.json, TD-TC-027343.step2.void-return.json, TD-TC-027343.step3.void-return.json<br>TC-027344 → TD-TC-027344.step1.return.json, TD-TC-027344.step2.void-return.json, TD-TC-027344.step3.totals.json<br>TC-027345 → TD-TC-027345.step1.return.json, TD-TC-027345.step2.totals.json<br>TC-027348 → TD-TC-027348.json<br>TC-027349 → TD-TC-027349.step1.return.json, TD-TC-027349.step2.void-return.json<br>TC-027350 → TD-TC-027350.step1.return.json, TD-TC-027350.step2.void-return.json<br>TC-027351 → TD-TC-027351.step1.return.json, TD-TC-027351.step2.void-return.json<br>TC-027352 → TD-TC-027352.step1.return.json, TD-TC-027352.step2.void-return.json, TD-TC-027352.step3.void-return.json<br>TC-027353 → TD-TC-027353.step1.return.json, TD-TC-027353.step2.void-return.json, TD-TC-027353.step3.totals.json<br>TC-027354 → TD-TC-027354.step1.return.json, TD-TC-027354.step2.totals.json<br>TC-027357 → TD-TC-027357.json<br>TC-027358 → TD-TC-027358.step1.balance-inquiry.json, TD-TC-027358.step2.totals.json<br>TC-027361 → TD-TC-027361.json<br>TC-027362 → TD-TC-027362.step1.balance-inquiry.json, TD-TC-027362.step2.totals.json<br>TC-027365 → TD-TC-027365.json<br>TC-027366 → TD-TC-027366.step1.balance-inquiry.json, TD-TC-027366.step2.totals.json<br>TC-027369 → TD-TC-027369.json<br>TC-027370 → TD-TC-027370.step1.balance-inquiry.json, TD-TC-027370.step2.totals.json<br>TC-027382 → TD-TC-027382.step1.purchase.json, TD-TC-027382.step2.reversal.json, TD-TC-027382.step3.reversal.json<br>TC-027384 → TD-TC-027384.step1.purchase.json, TD-TC-027384.step2.reversal.json, TD-TC-027384.step3.reversal.json<br>TC-027386 → TD-TC-027386.step1.purchase.json, TD-TC-027386.step2.reversal.json, TD-TC-027386.step3.reversal.json<br>TC-027388 → TD-TC-027388.step1.purchase.json, TD-TC-027388.step2.reversal.json, TD-TC-027388.step3.reversal.json<br>TC-027397 → TD-TC-027397.json<br>TC-027398 → TD-TC-027398.json<br>TC-027399 → TD-TC-027399.json<br>TC-027400 → TD-TC-027400.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-027101.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027109** (BR36_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-027109.step1.purchase.json`, `TD-TC-027109.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027109.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561212175227967`**<br>• **Card Discretionary Block Data** = **`32121016238464960510`**<br>• **Encrypted PIN Block Data** = **`B34253D3831C0AC853FD70A66E3F2A27248F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-027109.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561212175227967`**<br>• **Card Discretionary Block Data** = **`3212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271091`**<br>• **Approval Number** = **`LUUEBX`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-027176 → TD-TC-027176.json<br>TC-027184 → TD-TC-027184.json<br>TC-027194 → TD-TC-027194.json<br>TC-027215 → TD-TC-027215.json<br>TC-027223 → TD-TC-027223.json<br>TC-027233 → TD-TC-027233.json<br>TC-027250 → TD-TC-027250.json<br>TC-027258 → TD-TC-027258.json<br>TC-027268 → TD-TC-027268.json<br>TC-027285 → TD-TC-027285.json<br>TC-027293 → TD-TC-027293.json<br>TC-027303 → TD-TC-027303.json<br>TC-027407 → TD-TC-027407.json<br>TC-027408 → TD-TC-027408.json<br>TC-027409 → TD-TC-027409.json<br>TC-027411 → TD-TC-027411.json<br>TC-027413 → TD-TC-027413.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027176** (BR36_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-027176.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567009339297652`**<br>• **Card Discretionary Block Data** = **`32051016586255511710`**<br>• **Encrypted PIN Block Data** = **`7A69DC899CB45554D27FE18C2E3E3048EC44`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`271761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-027101`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-027101; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `d2576164`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027101** (BR36_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-027101.step1.purchase.json`, `TD-TC-027101.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-027101; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-027204`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened TC-027204 (Authorization Only then Purchase/Capture then totals); whether the AO bucket is still sent after the authorization is completed is not decided by a rule - NEEDS_SME.<br><br>**Action:** AO bucket after completion - not stated<br><br>**Recorded review:** `942251fd`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027204** (BR36_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-027204.step1.auth-only.json`, `TD-TC-027204.step2.completion.json`, `TD-TC-027204.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `DB   only (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-027204 (Authorization Only then Purchase/Capture then totals); whether the AO bucket is still sent after the authorization is completed is not decided by a rule - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** AO bucket after completion - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-027327`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened TC-027327 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME.<br><br>**Action:** negative net amount representation - not stated<br><br>**Recorded review:** `51891878`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027327** (BR36_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-027327.step1.return.json`, `TD-TC-027327.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-027327 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** negative net amount representation - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-027107 → TD-TC-027107.step1.purchase.json, TD-TC-027107.step2.timeout-reversal.json<br>TC-027122 → TD-TC-027122.step1.purchase.json, TD-TC-027122.step2.reversal.json<br>TC-027125 → TD-TC-027125.step1.purchase.json, TD-TC-027125.step2.timeout-reversal.json<br>TC-027140 → TD-TC-027140.step1.purchase.json, TD-TC-027140.step2.reversal.json<br>TC-027143 → TD-TC-027143.step1.purchase.json, TD-TC-027143.step2.timeout-reversal.json<br>TC-027158 → TD-TC-027158.step1.purchase.json, TD-TC-027158.step2.reversal.json<br>TC-027161 → TD-TC-027161.step1.purchase.json, TD-TC-027161.step2.timeout-reversal.json<br>TC-027191 → TD-TC-027191.step1.auth-only.json, TD-TC-027191.step2.cancellation.json<br>TC-027193 → TD-TC-027193.step1.auth-only.json, TD-TC-027193.step2.completion.json<br>TC-027230 → TD-TC-027230.step1.auth-only.json, TD-TC-027230.step2.cancellation.json<br>TC-027232 → TD-TC-027232.step1.auth-only.json, TD-TC-027232.step2.completion.json<br>TC-027265 → TD-TC-027265.step1.auth-only.json, TD-TC-027265.step2.cancellation.json<br>TC-027267 → TD-TC-027267.step1.auth-only.json, TD-TC-027267.step2.completion.json<br>TC-027300 → TD-TC-027300.step1.auth-only.json, TD-TC-027300.step2.cancellation.json<br>TC-027302 → TD-TC-027302.step1.auth-only.json, TD-TC-027302.step2.completion.json<br>TC-027323 → TD-TC-027323.step1.return.json, TD-TC-027323.step2.void-return.json<br>TC-027332 → TD-TC-027332.step1.return.json, TD-TC-027332.step2.void-return.json<br>TC-027341 → TD-TC-027341.step1.return.json, TD-TC-027341.step2.void-return.json<br>TC-027350 → TD-TC-027350.step1.return.json, TD-TC-027350.step2.void-return.json<br>TC-027409 → TD-TC-027409.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027107** (BR36_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027107.step1.purchase.json`, `TD-TC-027107.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-027107.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-027103`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TC-027103; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `260373bf`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027103** (BR36_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027103.step1.purchase.json`, `TD-TC-027103.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-027103; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-027213`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-027213 and ATL105 2026-3 PDF p.95; Section 10.2.2 lists the transactions supported for debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `2323ffa6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027213** (BR36_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Banco Popular Debit card (transaction not supported) → declined<br>**File:** `TD-TC-027213.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-027213 and ATL105 2026-3 PDF p.95; Section 10.2.2 lists the transactions supported for debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-027101`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TC-027101; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `6f9b22b5`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027101** (BR36_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-027101.step1.purchase.json`, `TD-TC-027101.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-027101; card type 011 is 'Debit checking' in Appendix E 2b (code E-2b 011) and fits this A Toda Hora debit BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-027104`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TC-027104; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br><br>**Conclusion:** a terminal set up at BUYPASS<br><br>**Recorded review:** `ad03d12c`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_debit/A_Toda_Hora_Banco_Popular_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027104** (BR36_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027104.step1.purchase.json`, `TD-TC-027104.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-027104; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a terminal set up at BUYPASS

</td>
</tr>
</tbody>
</table>
