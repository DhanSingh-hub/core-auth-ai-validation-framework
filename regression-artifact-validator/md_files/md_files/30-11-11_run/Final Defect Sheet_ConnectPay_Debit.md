# Run Set 30-11-2026: Defect Sheet (ConnectPay Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/connectpay_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/connectpay_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-a419e17f1b`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `connectpay_debit:main:20261130-222201-870d4c` (status `finalized`)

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

**Main:** [ConnectPay_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md>) · easy-read: [ConnectPay_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md>)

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

9-12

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (3 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

9-12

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

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `connectpay_debit@20261130-222201-870d4c`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-031348 → TD-TC-031348.step1.auth-only.json, TD-TC-031348.step2.completion.json, TD-TC-031348.step3.totals.json<br>TC-031349 → TD-TC-031349.step1.auth-only.json, TD-TC-031349.step2.totals.json<br>TC-031387 → TD-TC-031387.step1.auth-only.json, TD-TC-031387.step2.completion.json, TD-TC-031387.step3.totals.json<br>TC-031388 → TD-TC-031388.step1.auth-only.json, TD-TC-031388.step2.totals.json<br>TC-031422 → TD-TC-031422.step1.auth-only.json, TD-TC-031422.step2.completion.json, TD-TC-031422.step3.totals.json<br>TC-031423 → TD-TC-031423.step1.auth-only.json, TD-TC-031423.step2.totals.json<br>TC-031457 → TD-TC-031457.step1.auth-only.json, TD-TC-031457.step2.completion.json, TD-TC-031457.step3.totals.json<br>TC-031458 → TD-TC-031458.step1.auth-only.json, TD-TC-031458.step2.totals.json<br>TC-031470 → TD-TC-031470.step1.return.json, TD-TC-031470.step2.void-return.json, TD-TC-031470.step3.totals.json<br>TC-031479 → TD-TC-031479.step1.return.json, TD-TC-031479.step2.void-return.json, TD-TC-031479.step3.totals.json<br>TC-031488 → TD-TC-031488.step1.return.json, TD-TC-031488.step2.void-return.json, TD-TC-031488.step3.totals.json<br>TC-031497 → TD-TC-031497.step1.return.json, TD-TC-031497.step2.void-return.json, TD-TC-031497.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031348** (BR48_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-031348.step1.auth-only.json`, `TD-TC-031348.step2.completion.json`, `TD-TC-031348.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031348.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5533675850840574`**<br>• **Card Discretionary Block Data** = **`29061013868099338410`**<br>• **Encrypted PIN Block Data** = **`EBFFCF2AEA787F3FBA9860C51BA2536BB921`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`313481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031348.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5533675850840574`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`313481`**<br>• **Approval Number** = **`AJYPYR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-031348.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`W7FLSYGF`**<br>• **Software Version** = **`KNR4R2M1`**<br>• **Firmware Version** = **`96P7KJBD`**<br>• **Sequence Number** = **`313482`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-031348.step3.totals.json line 5](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031348.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-031248 → TD-TC-031248.step1.purchase.json, TD-TC-031248.step2.reversal.json<br>TC-031249 → TD-TC-031249.step1.purchase.json, TD-TC-031249.step2.timeout-reversal.json<br>TC-031250 → TD-TC-031250.step1.purchase.json, TD-TC-031250.step2.timeout-reversal.json<br>TC-031251 → TD-TC-031251.step1.purchase.json, TD-TC-031251.step2.timeout-reversal.json<br>TC-031255 → TD-TC-031255.step1.purchase.json, TD-TC-031255.step2.timeout-reversal.json, TD-TC-031255.step3.timeout-reversal.json<br>TC-031256 → TD-TC-031256.step1.purchase.json, TD-TC-031256.step2.timeout-reversal.json<br>TC-031265 → TD-TC-031265.step1.purchase.json, TD-TC-031265.step2.reversal.json<br>TC-031266 → TD-TC-031266.step1.purchase.json, TD-TC-031266.step2.reversal.json<br>TC-031267 → TD-TC-031267.step1.purchase.json, TD-TC-031267.step2.timeout-reversal.json<br>TC-031268 → TD-TC-031268.step1.purchase.json, TD-TC-031268.step2.timeout-reversal.json<br>TC-031269 → TD-TC-031269.step1.purchase.json, TD-TC-031269.step2.timeout-reversal.json<br>TC-031273 → TD-TC-031273.step1.purchase.json, TD-TC-031273.step2.timeout-reversal.json, TD-TC-031273.step3.timeout-reversal.json<br>TC-031274 → TD-TC-031274.step1.purchase.json, TD-TC-031274.step2.timeout-reversal.json<br>TC-031283 → TD-TC-031283.step1.purchase.json, TD-TC-031283.step2.reversal.json<br>TC-031284 → TD-TC-031284.step1.purchase.json, TD-TC-031284.step2.reversal.json<br>TC-031285 → TD-TC-031285.step1.purchase.json, TD-TC-031285.step2.timeout-reversal.json<br>TC-031286 → TD-TC-031286.step1.purchase.json, TD-TC-031286.step2.timeout-reversal.json<br>TC-031287 → TD-TC-031287.step1.purchase.json, TD-TC-031287.step2.timeout-reversal.json<br>TC-031291 → TD-TC-031291.step1.purchase.json, TD-TC-031291.step2.timeout-reversal.json, TD-TC-031291.step3.timeout-reversal.json<br>TC-031292 → TD-TC-031292.step1.purchase.json, TD-TC-031292.step2.timeout-reversal.json<br>TC-031301 → TD-TC-031301.step1.purchase.json, TD-TC-031301.step2.reversal.json<br>TC-031302 → TD-TC-031302.step1.purchase.json, TD-TC-031302.step2.reversal.json<br>TC-031303 → TD-TC-031303.step1.purchase.json, TD-TC-031303.step2.timeout-reversal.json<br>TC-031304 → TD-TC-031304.step1.purchase.json, TD-TC-031304.step2.timeout-reversal.json<br>TC-031305 → TD-TC-031305.step1.purchase.json, TD-TC-031305.step2.timeout-reversal.json<br>TC-031309 → TD-TC-031309.step1.purchase.json, TD-TC-031309.step2.timeout-reversal.json, TD-TC-031309.step3.timeout-reversal.json<br>TC-031310 → TD-TC-031310.step1.purchase.json, TD-TC-031310.step2.timeout-reversal.json<br>TC-031334 → TD-TC-031334.step1.auth-only.json, TD-TC-031334.step2.cancellation.json<br>TC-031335 → TD-TC-031335.step1.auth-only.json, TD-TC-031335.step2.cancellation.json<br>TC-031336 → TD-TC-031336.step1.auth-only.json, TD-TC-031336.step2.completion.json<br>TC-031337 → TD-TC-031337.step1.auth-only.json, TD-TC-031337.step2.completion.json<br>TC-031346 → TD-TC-031346.step1.auth-only.json, TD-TC-031346.step2.cancellation.json, TD-TC-031346.step3.cancellation.json<br>TC-031350 → TD-TC-031350.step1.auth-only.json, TD-TC-031350.step2.completion.json<br>TC-031357 → TD-TC-031357.json<br>TC-031373 → TD-TC-031373.step1.auth-only.json, TD-TC-031373.step2.cancellation.json<br>TC-031374 → TD-TC-031374.step1.auth-only.json, TD-TC-031374.step2.cancellation.json<br>TC-031375 → TD-TC-031375.step1.auth-only.json, TD-TC-031375.step2.completion.json<br>TC-031376 → TD-TC-031376.step1.auth-only.json, TD-TC-031376.step2.completion.json<br>TC-031385 → TD-TC-031385.step1.auth-only.json, TD-TC-031385.step2.cancellation.json, TD-TC-031385.step3.cancellation.json<br>TC-031389 → TD-TC-031389.step1.auth-only.json, TD-TC-031389.step2.completion.json<br>TC-031408 → TD-TC-031408.step1.auth-only.json, TD-TC-031408.step2.cancellation.json<br>TC-031409 → TD-TC-031409.step1.auth-only.json, TD-TC-031409.step2.cancellation.json<br>TC-031410 → TD-TC-031410.step1.auth-only.json, TD-TC-031410.step2.completion.json<br>TC-031411 → TD-TC-031411.step1.auth-only.json, TD-TC-031411.step2.completion.json<br>TC-031420 → TD-TC-031420.step1.auth-only.json, TD-TC-031420.step2.cancellation.json, TD-TC-031420.step3.cancellation.json<br>TC-031424 → TD-TC-031424.step1.auth-only.json, TD-TC-031424.step2.completion.json<br>TC-031443 → TD-TC-031443.step1.auth-only.json, TD-TC-031443.step2.cancellation.json<br>TC-031444 → TD-TC-031444.step1.auth-only.json, TD-TC-031444.step2.cancellation.json<br>TC-031445 → TD-TC-031445.step1.auth-only.json, TD-TC-031445.step2.completion.json<br>TC-031446 → TD-TC-031446.step1.auth-only.json, TD-TC-031446.step2.completion.json<br>TC-031455 → TD-TC-031455.step1.auth-only.json, TD-TC-031455.step2.cancellation.json, TD-TC-031455.step3.cancellation.json<br>TC-031459 → TD-TC-031459.step1.auth-only.json, TD-TC-031459.step2.completion.json<br>TC-031466 → TD-TC-031466.step1.return.json, TD-TC-031466.step2.void-return.json<br>TC-031467 → TD-TC-031467.step1.return.json, TD-TC-031467.step2.void-return.json<br>TC-031469 → TD-TC-031469.step1.return.json, TD-TC-031469.step2.void-return.json, TD-TC-031469.step3.void-return.json<br>TC-031475 → TD-TC-031475.step1.return.json, TD-TC-031475.step2.void-return.json<br>TC-031476 → TD-TC-031476.step1.return.json, TD-TC-031476.step2.void-return.json<br>TC-031478 → TD-TC-031478.step1.return.json, TD-TC-031478.step2.void-return.json, TD-TC-031478.step3.void-return.json<br>TC-031484 → TD-TC-031484.step1.return.json, TD-TC-031484.step2.void-return.json<br>TC-031485 → TD-TC-031485.step1.return.json, TD-TC-031485.step2.void-return.json<br>TC-031487 → TD-TC-031487.step1.return.json, TD-TC-031487.step2.void-return.json, TD-TC-031487.step3.void-return.json<br>TC-031493 → TD-TC-031493.step1.return.json, TD-TC-031493.step2.void-return.json<br>TC-031494 → TD-TC-031494.step1.return.json, TD-TC-031494.step2.void-return.json<br>TC-031496 → TD-TC-031496.step1.return.json, TD-TC-031496.step2.void-return.json, TD-TC-031496.step3.void-return.json<br>TC-031526 → TD-TC-031526.step1.purchase.json, TD-TC-031526.step2.reversal.json, TD-TC-031526.step3.reversal.json<br>TC-031528 → TD-TC-031528.step1.purchase.json, TD-TC-031528.step2.reversal.json, TD-TC-031528.step3.reversal.json<br>TC-031530 → TD-TC-031530.step1.purchase.json, TD-TC-031530.step2.reversal.json, TD-TC-031530.step3.reversal.json<br>TC-031532 → TD-TC-031532.step1.purchase.json, TD-TC-031532.step2.reversal.json, TD-TC-031532.step3.reversal.json<br>TC-031551 → TD-TC-031551.json<br>TC-031552 → TD-TC-031552.json<br>TC-031553 → TD-TC-031553.json<br>TC-031555 → TD-TC-031555.json<br>TC-031557 → TD-TC-031557.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-031247.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031248** (BR48_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031248.step1.purchase.json`, `TD-TC-031248.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031248.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5565113442222300`**<br>• **Card Discretionary Block Data** = **`31081016801269847010`**<br>• **Encrypted PIN Block Data** = **`B3005AA123EF9FE2E2D0B3F2660312DAC2D5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031248.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5565113442222300`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312481`**<br>• **Approval Number** = **`F4YG7U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-031248.step1.purchase.json line 10](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031248.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-031552 → TD-TC-031552.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031552** (BR48_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-031552.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5568623004086767`**<br>• **Card Discretionary Block Data** = **`32111019272848600610`**<br>• **Encrypted PIN Block Data** = **`25C446BBD6AB38E09C578F430ECF4EA1F4E1`**<br>• **Sequence Number** = **`315521`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-031552.json line 27](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031552.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-031246 → TD-TC-031246.json<br>TC-031252 → TD-TC-031252.json<br>TC-031253 → TD-TC-031253.step1.purchase.json, TD-TC-031253.step2.reversal.json<br>TC-031254 → TD-TC-031254.step1.purchase.json, TD-TC-031254.step2.timeout-reversal.json<br>TC-031257 → TD-TC-031257.step1.purchase.json, TD-TC-031257.step2.timeout-reversal.json<br>TC-031258 → TD-TC-031258.step1.purchase.json, TD-TC-031258.step2.timeout-reversal.json<br>TC-031259 → TD-TC-031259.step1.purchase.json, TD-TC-031259.step2.timeout-reversal.json, TD-TC-031259.step3.timeout-reversal.json, TD-TC-031259.step4.timeout-reversal.json<br>TC-031260 → TD-TC-031260.step1.purchase.json, TD-TC-031260.step2.reversal.json, TD-TC-031260.step3.totals.json<br>TC-031261 → TD-TC-031261.step1.purchase.json, TD-TC-031261.step2.totals.json<br>TC-031264 → TD-TC-031264.json<br>TC-031270 → TD-TC-031270.json<br>TC-031271 → TD-TC-031271.step1.purchase.json, TD-TC-031271.step2.reversal.json<br>TC-031272 → TD-TC-031272.step1.purchase.json, TD-TC-031272.step2.timeout-reversal.json<br>TC-031275 → TD-TC-031275.step1.purchase.json, TD-TC-031275.step2.timeout-reversal.json<br>TC-031276 → TD-TC-031276.step1.purchase.json, TD-TC-031276.step2.timeout-reversal.json<br>TC-031277 → TD-TC-031277.step1.purchase.json, TD-TC-031277.step2.timeout-reversal.json, TD-TC-031277.step3.timeout-reversal.json, TD-TC-031277.step4.timeout-reversal.json<br>TC-031278 → TD-TC-031278.step1.purchase.json, TD-TC-031278.step2.reversal.json, TD-TC-031278.step3.totals.json<br>TC-031279 → TD-TC-031279.step1.purchase.json, TD-TC-031279.step2.totals.json<br>TC-031282 → TD-TC-031282.json<br>TC-031288 → TD-TC-031288.json<br>TC-031289 → TD-TC-031289.step1.purchase.json, TD-TC-031289.step2.reversal.json<br>TC-031290 → TD-TC-031290.step1.purchase.json, TD-TC-031290.step2.timeout-reversal.json<br>TC-031293 → TD-TC-031293.step1.purchase.json, TD-TC-031293.step2.timeout-reversal.json<br>TC-031294 → TD-TC-031294.step1.purchase.json, TD-TC-031294.step2.timeout-reversal.json<br>TC-031295 → TD-TC-031295.step1.purchase.json, TD-TC-031295.step2.timeout-reversal.json, TD-TC-031295.step3.timeout-reversal.json, TD-TC-031295.step4.timeout-reversal.json<br>TC-031296 → TD-TC-031296.step1.purchase.json, TD-TC-031296.step2.reversal.json, TD-TC-031296.step3.totals.json<br>TC-031297 → TD-TC-031297.step1.purchase.json, TD-TC-031297.step2.totals.json<br>TC-031300 → TD-TC-031300.json<br>TC-031306 → TD-TC-031306.json<br>TC-031307 → TD-TC-031307.step1.purchase.json, TD-TC-031307.step2.reversal.json<br>TC-031308 → TD-TC-031308.step1.purchase.json, TD-TC-031308.step2.timeout-reversal.json<br>TC-031311 → TD-TC-031311.step1.purchase.json, TD-TC-031311.step2.timeout-reversal.json<br>TC-031312 → TD-TC-031312.step1.purchase.json, TD-TC-031312.step2.timeout-reversal.json<br>TC-031313 → TD-TC-031313.step1.purchase.json, TD-TC-031313.step2.timeout-reversal.json, TD-TC-031313.step3.timeout-reversal.json, TD-TC-031313.step4.timeout-reversal.json<br>TC-031314 → TD-TC-031314.step1.purchase.json, TD-TC-031314.step2.reversal.json, TD-TC-031314.step3.totals.json<br>TC-031315 → TD-TC-031315.step1.purchase.json, TD-TC-031315.step2.totals.json<br>TC-031318 → TD-TC-031318.step1.auth-only.json, TD-TC-031318.step2.cancellation.json<br>TC-031319 → TD-TC-031319.step1.auth-only.json, TD-TC-031319.step2.completion.json<br>TC-031320 → TD-TC-031320.json<br>TC-031322 → TD-TC-031322.json<br>TC-031323 → TD-TC-031323.json<br>TC-031324 → TD-TC-031324.json<br>TC-031325 → TD-TC-031325.json<br>TC-031326 → TD-TC-031326.json<br>TC-031328 → TD-TC-031328.json<br>TC-031329 → TD-TC-031329.json<br>TC-031330 → TD-TC-031330.json<br>TC-031331 → TD-TC-031331.json<br>TC-031338 → TD-TC-031338.json<br>TC-031340 → TD-TC-031340.step1.auth-only.json, TD-TC-031340.step2.cancellation.json<br>TC-031341 → TD-TC-031341.step1.auth-only.json, TD-TC-031341.step2.completion.json<br>TC-031342 → TD-TC-031342.step1.auth-only.json, TD-TC-031342.step2.completion.json, TD-TC-031342.step3.reversal.json<br>TC-031343 → TD-TC-031343.step1.auth-only.json, TD-TC-031343.step2.completion.json, TD-TC-031343.step3.timeout-reversal.json<br>TC-031344 → TD-TC-031344.step1.auth-only.json, TD-TC-031344.step2.completion.json<br>TC-031345 → TD-TC-031345.step1.auth-only.json, TD-TC-031345.step2.completion.json<br>TC-031347 → TD-TC-031347.step1.auth-only.json, TD-TC-031347.step2.cancellation.json, TD-TC-031347.step3.totals.json<br>TC-031348 → TD-TC-031348.step1.auth-only.json, TD-TC-031348.step2.completion.json, TD-TC-031348.step3.totals.json<br>TC-031349 → TD-TC-031349.step1.auth-only.json, TD-TC-031349.step2.totals.json<br>TC-031351 → TD-TC-031351.json<br>TC-031352 → TD-TC-031352.json<br>TC-031355 → TD-TC-031355.json<br>TC-031356 → TD-TC-031356.json<br>TC-031358 → TD-TC-031358.json<br>TC-031359 → TD-TC-031359.json<br>TC-031361 → TD-TC-031361.json<br>TC-031362 → TD-TC-031362.json<br>TC-031363 → TD-TC-031363.json<br>TC-031364 → TD-TC-031364.json<br>TC-031365 → TD-TC-031365.json<br>TC-031367 → TD-TC-031367.json<br>TC-031368 → TD-TC-031368.json<br>TC-031369 → TD-TC-031369.json<br>TC-031370 → TD-TC-031370.json<br>TC-031377 → TD-TC-031377.json<br>TC-031379 → TD-TC-031379.step1.auth-only.json, TD-TC-031379.step2.cancellation.json<br>TC-031380 → TD-TC-031380.step1.auth-only.json, TD-TC-031380.step2.completion.json<br>TC-031381 → TD-TC-031381.step1.auth-only.json, TD-TC-031381.step2.completion.json, TD-TC-031381.step3.reversal.json<br>TC-031382 → TD-TC-031382.step1.auth-only.json, TD-TC-031382.step2.completion.json, TD-TC-031382.step3.timeout-reversal.json<br>TC-031383 → TD-TC-031383.step1.auth-only.json, TD-TC-031383.step2.completion.json<br>TC-031384 → TD-TC-031384.step1.auth-only.json, TD-TC-031384.step2.completion.json<br>TC-031386 → TD-TC-031386.step1.auth-only.json, TD-TC-031386.step2.cancellation.json, TD-TC-031386.step3.totals.json<br>TC-031387 → TD-TC-031387.step1.auth-only.json, TD-TC-031387.step2.completion.json, TD-TC-031387.step3.totals.json<br>TC-031388 → TD-TC-031388.step1.auth-only.json, TD-TC-031388.step2.totals.json<br>TC-031390 → TD-TC-031390.json<br>TC-031391 → TD-TC-031391.json<br>TC-031394 → TD-TC-031394.json<br>TC-031396 → TD-TC-031396.json<br>TC-031397 → TD-TC-031397.json<br>TC-031398 → TD-TC-031398.json<br>TC-031399 → TD-TC-031399.json<br>TC-031400 → TD-TC-031400.json<br>TC-031402 → TD-TC-031402.json<br>TC-031403 → TD-TC-031403.json<br>TC-031404 → TD-TC-031404.json<br>TC-031405 → TD-TC-031405.json<br>TC-031412 → TD-TC-031412.json<br>TC-031414 → TD-TC-031414.step1.auth-only.json, TD-TC-031414.step2.cancellation.json<br>TC-031415 → TD-TC-031415.step1.auth-only.json, TD-TC-031415.step2.completion.json<br>TC-031416 → TD-TC-031416.step1.auth-only.json, TD-TC-031416.step2.completion.json, TD-TC-031416.step3.reversal.json<br>TC-031417 → TD-TC-031417.step1.auth-only.json, TD-TC-031417.step2.completion.json, TD-TC-031417.step3.timeout-reversal.json<br>TC-031418 → TD-TC-031418.step1.auth-only.json, TD-TC-031418.step2.completion.json<br>TC-031419 → TD-TC-031419.step1.auth-only.json, TD-TC-031419.step2.completion.json<br>TC-031421 → TD-TC-031421.step1.auth-only.json, TD-TC-031421.step2.cancellation.json, TD-TC-031421.step3.totals.json<br>TC-031422 → TD-TC-031422.step1.auth-only.json, TD-TC-031422.step2.completion.json, TD-TC-031422.step3.totals.json<br>TC-031423 → TD-TC-031423.step1.auth-only.json, TD-TC-031423.step2.totals.json<br>TC-031425 → TD-TC-031425.json<br>TC-031426 → TD-TC-031426.json<br>TC-031429 → TD-TC-031429.json<br>TC-031431 → TD-TC-031431.json<br>TC-031432 → TD-TC-031432.json<br>TC-031433 → TD-TC-031433.json<br>TC-031434 → TD-TC-031434.json<br>TC-031435 → TD-TC-031435.json<br>TC-031437 → TD-TC-031437.json<br>TC-031438 → TD-TC-031438.json<br>TC-031439 → TD-TC-031439.json<br>TC-031440 → TD-TC-031440.json<br>TC-031447 → TD-TC-031447.json<br>TC-031449 → TD-TC-031449.step1.auth-only.json, TD-TC-031449.step2.cancellation.json<br>TC-031450 → TD-TC-031450.step1.auth-only.json, TD-TC-031450.step2.completion.json<br>TC-031451 → TD-TC-031451.step1.auth-only.json, TD-TC-031451.step2.completion.json, TD-TC-031451.step3.reversal.json<br>TC-031452 → TD-TC-031452.step1.auth-only.json, TD-TC-031452.step2.completion.json, TD-TC-031452.step3.timeout-reversal.json<br>TC-031453 → TD-TC-031453.step1.auth-only.json, TD-TC-031453.step2.completion.json<br>TC-031454 → TD-TC-031454.step1.auth-only.json, TD-TC-031454.step2.completion.json<br>TC-031456 → TD-TC-031456.step1.auth-only.json, TD-TC-031456.step2.cancellation.json, TD-TC-031456.step3.totals.json<br>TC-031457 → TD-TC-031457.step1.auth-only.json, TD-TC-031457.step2.completion.json, TD-TC-031457.step3.totals.json<br>TC-031458 → TD-TC-031458.step1.auth-only.json, TD-TC-031458.step2.totals.json<br>TC-031460 → TD-TC-031460.json<br>TC-031461 → TD-TC-031461.json<br>TC-031464 → TD-TC-031464.step1.return.json, TD-TC-031464.step2.void-return.json<br>TC-031465 → TD-TC-031465.json<br>TC-031468 → TD-TC-031468.step1.return.json, TD-TC-031468.step2.void-return.json<br>TC-031470 → TD-TC-031470.step1.return.json, TD-TC-031470.step2.void-return.json, TD-TC-031470.step3.totals.json<br>TC-031471 → TD-TC-031471.step1.return.json, TD-TC-031471.step2.totals.json<br>TC-031474 → TD-TC-031474.json<br>TC-031477 → TD-TC-031477.step1.return.json, TD-TC-031477.step2.void-return.json<br>TC-031479 → TD-TC-031479.step1.return.json, TD-TC-031479.step2.void-return.json, TD-TC-031479.step3.totals.json<br>TC-031480 → TD-TC-031480.step1.return.json, TD-TC-031480.step2.totals.json<br>TC-031483 → TD-TC-031483.json<br>TC-031486 → TD-TC-031486.step1.return.json, TD-TC-031486.step2.void-return.json<br>TC-031488 → TD-TC-031488.step1.return.json, TD-TC-031488.step2.void-return.json, TD-TC-031488.step3.totals.json<br>TC-031489 → TD-TC-031489.step1.return.json, TD-TC-031489.step2.totals.json<br>TC-031492 → TD-TC-031492.json<br>TC-031495 → TD-TC-031495.step1.return.json, TD-TC-031495.step2.void-return.json<br>TC-031497 → TD-TC-031497.step1.return.json, TD-TC-031497.step2.void-return.json, TD-TC-031497.step3.totals.json<br>TC-031498 → TD-TC-031498.step1.return.json, TD-TC-031498.step2.totals.json<br>TC-031501 → TD-TC-031501.json<br>TC-031502 → TD-TC-031502.step1.balance-inquiry.json, TD-TC-031502.step2.totals.json<br>TC-031505 → TD-TC-031505.json<br>TC-031506 → TD-TC-031506.step1.balance-inquiry.json, TD-TC-031506.step2.totals.json<br>TC-031509 → TD-TC-031509.json<br>TC-031510 → TD-TC-031510.step1.balance-inquiry.json, TD-TC-031510.step2.totals.json<br>TC-031513 → TD-TC-031513.json<br>TC-031514 → TD-TC-031514.step1.balance-inquiry.json, TD-TC-031514.step2.totals.json<br>TC-031517 → TD-TC-031517.json<br>TC-031518 → TD-TC-031518.json<br>TC-031519 → TD-TC-031519.json<br>TC-031520 → TD-TC-031520.json<br>TC-031521 → TD-TC-031521.json<br>TC-031522 → TD-TC-031522.json<br>TC-031523 → TD-TC-031523.json<br>TC-031524 → TD-TC-031524.json<br>TC-031525 → TD-TC-031525.json<br>TC-031527 → TD-TC-031527.json<br>TC-031529 → TD-TC-031529.json<br>TC-031531 → TD-TC-031531.json<br>TC-031533 → TD-TC-031533.json<br>TC-031535 → TD-TC-031535.json<br>TC-031537 → TD-TC-031537.json<br>TC-031539 → TD-TC-031539.json<br>TC-031541 → TD-TC-031541.json<br>TC-031542 → TD-TC-031542.json<br>TC-031543 → TD-TC-031543.json<br>TC-031544 → TD-TC-031544.json<br>TC-031545 → TD-TC-031545.json<br>TC-031546 → TD-TC-031546.json<br>TC-031547 → TD-TC-031547.json<br>TC-031548 → TD-TC-031548.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-031245.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031246** (BR48_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031246.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5532772331824680`**<br>• **Card Discretionary Block Data** = **`29051019773184324410`**<br>• **Encrypted PIN Block Data** = **`46322DA445E77814CFEED012EA0B107CC7FF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312461`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-031246.json line 10](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031246.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-031261 → TD-TC-031261.step1.purchase.json, TD-TC-031261.step2.totals.json<br>TC-031279 → TD-TC-031279.step1.purchase.json, TD-TC-031279.step2.totals.json<br>TC-031297 → TD-TC-031297.step1.purchase.json, TD-TC-031297.step2.totals.json<br>TC-031315 → TD-TC-031315.step1.purchase.json, TD-TC-031315.step2.totals.json<br>TC-031348 → TD-TC-031348.step1.auth-only.json, TD-TC-031348.step2.completion.json, TD-TC-031348.step3.totals.json<br>TC-031349 → TD-TC-031349.step1.auth-only.json, TD-TC-031349.step2.totals.json<br>TC-031387 → TD-TC-031387.step1.auth-only.json, TD-TC-031387.step2.completion.json, TD-TC-031387.step3.totals.json<br>TC-031388 → TD-TC-031388.step1.auth-only.json, TD-TC-031388.step2.totals.json<br>TC-031422 → TD-TC-031422.step1.auth-only.json, TD-TC-031422.step2.completion.json, TD-TC-031422.step3.totals.json<br>TC-031423 → TD-TC-031423.step1.auth-only.json, TD-TC-031423.step2.totals.json<br>TC-031457 → TD-TC-031457.step1.auth-only.json, TD-TC-031457.step2.completion.json, TD-TC-031457.step3.totals.json<br>TC-031458 → TD-TC-031458.step1.auth-only.json, TD-TC-031458.step2.totals.json<br>TC-031470 → TD-TC-031470.step1.return.json, TD-TC-031470.step2.void-return.json, TD-TC-031470.step3.totals.json<br>TC-031471 → TD-TC-031471.step1.return.json, TD-TC-031471.step2.totals.json<br>TC-031479 → TD-TC-031479.step1.return.json, TD-TC-031479.step2.void-return.json, TD-TC-031479.step3.totals.json<br>TC-031480 → TD-TC-031480.step1.return.json, TD-TC-031480.step2.totals.json<br>TC-031488 → TD-TC-031488.step1.return.json, TD-TC-031488.step2.void-return.json, TD-TC-031488.step3.totals.json<br>TC-031489 → TD-TC-031489.step1.return.json, TD-TC-031489.step2.totals.json<br>TC-031497 → TD-TC-031497.step1.return.json, TD-TC-031497.step2.void-return.json, TD-TC-031497.step3.totals.json<br>TC-031498 → TD-TC-031498.step1.return.json, TD-TC-031498.step2.totals.json<br>TC-031502 → TD-TC-031502.step1.balance-inquiry.json, TD-TC-031502.step2.totals.json<br>TC-031506 → TD-TC-031506.step1.balance-inquiry.json, TD-TC-031506.step2.totals.json<br>TC-031510 → TD-TC-031510.step1.balance-inquiry.json, TD-TC-031510.step2.totals.json<br>TC-031514 → TD-TC-031514.step1.balance-inquiry.json, TD-TC-031514.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031261** (BR48_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-031261.step1.purchase.json`, `TD-TC-031261.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031261.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532599370018050`**<br>• **Card Discretionary Block Data** = **`30021014253465374910`**<br>• **Encrypted PIN Block Data** = **`5EDCF3D72FFD84B98E1B2C3FCF04E717F35A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031261.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4D9W3BSJ`**<br>• **Software Version** = **`8EIPHUZ0`**<br>• **Firmware Version** = **`NCXR9A8B`**<br>• **Sequence Number** = **`312612`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-031261.step2.totals.json line 20](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031261.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-031248 → TD-TC-031248.step1.purchase.json, TD-TC-031248.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031248** (BR48_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031248.step1.purchase.json`, `TD-TC-031248.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031248.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5565113442222300`**<br>• **Card Discretionary Block Data** = **`31081016801269847010`**<br>• **Encrypted PIN Block Data** = **`B3005AA123EF9FE2E2D0B3F2660312DAC2D5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031248.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5565113442222300`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312481`**<br>• **Approval Number** = **`F4YG7U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-031248.step2.reversal.json line 9](<../../../../30_11_11_full_run/connectpay_debit/test_data/TD-TC-031248.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-031253 → TD-TC-031253.step1.purchase.json, TD-TC-031253.step2.reversal.json<br>TC-031254 → TD-TC-031254.step1.purchase.json, TD-TC-031254.step2.timeout-reversal.json<br>TC-031255 → TD-TC-031255.step1.purchase.json, TD-TC-031255.step2.timeout-reversal.json, TD-TC-031255.step3.timeout-reversal.json<br>TC-031257 → TD-TC-031257.step1.purchase.json, TD-TC-031257.step2.timeout-reversal.json<br>TC-031258 → TD-TC-031258.step1.purchase.json, TD-TC-031258.step2.timeout-reversal.json<br>TC-031259 → TD-TC-031259.step1.purchase.json, TD-TC-031259.step2.timeout-reversal.json, TD-TC-031259.step3.timeout-reversal.json, TD-TC-031259.step4.timeout-reversal.json<br>TC-031260 → TD-TC-031260.step1.purchase.json, TD-TC-031260.step2.reversal.json, TD-TC-031260.step3.totals.json<br>TC-031271 → TD-TC-031271.step1.purchase.json, TD-TC-031271.step2.reversal.json<br>TC-031272 → TD-TC-031272.step1.purchase.json, TD-TC-031272.step2.timeout-reversal.json<br>TC-031273 → TD-TC-031273.step1.purchase.json, TD-TC-031273.step2.timeout-reversal.json, TD-TC-031273.step3.timeout-reversal.json<br>TC-031275 → TD-TC-031275.step1.purchase.json, TD-TC-031275.step2.timeout-reversal.json<br>TC-031276 → TD-TC-031276.step1.purchase.json, TD-TC-031276.step2.timeout-reversal.json<br>TC-031277 → TD-TC-031277.step1.purchase.json, TD-TC-031277.step2.timeout-reversal.json, TD-TC-031277.step3.timeout-reversal.json, TD-TC-031277.step4.timeout-reversal.json<br>TC-031278 → TD-TC-031278.step1.purchase.json, TD-TC-031278.step2.reversal.json, TD-TC-031278.step3.totals.json<br>TC-031289 → TD-TC-031289.step1.purchase.json, TD-TC-031289.step2.reversal.json<br>TC-031290 → TD-TC-031290.step1.purchase.json, TD-TC-031290.step2.timeout-reversal.json<br>TC-031291 → TD-TC-031291.step1.purchase.json, TD-TC-031291.step2.timeout-reversal.json, TD-TC-031291.step3.timeout-reversal.json<br>TC-031293 → TD-TC-031293.step1.purchase.json, TD-TC-031293.step2.timeout-reversal.json<br>TC-031294 → TD-TC-031294.step1.purchase.json, TD-TC-031294.step2.timeout-reversal.json<br>TC-031295 → TD-TC-031295.step1.purchase.json, TD-TC-031295.step2.timeout-reversal.json, TD-TC-031295.step3.timeout-reversal.json, TD-TC-031295.step4.timeout-reversal.json<br>TC-031296 → TD-TC-031296.step1.purchase.json, TD-TC-031296.step2.reversal.json, TD-TC-031296.step3.totals.json<br>TC-031307 → TD-TC-031307.step1.purchase.json, TD-TC-031307.step2.reversal.json<br>TC-031308 → TD-TC-031308.step1.purchase.json, TD-TC-031308.step2.timeout-reversal.json<br>TC-031309 → TD-TC-031309.step1.purchase.json, TD-TC-031309.step2.timeout-reversal.json, TD-TC-031309.step3.timeout-reversal.json<br>TC-031311 → TD-TC-031311.step1.purchase.json, TD-TC-031311.step2.timeout-reversal.json<br>TC-031312 → TD-TC-031312.step1.purchase.json, TD-TC-031312.step2.timeout-reversal.json<br>TC-031313 → TD-TC-031313.step1.purchase.json, TD-TC-031313.step2.timeout-reversal.json, TD-TC-031313.step3.timeout-reversal.json, TD-TC-031313.step4.timeout-reversal.json<br>TC-031314 → TD-TC-031314.step1.purchase.json, TD-TC-031314.step2.reversal.json, TD-TC-031314.step3.totals.json<br>TC-031318 → TD-TC-031318.step1.auth-only.json, TD-TC-031318.step2.cancellation.json<br>TC-031340 → TD-TC-031340.step1.auth-only.json, TD-TC-031340.step2.cancellation.json<br>TC-031342 → TD-TC-031342.step1.auth-only.json, TD-TC-031342.step2.completion.json, TD-TC-031342.step3.reversal.json<br>TC-031343 → TD-TC-031343.step1.auth-only.json, TD-TC-031343.step2.completion.json, TD-TC-031343.step3.timeout-reversal.json<br>TC-031346 → TD-TC-031346.step1.auth-only.json, TD-TC-031346.step2.cancellation.json, TD-TC-031346.step3.cancellation.json<br>TC-031347 → TD-TC-031347.step1.auth-only.json, TD-TC-031347.step2.cancellation.json, TD-TC-031347.step3.totals.json<br>TC-031358 → TD-TC-031358.json<br>TC-031379 → TD-TC-031379.step1.auth-only.json, TD-TC-031379.step2.cancellation.json<br>TC-031381 → TD-TC-031381.step1.auth-only.json, TD-TC-031381.step2.completion.json, TD-TC-031381.step3.reversal.json<br>TC-031382 → TD-TC-031382.step1.auth-only.json, TD-TC-031382.step2.completion.json, TD-TC-031382.step3.timeout-reversal.json<br>TC-031385 → TD-TC-031385.step1.auth-only.json, TD-TC-031385.step2.cancellation.json, TD-TC-031385.step3.cancellation.json<br>TC-031386 → TD-TC-031386.step1.auth-only.json, TD-TC-031386.step2.cancellation.json, TD-TC-031386.step3.totals.json<br>TC-031414 → TD-TC-031414.step1.auth-only.json, TD-TC-031414.step2.cancellation.json<br>TC-031416 → TD-TC-031416.step1.auth-only.json, TD-TC-031416.step2.completion.json, TD-TC-031416.step3.reversal.json<br>TC-031417 → TD-TC-031417.step1.auth-only.json, TD-TC-031417.step2.completion.json, TD-TC-031417.step3.timeout-reversal.json<br>TC-031420 → TD-TC-031420.step1.auth-only.json, TD-TC-031420.step2.cancellation.json, TD-TC-031420.step3.cancellation.json<br>TC-031421 → TD-TC-031421.step1.auth-only.json, TD-TC-031421.step2.cancellation.json, TD-TC-031421.step3.totals.json<br>TC-031449 → TD-TC-031449.step1.auth-only.json, TD-TC-031449.step2.cancellation.json<br>TC-031451 → TD-TC-031451.step1.auth-only.json, TD-TC-031451.step2.completion.json, TD-TC-031451.step3.reversal.json<br>TC-031452 → TD-TC-031452.step1.auth-only.json, TD-TC-031452.step2.completion.json, TD-TC-031452.step3.timeout-reversal.json<br>TC-031455 → TD-TC-031455.step1.auth-only.json, TD-TC-031455.step2.cancellation.json, TD-TC-031455.step3.cancellation.json<br>TC-031456 → TD-TC-031456.step1.auth-only.json, TD-TC-031456.step2.cancellation.json, TD-TC-031456.step3.totals.json<br>TC-031464 → TD-TC-031464.step1.return.json, TD-TC-031464.step2.void-return.json<br>TC-031465 → TD-TC-031465.json<br>TC-031466 → TD-TC-031466.step1.return.json, TD-TC-031466.step2.void-return.json<br>TC-031467 → TD-TC-031467.step1.return.json, TD-TC-031467.step2.void-return.json<br>TC-031468 → TD-TC-031468.step1.return.json, TD-TC-031468.step2.void-return.json<br>TC-031469 → TD-TC-031469.step1.return.json, TD-TC-031469.step2.void-return.json, TD-TC-031469.step3.void-return.json<br>TC-031470 → TD-TC-031470.step1.return.json, TD-TC-031470.step2.void-return.json, TD-TC-031470.step3.totals.json<br>TC-031471 → TD-TC-031471.step1.return.json, TD-TC-031471.step2.totals.json<br>TC-031474 → TD-TC-031474.json<br>TC-031475 → TD-TC-031475.step1.return.json, TD-TC-031475.step2.void-return.json<br>TC-031476 → TD-TC-031476.step1.return.json, TD-TC-031476.step2.void-return.json<br>TC-031477 → TD-TC-031477.step1.return.json, TD-TC-031477.step2.void-return.json<br>TC-031478 → TD-TC-031478.step1.return.json, TD-TC-031478.step2.void-return.json, TD-TC-031478.step3.void-return.json<br>TC-031479 → TD-TC-031479.step1.return.json, TD-TC-031479.step2.void-return.json, TD-TC-031479.step3.totals.json<br>TC-031480 → TD-TC-031480.step1.return.json, TD-TC-031480.step2.totals.json<br>TC-031483 → TD-TC-031483.json<br>TC-031484 → TD-TC-031484.step1.return.json, TD-TC-031484.step2.void-return.json<br>TC-031485 → TD-TC-031485.step1.return.json, TD-TC-031485.step2.void-return.json<br>TC-031486 → TD-TC-031486.step1.return.json, TD-TC-031486.step2.void-return.json<br>TC-031487 → TD-TC-031487.step1.return.json, TD-TC-031487.step2.void-return.json, TD-TC-031487.step3.void-return.json<br>TC-031488 → TD-TC-031488.step1.return.json, TD-TC-031488.step2.void-return.json, TD-TC-031488.step3.totals.json<br>TC-031489 → TD-TC-031489.step1.return.json, TD-TC-031489.step2.totals.json<br>TC-031492 → TD-TC-031492.json<br>TC-031493 → TD-TC-031493.step1.return.json, TD-TC-031493.step2.void-return.json<br>TC-031494 → TD-TC-031494.step1.return.json, TD-TC-031494.step2.void-return.json<br>TC-031495 → TD-TC-031495.step1.return.json, TD-TC-031495.step2.void-return.json<br>TC-031496 → TD-TC-031496.step1.return.json, TD-TC-031496.step2.void-return.json, TD-TC-031496.step3.void-return.json<br>TC-031497 → TD-TC-031497.step1.return.json, TD-TC-031497.step2.void-return.json, TD-TC-031497.step3.totals.json<br>TC-031498 → TD-TC-031498.step1.return.json, TD-TC-031498.step2.totals.json<br>TC-031501 → TD-TC-031501.json<br>TC-031502 → TD-TC-031502.step1.balance-inquiry.json, TD-TC-031502.step2.totals.json<br>TC-031505 → TD-TC-031505.json<br>TC-031506 → TD-TC-031506.step1.balance-inquiry.json, TD-TC-031506.step2.totals.json<br>TC-031509 → TD-TC-031509.json<br>TC-031510 → TD-TC-031510.step1.balance-inquiry.json, TD-TC-031510.step2.totals.json<br>TC-031513 → TD-TC-031513.json<br>TC-031514 → TD-TC-031514.step1.balance-inquiry.json, TD-TC-031514.step2.totals.json<br>TC-031526 → TD-TC-031526.step1.purchase.json, TD-TC-031526.step2.reversal.json, TD-TC-031526.step3.reversal.json<br>TC-031528 → TD-TC-031528.step1.purchase.json, TD-TC-031528.step2.reversal.json, TD-TC-031528.step3.reversal.json<br>TC-031530 → TD-TC-031530.step1.purchase.json, TD-TC-031530.step2.reversal.json, TD-TC-031530.step3.reversal.json<br>TC-031532 → TD-TC-031532.step1.purchase.json, TD-TC-031532.step2.reversal.json, TD-TC-031532.step3.reversal.json<br>TC-031541 → TD-TC-031541.json<br>TC-031542 → TD-TC-031542.json<br>TC-031543 → TD-TC-031543.json<br>TC-031544 → TD-TC-031544.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-031245.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031253** (BR48_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-031253.step1.purchase.json`, `TD-TC-031253.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031253.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560874658453682`**<br>• **Card Discretionary Block Data** = **`31121011638730609210`**<br>• **Encrypted PIN Block Data** = **`CE2FDA31CFCA94416E00A57B15577DA65990`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-031253.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560874658453682`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312531`**<br>• **Approval Number** = **`F3UV7A`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/connectpay_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-031320 → TD-TC-031320.json<br>TC-031328 → TD-TC-031328.json<br>TC-031338 → TD-TC-031338.json<br>TC-031359 → TD-TC-031359.json<br>TC-031367 → TD-TC-031367.json<br>TC-031377 → TD-TC-031377.json<br>TC-031394 → TD-TC-031394.json<br>TC-031402 → TD-TC-031402.json<br>TC-031412 → TD-TC-031412.json<br>TC-031429 → TD-TC-031429.json<br>TC-031437 → TD-TC-031437.json<br>TC-031447 → TD-TC-031447.json<br>TC-031551 → TD-TC-031551.json<br>TC-031552 → TD-TC-031552.json<br>TC-031553 → TD-TC-031553.json<br>TC-031555 → TD-TC-031555.json<br>TC-031557 → TD-TC-031557.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031320** (BR48_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-031320.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5565185301956962`**<br>• **Card Discretionary Block Data** = **`30091018645999005610`**<br>• **Encrypted PIN Block Data** = **`6A45FB73A8A4E91C1E768BDC5EACF09485BF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`313201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/connectpay_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[7]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-031245`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME.<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `d4f21fa6`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031245** (BR48_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-031245.step1.purchase.json`, `TD-TC-031245.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME. ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-031348`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): Opened the totals file: CODE-RULE-053 excludes AO from the grand total but no rule states whether the AO bucket is sent after the authorization is completed.<br><br>**Action:** AO bucket after the completion - to confirm with BUYPASS<br><br>**Recorded review:** `30b32260`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031348** (BR48_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-031348.step1.auth-only.json`, `TD-TC-031348.step2.completion.json`, `TD-TC-031348.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 card buckets`<br><br>**Step 2: What the test data sends / setup.** `only bucket 'DB  ' (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the totals file: CODE-RULE-053 excludes AO from the grand total but no rule states whether the AO bucket is sent after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completion - to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-031471`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values.<br><br>**Action:** Sign of a negative net amount in the Totals Request (not stated by ATL105)<br><br>**Recorded review:** `f57e6973`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031471** (BR48_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-031471.step1.return.json`, `TD-TC-031471.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Request → Segment 105 card bucket`<br><br>**Step 2: What the test data sends / setup.** `Merchandise Return 1500, then totals DB count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values. ⚠️<br><br>**Step 4: Action.** Sign of a negative net amount in the Totals Request (not stated by ATL105)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-031251 → TD-TC-031251.step1.purchase.json, TD-TC-031251.step2.timeout-reversal.json<br>TC-031266 → TD-TC-031266.step1.purchase.json, TD-TC-031266.step2.reversal.json<br>TC-031269 → TD-TC-031269.step1.purchase.json, TD-TC-031269.step2.timeout-reversal.json<br>TC-031284 → TD-TC-031284.step1.purchase.json, TD-TC-031284.step2.reversal.json<br>TC-031287 → TD-TC-031287.step1.purchase.json, TD-TC-031287.step2.timeout-reversal.json<br>TC-031302 → TD-TC-031302.step1.purchase.json, TD-TC-031302.step2.reversal.json<br>TC-031305 → TD-TC-031305.step1.purchase.json, TD-TC-031305.step2.timeout-reversal.json<br>TC-031335 → TD-TC-031335.step1.auth-only.json, TD-TC-031335.step2.cancellation.json<br>TC-031337 → TD-TC-031337.step1.auth-only.json, TD-TC-031337.step2.completion.json<br>TC-031374 → TD-TC-031374.step1.auth-only.json, TD-TC-031374.step2.cancellation.json<br>TC-031376 → TD-TC-031376.step1.auth-only.json, TD-TC-031376.step2.completion.json<br>TC-031409 → TD-TC-031409.step1.auth-only.json, TD-TC-031409.step2.cancellation.json<br>TC-031411 → TD-TC-031411.step1.auth-only.json, TD-TC-031411.step2.completion.json<br>TC-031444 → TD-TC-031444.step1.auth-only.json, TD-TC-031444.step2.cancellation.json<br>TC-031446 → TD-TC-031446.step1.auth-only.json, TD-TC-031446.step2.completion.json<br>TC-031467 → TD-TC-031467.step1.return.json, TD-TC-031467.step2.void-return.json<br>TC-031476 → TD-TC-031476.step1.return.json, TD-TC-031476.step2.void-return.json<br>TC-031485 → TD-TC-031485.step1.return.json, TD-TC-031485.step2.void-return.json<br>TC-031494 → TD-TC-031494.step1.return.json, TD-TC-031494.step2.void-return.json<br>TC-031553 → TD-TC-031553.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031251** (BR48_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031251.step1.purchase.json`, `TD-TC-031251.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-031251.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-031247`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)<br><br>**Recorded review:** `2e197f16`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031247** (BR48_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031247.step1.purchase.json`, `TD-TC-031247.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-031357`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.2.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br><br>**Conclusion:** Negative premise stated in ATL105<br><br>**Recorded review:** `bbac6740`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031357** (BR48_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ConnectPay Debit card (transaction not supported) → declined<br>**File:** `TD-TC-031357.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective (Mail/Phone Reversal, Transaction Type C)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal sent on a ConnectPay Debit card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.2.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Negative premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-031245`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)<br><br>**Recorded review:** `4ab44d58`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_debit/ConnectPay_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031245** (BR48_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-031245.step1.purchase.json`, `TD-TC-031245.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)

</td>
</tr>
</tbody>
</table>
