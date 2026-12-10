# Run Set 30-11-2026: Defect Sheet (Bank of America PayPoint Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-ef2f2fd8b9`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `bank_of_america_paypoint_debit:main:20261130-222007-03afc0` (status `finalized`)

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

**Main:** [Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md>) · easy-read: [Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `bank_of_america_paypoint_debit@20261130-222007-03afc0`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json<br>TC-029492 → TD-TC-029492.step1.auth-only.json, TD-TC-029492.step2.totals.json<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029531 → TD-TC-029531.step1.auth-only.json, TD-TC-029531.step2.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029566 → TD-TC-029566.step1.auth-only.json, TD-TC-029566.step2.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json<br>TC-029601 → TD-TC-029601.step1.auth-only.json, TD-TC-029601.step2.totals.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029491** (BR42_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-029491.step1.auth-only.json`, `TD-TC-029491.step2.completion.json`, `TD-TC-029491.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029491.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5567528183785256`**<br>• **Card Discretionary Block Data** = **`31021018593928618810`**<br>• **Encrypted PIN Block Data** = **`CED76114C50D6B615E534A9364C4221E42AD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`294911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029491.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5567528183785256`**<br>• **Card Discretionary Block Data** = **`3102`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`294911`**<br>• **Approval Number** = **`FQYKRC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-029491.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`B0BP36FZ`**<br>• **Software Version** = **`V5C1IHFR`**<br>• **Firmware Version** = **`F8M3IEGV`**<br>• **Sequence Number** = **`294912`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-029491.step3.totals.json line 5](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-029391 → TD-TC-029391.step1.purchase.json, TD-TC-029391.step2.reversal.json<br>TC-029392 → TD-TC-029392.step1.purchase.json, TD-TC-029392.step2.timeout-reversal.json<br>TC-029393 → TD-TC-029393.step1.purchase.json, TD-TC-029393.step2.timeout-reversal.json<br>TC-029394 → TD-TC-029394.step1.purchase.json, TD-TC-029394.step2.timeout-reversal.json<br>TC-029398 → TD-TC-029398.step1.purchase.json, TD-TC-029398.step2.timeout-reversal.json, TD-TC-029398.step3.timeout-reversal.json<br>TC-029399 → TD-TC-029399.step1.purchase.json, TD-TC-029399.step2.timeout-reversal.json<br>TC-029408 → TD-TC-029408.step1.purchase.json, TD-TC-029408.step2.reversal.json<br>TC-029409 → TD-TC-029409.step1.purchase.json, TD-TC-029409.step2.reversal.json<br>TC-029410 → TD-TC-029410.step1.purchase.json, TD-TC-029410.step2.timeout-reversal.json<br>TC-029411 → TD-TC-029411.step1.purchase.json, TD-TC-029411.step2.timeout-reversal.json<br>TC-029412 → TD-TC-029412.step1.purchase.json, TD-TC-029412.step2.timeout-reversal.json<br>TC-029416 → TD-TC-029416.step1.purchase.json, TD-TC-029416.step2.timeout-reversal.json, TD-TC-029416.step3.timeout-reversal.json<br>TC-029417 → TD-TC-029417.step1.purchase.json, TD-TC-029417.step2.timeout-reversal.json<br>TC-029426 → TD-TC-029426.step1.purchase.json, TD-TC-029426.step2.reversal.json<br>TC-029427 → TD-TC-029427.step1.purchase.json, TD-TC-029427.step2.reversal.json<br>TC-029428 → TD-TC-029428.step1.purchase.json, TD-TC-029428.step2.timeout-reversal.json<br>TC-029429 → TD-TC-029429.step1.purchase.json, TD-TC-029429.step2.timeout-reversal.json<br>TC-029430 → TD-TC-029430.step1.purchase.json, TD-TC-029430.step2.timeout-reversal.json<br>TC-029434 → TD-TC-029434.step1.purchase.json, TD-TC-029434.step2.timeout-reversal.json, TD-TC-029434.step3.timeout-reversal.json<br>TC-029435 → TD-TC-029435.step1.purchase.json, TD-TC-029435.step2.timeout-reversal.json<br>TC-029444 → TD-TC-029444.step1.purchase.json, TD-TC-029444.step2.reversal.json<br>TC-029445 → TD-TC-029445.step1.purchase.json, TD-TC-029445.step2.reversal.json<br>TC-029446 → TD-TC-029446.step1.purchase.json, TD-TC-029446.step2.timeout-reversal.json<br>TC-029447 → TD-TC-029447.step1.purchase.json, TD-TC-029447.step2.timeout-reversal.json<br>TC-029448 → TD-TC-029448.step1.purchase.json, TD-TC-029448.step2.timeout-reversal.json<br>TC-029452 → TD-TC-029452.step1.purchase.json, TD-TC-029452.step2.timeout-reversal.json, TD-TC-029452.step3.timeout-reversal.json<br>TC-029453 → TD-TC-029453.step1.purchase.json, TD-TC-029453.step2.timeout-reversal.json<br>TC-029477 → TD-TC-029477.step1.auth-only.json, TD-TC-029477.step2.cancellation.json<br>TC-029478 → TD-TC-029478.step1.auth-only.json, TD-TC-029478.step2.cancellation.json<br>TC-029479 → TD-TC-029479.step1.auth-only.json, TD-TC-029479.step2.completion.json<br>TC-029480 → TD-TC-029480.step1.auth-only.json, TD-TC-029480.step2.completion.json<br>TC-029489 → TD-TC-029489.step1.auth-only.json, TD-TC-029489.step2.cancellation.json, TD-TC-029489.step3.cancellation.json<br>TC-029493 → TD-TC-029493.step1.auth-only.json, TD-TC-029493.step2.completion.json<br>TC-029500 → TD-TC-029500.json<br>TC-029516 → TD-TC-029516.step1.auth-only.json, TD-TC-029516.step2.cancellation.json<br>TC-029517 → TD-TC-029517.step1.auth-only.json, TD-TC-029517.step2.cancellation.json<br>TC-029518 → TD-TC-029518.step1.auth-only.json, TD-TC-029518.step2.completion.json<br>TC-029519 → TD-TC-029519.step1.auth-only.json, TD-TC-029519.step2.completion.json<br>TC-029528 → TD-TC-029528.step1.auth-only.json, TD-TC-029528.step2.cancellation.json, TD-TC-029528.step3.cancellation.json<br>TC-029532 → TD-TC-029532.step1.auth-only.json, TD-TC-029532.step2.completion.json<br>TC-029551 → TD-TC-029551.step1.auth-only.json, TD-TC-029551.step2.cancellation.json<br>TC-029552 → TD-TC-029552.step1.auth-only.json, TD-TC-029552.step2.cancellation.json<br>TC-029553 → TD-TC-029553.step1.auth-only.json, TD-TC-029553.step2.completion.json<br>TC-029554 → TD-TC-029554.step1.auth-only.json, TD-TC-029554.step2.completion.json<br>TC-029563 → TD-TC-029563.step1.auth-only.json, TD-TC-029563.step2.cancellation.json, TD-TC-029563.step3.cancellation.json<br>TC-029567 → TD-TC-029567.step1.auth-only.json, TD-TC-029567.step2.completion.json<br>TC-029586 → TD-TC-029586.step1.auth-only.json, TD-TC-029586.step2.cancellation.json<br>TC-029587 → TD-TC-029587.step1.auth-only.json, TD-TC-029587.step2.cancellation.json<br>TC-029588 → TD-TC-029588.step1.auth-only.json, TD-TC-029588.step2.completion.json<br>TC-029589 → TD-TC-029589.step1.auth-only.json, TD-TC-029589.step2.completion.json<br>TC-029598 → TD-TC-029598.step1.auth-only.json, TD-TC-029598.step2.cancellation.json, TD-TC-029598.step3.cancellation.json<br>TC-029602 → TD-TC-029602.step1.auth-only.json, TD-TC-029602.step2.completion.json<br>TC-029609 → TD-TC-029609.step1.return.json, TD-TC-029609.step2.void-return.json<br>TC-029610 → TD-TC-029610.step1.return.json, TD-TC-029610.step2.void-return.json<br>TC-029612 → TD-TC-029612.step1.return.json, TD-TC-029612.step2.void-return.json, TD-TC-029612.step3.void-return.json<br>TC-029618 → TD-TC-029618.step1.return.json, TD-TC-029618.step2.void-return.json<br>TC-029619 → TD-TC-029619.step1.return.json, TD-TC-029619.step2.void-return.json<br>TC-029621 → TD-TC-029621.step1.return.json, TD-TC-029621.step2.void-return.json, TD-TC-029621.step3.void-return.json<br>TC-029627 → TD-TC-029627.step1.return.json, TD-TC-029627.step2.void-return.json<br>TC-029628 → TD-TC-029628.step1.return.json, TD-TC-029628.step2.void-return.json<br>TC-029630 → TD-TC-029630.step1.return.json, TD-TC-029630.step2.void-return.json, TD-TC-029630.step3.void-return.json<br>TC-029636 → TD-TC-029636.step1.return.json, TD-TC-029636.step2.void-return.json<br>TC-029637 → TD-TC-029637.step1.return.json, TD-TC-029637.step2.void-return.json<br>TC-029639 → TD-TC-029639.step1.return.json, TD-TC-029639.step2.void-return.json, TD-TC-029639.step3.void-return.json<br>TC-029669 → TD-TC-029669.step1.purchase.json, TD-TC-029669.step2.reversal.json, TD-TC-029669.step3.reversal.json<br>TC-029671 → TD-TC-029671.step1.purchase.json, TD-TC-029671.step2.reversal.json, TD-TC-029671.step3.reversal.json<br>TC-029673 → TD-TC-029673.step1.purchase.json, TD-TC-029673.step2.reversal.json, TD-TC-029673.step3.reversal.json<br>TC-029675 → TD-TC-029675.step1.purchase.json, TD-TC-029675.step2.reversal.json, TD-TC-029675.step3.reversal.json<br>TC-029694 → TD-TC-029694.json<br>TC-029695 → TD-TC-029695.json<br>TC-029696 → TD-TC-029696.json<br>TC-029698 → TD-TC-029698.json<br>TC-029700 → TD-TC-029700.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-029390.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029391** (BR42_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029391.step1.purchase.json`, `TD-TC-029391.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029391.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5569126282454342`**<br>• **Card Discretionary Block Data** = **`28111012408150347210`**<br>• **Encrypted PIN Block Data** = **`73FB614374145F55CC7BEE4794222CA8EF2F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029391.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5569126282454342`**<br>• **Card Discretionary Block Data** = **`2811`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293911`**<br>• **Approval Number** = **`7ITCPB`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-029391.step1.purchase.json line 10](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-029695 → TD-TC-029695.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029695** (BR42_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-029695.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5561919731151727`**<br>• **Card Discretionary Block Data** = **`32121018363582023610`**<br>• **Encrypted PIN Block Data** = **`5A7A407EE93BFE46C15C9295D6302188061D`**<br>• **Sequence Number** = **`296951`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-029695.json line 27](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-029389 → TD-TC-029389.json<br>TC-029395 → TD-TC-029395.json<br>TC-029396 → TD-TC-029396.step1.purchase.json, TD-TC-029396.step2.reversal.json<br>TC-029397 → TD-TC-029397.step1.purchase.json, TD-TC-029397.step2.timeout-reversal.json<br>TC-029400 → TD-TC-029400.step1.purchase.json, TD-TC-029400.step2.timeout-reversal.json<br>TC-029401 → TD-TC-029401.step1.purchase.json, TD-TC-029401.step2.timeout-reversal.json<br>TC-029402 → TD-TC-029402.step1.purchase.json, TD-TC-029402.step2.timeout-reversal.json, TD-TC-029402.step3.timeout-reversal.json, TD-TC-029402.step4.timeout-reversal.json<br>TC-029403 → TD-TC-029403.step1.purchase.json, TD-TC-029403.step2.reversal.json, TD-TC-029403.step3.totals.json<br>TC-029404 → TD-TC-029404.step1.purchase.json, TD-TC-029404.step2.totals.json<br>TC-029407 → TD-TC-029407.json<br>TC-029413 → TD-TC-029413.json<br>TC-029414 → TD-TC-029414.step1.purchase.json, TD-TC-029414.step2.reversal.json<br>TC-029415 → TD-TC-029415.step1.purchase.json, TD-TC-029415.step2.timeout-reversal.json<br>TC-029418 → TD-TC-029418.step1.purchase.json, TD-TC-029418.step2.timeout-reversal.json<br>TC-029419 → TD-TC-029419.step1.purchase.json, TD-TC-029419.step2.timeout-reversal.json<br>TC-029420 → TD-TC-029420.step1.purchase.json, TD-TC-029420.step2.timeout-reversal.json, TD-TC-029420.step3.timeout-reversal.json, TD-TC-029420.step4.timeout-reversal.json<br>TC-029421 → TD-TC-029421.step1.purchase.json, TD-TC-029421.step2.reversal.json, TD-TC-029421.step3.totals.json<br>TC-029422 → TD-TC-029422.step1.purchase.json, TD-TC-029422.step2.totals.json<br>TC-029425 → TD-TC-029425.json<br>TC-029431 → TD-TC-029431.json<br>TC-029432 → TD-TC-029432.step1.purchase.json, TD-TC-029432.step2.reversal.json<br>TC-029433 → TD-TC-029433.step1.purchase.json, TD-TC-029433.step2.timeout-reversal.json<br>TC-029436 → TD-TC-029436.step1.purchase.json, TD-TC-029436.step2.timeout-reversal.json<br>TC-029437 → TD-TC-029437.step1.purchase.json, TD-TC-029437.step2.timeout-reversal.json<br>TC-029438 → TD-TC-029438.step1.purchase.json, TD-TC-029438.step2.timeout-reversal.json, TD-TC-029438.step3.timeout-reversal.json, TD-TC-029438.step4.timeout-reversal.json<br>TC-029439 → TD-TC-029439.step1.purchase.json, TD-TC-029439.step2.reversal.json, TD-TC-029439.step3.totals.json<br>TC-029440 → TD-TC-029440.step1.purchase.json, TD-TC-029440.step2.totals.json<br>TC-029443 → TD-TC-029443.json<br>TC-029449 → TD-TC-029449.json<br>TC-029450 → TD-TC-029450.step1.purchase.json, TD-TC-029450.step2.reversal.json<br>TC-029451 → TD-TC-029451.step1.purchase.json, TD-TC-029451.step2.timeout-reversal.json<br>TC-029454 → TD-TC-029454.step1.purchase.json, TD-TC-029454.step2.timeout-reversal.json<br>TC-029455 → TD-TC-029455.step1.purchase.json, TD-TC-029455.step2.timeout-reversal.json<br>TC-029456 → TD-TC-029456.step1.purchase.json, TD-TC-029456.step2.timeout-reversal.json, TD-TC-029456.step3.timeout-reversal.json, TD-TC-029456.step4.timeout-reversal.json<br>TC-029457 → TD-TC-029457.step1.purchase.json, TD-TC-029457.step2.reversal.json, TD-TC-029457.step3.totals.json<br>TC-029458 → TD-TC-029458.step1.purchase.json, TD-TC-029458.step2.totals.json<br>TC-029461 → TD-TC-029461.step1.auth-only.json, TD-TC-029461.step2.cancellation.json<br>TC-029462 → TD-TC-029462.step1.auth-only.json, TD-TC-029462.step2.completion.json<br>TC-029463 → TD-TC-029463.json<br>TC-029465 → TD-TC-029465.json<br>TC-029466 → TD-TC-029466.json<br>TC-029467 → TD-TC-029467.json<br>TC-029468 → TD-TC-029468.json<br>TC-029469 → TD-TC-029469.json<br>TC-029471 → TD-TC-029471.json<br>TC-029472 → TD-TC-029472.json<br>TC-029473 → TD-TC-029473.json<br>TC-029474 → TD-TC-029474.json<br>TC-029481 → TD-TC-029481.json<br>TC-029483 → TD-TC-029483.step1.auth-only.json, TD-TC-029483.step2.cancellation.json<br>TC-029484 → TD-TC-029484.step1.auth-only.json, TD-TC-029484.step2.completion.json<br>TC-029485 → TD-TC-029485.step1.auth-only.json, TD-TC-029485.step2.completion.json, TD-TC-029485.step3.reversal.json<br>TC-029486 → TD-TC-029486.step1.auth-only.json, TD-TC-029486.step2.completion.json, TD-TC-029486.step3.timeout-reversal.json<br>TC-029487 → TD-TC-029487.step1.auth-only.json, TD-TC-029487.step2.completion.json<br>TC-029488 → TD-TC-029488.step1.auth-only.json, TD-TC-029488.step2.completion.json<br>TC-029490 → TD-TC-029490.step1.auth-only.json, TD-TC-029490.step2.cancellation.json, TD-TC-029490.step3.totals.json<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json<br>TC-029492 → TD-TC-029492.step1.auth-only.json, TD-TC-029492.step2.totals.json<br>TC-029494 → TD-TC-029494.json<br>TC-029495 → TD-TC-029495.json<br>TC-029498 → TD-TC-029498.json<br>TC-029499 → TD-TC-029499.json<br>TC-029501 → TD-TC-029501.json<br>TC-029502 → TD-TC-029502.json<br>TC-029504 → TD-TC-029504.json<br>TC-029505 → TD-TC-029505.json<br>TC-029506 → TD-TC-029506.json<br>TC-029507 → TD-TC-029507.json<br>TC-029508 → TD-TC-029508.json<br>TC-029510 → TD-TC-029510.json<br>TC-029511 → TD-TC-029511.json<br>TC-029512 → TD-TC-029512.json<br>TC-029513 → TD-TC-029513.json<br>TC-029520 → TD-TC-029520.json<br>TC-029522 → TD-TC-029522.step1.auth-only.json, TD-TC-029522.step2.cancellation.json<br>TC-029523 → TD-TC-029523.step1.auth-only.json, TD-TC-029523.step2.completion.json<br>TC-029524 → TD-TC-029524.step1.auth-only.json, TD-TC-029524.step2.completion.json, TD-TC-029524.step3.reversal.json<br>TC-029525 → TD-TC-029525.step1.auth-only.json, TD-TC-029525.step2.completion.json, TD-TC-029525.step3.timeout-reversal.json<br>TC-029526 → TD-TC-029526.step1.auth-only.json, TD-TC-029526.step2.completion.json<br>TC-029527 → TD-TC-029527.step1.auth-only.json, TD-TC-029527.step2.completion.json<br>TC-029529 → TD-TC-029529.step1.auth-only.json, TD-TC-029529.step2.cancellation.json, TD-TC-029529.step3.totals.json<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029531 → TD-TC-029531.step1.auth-only.json, TD-TC-029531.step2.totals.json<br>TC-029533 → TD-TC-029533.json<br>TC-029534 → TD-TC-029534.json<br>TC-029537 → TD-TC-029537.json<br>TC-029539 → TD-TC-029539.json<br>TC-029540 → TD-TC-029540.json<br>TC-029541 → TD-TC-029541.json<br>TC-029542 → TD-TC-029542.json<br>TC-029543 → TD-TC-029543.json<br>TC-029545 → TD-TC-029545.json<br>TC-029546 → TD-TC-029546.json<br>TC-029547 → TD-TC-029547.json<br>TC-029548 → TD-TC-029548.json<br>TC-029555 → TD-TC-029555.json<br>TC-029557 → TD-TC-029557.step1.auth-only.json, TD-TC-029557.step2.cancellation.json<br>TC-029558 → TD-TC-029558.step1.auth-only.json, TD-TC-029558.step2.completion.json<br>TC-029559 → TD-TC-029559.step1.auth-only.json, TD-TC-029559.step2.completion.json, TD-TC-029559.step3.reversal.json<br>TC-029560 → TD-TC-029560.step1.auth-only.json, TD-TC-029560.step2.completion.json, TD-TC-029560.step3.timeout-reversal.json<br>TC-029561 → TD-TC-029561.step1.auth-only.json, TD-TC-029561.step2.completion.json<br>TC-029562 → TD-TC-029562.step1.auth-only.json, TD-TC-029562.step2.completion.json<br>TC-029564 → TD-TC-029564.step1.auth-only.json, TD-TC-029564.step2.cancellation.json, TD-TC-029564.step3.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029566 → TD-TC-029566.step1.auth-only.json, TD-TC-029566.step2.totals.json<br>TC-029568 → TD-TC-029568.json<br>TC-029569 → TD-TC-029569.json<br>TC-029572 → TD-TC-029572.json<br>TC-029574 → TD-TC-029574.json<br>TC-029575 → TD-TC-029575.json<br>TC-029576 → TD-TC-029576.json<br>TC-029577 → TD-TC-029577.json<br>TC-029578 → TD-TC-029578.json<br>TC-029580 → TD-TC-029580.json<br>TC-029581 → TD-TC-029581.json<br>TC-029582 → TD-TC-029582.json<br>TC-029583 → TD-TC-029583.json<br>TC-029590 → TD-TC-029590.json<br>TC-029592 → TD-TC-029592.step1.auth-only.json, TD-TC-029592.step2.cancellation.json<br>TC-029593 → TD-TC-029593.step1.auth-only.json, TD-TC-029593.step2.completion.json<br>TC-029594 → TD-TC-029594.step1.auth-only.json, TD-TC-029594.step2.completion.json, TD-TC-029594.step3.reversal.json<br>TC-029595 → TD-TC-029595.step1.auth-only.json, TD-TC-029595.step2.completion.json, TD-TC-029595.step3.timeout-reversal.json<br>TC-029596 → TD-TC-029596.step1.auth-only.json, TD-TC-029596.step2.completion.json<br>TC-029597 → TD-TC-029597.step1.auth-only.json, TD-TC-029597.step2.completion.json<br>TC-029599 → TD-TC-029599.step1.auth-only.json, TD-TC-029599.step2.cancellation.json, TD-TC-029599.step3.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json<br>TC-029601 → TD-TC-029601.step1.auth-only.json, TD-TC-029601.step2.totals.json<br>TC-029603 → TD-TC-029603.json<br>TC-029604 → TD-TC-029604.json<br>TC-029607 → TD-TC-029607.step1.return.json, TD-TC-029607.step2.void-return.json<br>TC-029608 → TD-TC-029608.json<br>TC-029611 → TD-TC-029611.step1.return.json, TD-TC-029611.step2.void-return.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029614 → TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json<br>TC-029617 → TD-TC-029617.json<br>TC-029620 → TD-TC-029620.step1.return.json, TD-TC-029620.step2.void-return.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029623 → TD-TC-029623.step1.return.json, TD-TC-029623.step2.totals.json<br>TC-029626 → TD-TC-029626.json<br>TC-029629 → TD-TC-029629.step1.return.json, TD-TC-029629.step2.void-return.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029632 → TD-TC-029632.step1.return.json, TD-TC-029632.step2.totals.json<br>TC-029635 → TD-TC-029635.json<br>TC-029638 → TD-TC-029638.step1.return.json, TD-TC-029638.step2.void-return.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json<br>TC-029641 → TD-TC-029641.step1.return.json, TD-TC-029641.step2.totals.json<br>TC-029644 → TD-TC-029644.json<br>TC-029645 → TD-TC-029645.step1.balance-inquiry.json, TD-TC-029645.step2.totals.json<br>TC-029648 → TD-TC-029648.json<br>TC-029649 → TD-TC-029649.step1.balance-inquiry.json, TD-TC-029649.step2.totals.json<br>TC-029652 → TD-TC-029652.json<br>TC-029653 → TD-TC-029653.step1.balance-inquiry.json, TD-TC-029653.step2.totals.json<br>TC-029656 → TD-TC-029656.json<br>TC-029657 → TD-TC-029657.step1.balance-inquiry.json, TD-TC-029657.step2.totals.json<br>TC-029660 → TD-TC-029660.json<br>TC-029661 → TD-TC-029661.json<br>TC-029662 → TD-TC-029662.json<br>TC-029663 → TD-TC-029663.json<br>TC-029664 → TD-TC-029664.json<br>TC-029665 → TD-TC-029665.json<br>TC-029666 → TD-TC-029666.json<br>TC-029667 → TD-TC-029667.json<br>TC-029668 → TD-TC-029668.json<br>TC-029670 → TD-TC-029670.json<br>TC-029672 → TD-TC-029672.json<br>TC-029674 → TD-TC-029674.json<br>TC-029676 → TD-TC-029676.json<br>TC-029678 → TD-TC-029678.json<br>TC-029680 → TD-TC-029680.json<br>TC-029682 → TD-TC-029682.json<br>TC-029684 → TD-TC-029684.json<br>TC-029685 → TD-TC-029685.json<br>TC-029686 → TD-TC-029686.json<br>TC-029687 → TD-TC-029687.json<br>TC-029688 → TD-TC-029688.json<br>TC-029689 → TD-TC-029689.json<br>TC-029690 → TD-TC-029690.json<br>TC-029691 → TD-TC-029691.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-029388.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029389** (BR42_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-029389.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5561795616229899`**<br>• **Card Discretionary Block Data** = **`29081018193041265810`**<br>• **Encrypted PIN Block Data** = **`5181EE9F5AC960E2F5FCB2A3092B6651F3F2`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-029389.json line 10](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data/TD-TC-029389.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-029404 → TD-TC-029404.step1.purchase.json, TD-TC-029404.step2.totals.json<br>TC-029422 → TD-TC-029422.step1.purchase.json, TD-TC-029422.step2.totals.json<br>TC-029440 → TD-TC-029440.step1.purchase.json, TD-TC-029440.step2.totals.json<br>TC-029458 → TD-TC-029458.step1.purchase.json, TD-TC-029458.step2.totals.json<br>TC-029491 → TD-TC-029491.step1.auth-only.json, TD-TC-029491.step2.completion.json, TD-TC-029491.step3.totals.json<br>TC-029492 → TD-TC-029492.step1.auth-only.json, TD-TC-029492.step2.totals.json<br>TC-029530 → TD-TC-029530.step1.auth-only.json, TD-TC-029530.step2.completion.json, TD-TC-029530.step3.totals.json<br>TC-029531 → TD-TC-029531.step1.auth-only.json, TD-TC-029531.step2.totals.json<br>TC-029565 → TD-TC-029565.step1.auth-only.json, TD-TC-029565.step2.completion.json, TD-TC-029565.step3.totals.json<br>TC-029566 → TD-TC-029566.step1.auth-only.json, TD-TC-029566.step2.totals.json<br>TC-029600 → TD-TC-029600.step1.auth-only.json, TD-TC-029600.step2.completion.json, TD-TC-029600.step3.totals.json<br>TC-029601 → TD-TC-029601.step1.auth-only.json, TD-TC-029601.step2.totals.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029614 → TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029623 → TD-TC-029623.step1.return.json, TD-TC-029623.step2.totals.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029632 → TD-TC-029632.step1.return.json, TD-TC-029632.step2.totals.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json<br>TC-029641 → TD-TC-029641.step1.return.json, TD-TC-029641.step2.totals.json<br>TC-029645 → TD-TC-029645.step1.balance-inquiry.json, TD-TC-029645.step2.totals.json<br>TC-029649 → TD-TC-029649.step1.balance-inquiry.json, TD-TC-029649.step2.totals.json<br>TC-029653 → TD-TC-029653.step1.balance-inquiry.json, TD-TC-029653.step2.totals.json<br>TC-029657 → TD-TC-029657.step1.balance-inquiry.json, TD-TC-029657.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029404** (BR42_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-029404.step1.purchase.json`, `TD-TC-029404.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029404.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532735036667886`**<br>• **Card Discretionary Block Data** = **`30081017618833385710`**<br>• **Encrypted PIN Block Data** = **`EA0C75C99DB0294D89AE96D87B08CEAB54A3`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`294041`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029404.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7BOZFT1D`**<br>• **Software Version** = **`3RHA9RVA`**<br>• **Firmware Version** = **`ZGWJZDZW`**<br>• **Sequence Number** = **`294042`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-029404.step2.totals.json line 20](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-029396 → TD-TC-029396.step1.purchase.json, TD-TC-029396.step2.reversal.json<br>TC-029397 → TD-TC-029397.step1.purchase.json, TD-TC-029397.step2.timeout-reversal.json<br>TC-029398 → TD-TC-029398.step1.purchase.json, TD-TC-029398.step2.timeout-reversal.json, TD-TC-029398.step3.timeout-reversal.json<br>TC-029400 → TD-TC-029400.step1.purchase.json, TD-TC-029400.step2.timeout-reversal.json<br>TC-029401 → TD-TC-029401.step1.purchase.json, TD-TC-029401.step2.timeout-reversal.json<br>TC-029402 → TD-TC-029402.step1.purchase.json, TD-TC-029402.step2.timeout-reversal.json, TD-TC-029402.step3.timeout-reversal.json, TD-TC-029402.step4.timeout-reversal.json<br>TC-029403 → TD-TC-029403.step1.purchase.json, TD-TC-029403.step2.reversal.json, TD-TC-029403.step3.totals.json<br>TC-029414 → TD-TC-029414.step1.purchase.json, TD-TC-029414.step2.reversal.json<br>TC-029415 → TD-TC-029415.step1.purchase.json, TD-TC-029415.step2.timeout-reversal.json<br>TC-029416 → TD-TC-029416.step1.purchase.json, TD-TC-029416.step2.timeout-reversal.json, TD-TC-029416.step3.timeout-reversal.json<br>TC-029418 → TD-TC-029418.step1.purchase.json, TD-TC-029418.step2.timeout-reversal.json<br>TC-029419 → TD-TC-029419.step1.purchase.json, TD-TC-029419.step2.timeout-reversal.json<br>TC-029420 → TD-TC-029420.step1.purchase.json, TD-TC-029420.step2.timeout-reversal.json, TD-TC-029420.step3.timeout-reversal.json, TD-TC-029420.step4.timeout-reversal.json<br>TC-029421 → TD-TC-029421.step1.purchase.json, TD-TC-029421.step2.reversal.json, TD-TC-029421.step3.totals.json<br>TC-029432 → TD-TC-029432.step1.purchase.json, TD-TC-029432.step2.reversal.json<br>TC-029433 → TD-TC-029433.step1.purchase.json, TD-TC-029433.step2.timeout-reversal.json<br>TC-029434 → TD-TC-029434.step1.purchase.json, TD-TC-029434.step2.timeout-reversal.json, TD-TC-029434.step3.timeout-reversal.json<br>TC-029436 → TD-TC-029436.step1.purchase.json, TD-TC-029436.step2.timeout-reversal.json<br>TC-029437 → TD-TC-029437.step1.purchase.json, TD-TC-029437.step2.timeout-reversal.json<br>TC-029438 → TD-TC-029438.step1.purchase.json, TD-TC-029438.step2.timeout-reversal.json, TD-TC-029438.step3.timeout-reversal.json, TD-TC-029438.step4.timeout-reversal.json<br>TC-029439 → TD-TC-029439.step1.purchase.json, TD-TC-029439.step2.reversal.json, TD-TC-029439.step3.totals.json<br>TC-029450 → TD-TC-029450.step1.purchase.json, TD-TC-029450.step2.reversal.json<br>TC-029451 → TD-TC-029451.step1.purchase.json, TD-TC-029451.step2.timeout-reversal.json<br>TC-029452 → TD-TC-029452.step1.purchase.json, TD-TC-029452.step2.timeout-reversal.json, TD-TC-029452.step3.timeout-reversal.json<br>TC-029454 → TD-TC-029454.step1.purchase.json, TD-TC-029454.step2.timeout-reversal.json<br>TC-029455 → TD-TC-029455.step1.purchase.json, TD-TC-029455.step2.timeout-reversal.json<br>TC-029456 → TD-TC-029456.step1.purchase.json, TD-TC-029456.step2.timeout-reversal.json, TD-TC-029456.step3.timeout-reversal.json, TD-TC-029456.step4.timeout-reversal.json<br>TC-029457 → TD-TC-029457.step1.purchase.json, TD-TC-029457.step2.reversal.json, TD-TC-029457.step3.totals.json<br>TC-029461 → TD-TC-029461.step1.auth-only.json, TD-TC-029461.step2.cancellation.json<br>TC-029483 → TD-TC-029483.step1.auth-only.json, TD-TC-029483.step2.cancellation.json<br>TC-029485 → TD-TC-029485.step1.auth-only.json, TD-TC-029485.step2.completion.json, TD-TC-029485.step3.reversal.json<br>TC-029486 → TD-TC-029486.step1.auth-only.json, TD-TC-029486.step2.completion.json, TD-TC-029486.step3.timeout-reversal.json<br>TC-029489 → TD-TC-029489.step1.auth-only.json, TD-TC-029489.step2.cancellation.json, TD-TC-029489.step3.cancellation.json<br>TC-029490 → TD-TC-029490.step1.auth-only.json, TD-TC-029490.step2.cancellation.json, TD-TC-029490.step3.totals.json<br>TC-029501 → TD-TC-029501.json<br>TC-029522 → TD-TC-029522.step1.auth-only.json, TD-TC-029522.step2.cancellation.json<br>TC-029524 → TD-TC-029524.step1.auth-only.json, TD-TC-029524.step2.completion.json, TD-TC-029524.step3.reversal.json<br>TC-029525 → TD-TC-029525.step1.auth-only.json, TD-TC-029525.step2.completion.json, TD-TC-029525.step3.timeout-reversal.json<br>TC-029528 → TD-TC-029528.step1.auth-only.json, TD-TC-029528.step2.cancellation.json, TD-TC-029528.step3.cancellation.json<br>TC-029529 → TD-TC-029529.step1.auth-only.json, TD-TC-029529.step2.cancellation.json, TD-TC-029529.step3.totals.json<br>TC-029557 → TD-TC-029557.step1.auth-only.json, TD-TC-029557.step2.cancellation.json<br>TC-029559 → TD-TC-029559.step1.auth-only.json, TD-TC-029559.step2.completion.json, TD-TC-029559.step3.reversal.json<br>TC-029560 → TD-TC-029560.step1.auth-only.json, TD-TC-029560.step2.completion.json, TD-TC-029560.step3.timeout-reversal.json<br>TC-029563 → TD-TC-029563.step1.auth-only.json, TD-TC-029563.step2.cancellation.json, TD-TC-029563.step3.cancellation.json<br>TC-029564 → TD-TC-029564.step1.auth-only.json, TD-TC-029564.step2.cancellation.json, TD-TC-029564.step3.totals.json<br>TC-029592 → TD-TC-029592.step1.auth-only.json, TD-TC-029592.step2.cancellation.json<br>TC-029594 → TD-TC-029594.step1.auth-only.json, TD-TC-029594.step2.completion.json, TD-TC-029594.step3.reversal.json<br>TC-029595 → TD-TC-029595.step1.auth-only.json, TD-TC-029595.step2.completion.json, TD-TC-029595.step3.timeout-reversal.json<br>TC-029598 → TD-TC-029598.step1.auth-only.json, TD-TC-029598.step2.cancellation.json, TD-TC-029598.step3.cancellation.json<br>TC-029599 → TD-TC-029599.step1.auth-only.json, TD-TC-029599.step2.cancellation.json, TD-TC-029599.step3.totals.json<br>TC-029607 → TD-TC-029607.step1.return.json, TD-TC-029607.step2.void-return.json<br>TC-029608 → TD-TC-029608.json<br>TC-029609 → TD-TC-029609.step1.return.json, TD-TC-029609.step2.void-return.json<br>TC-029610 → TD-TC-029610.step1.return.json, TD-TC-029610.step2.void-return.json<br>TC-029611 → TD-TC-029611.step1.return.json, TD-TC-029611.step2.void-return.json<br>TC-029612 → TD-TC-029612.step1.return.json, TD-TC-029612.step2.void-return.json, TD-TC-029612.step3.void-return.json<br>TC-029613 → TD-TC-029613.step1.return.json, TD-TC-029613.step2.void-return.json, TD-TC-029613.step3.totals.json<br>TC-029614 → TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json<br>TC-029617 → TD-TC-029617.json<br>TC-029618 → TD-TC-029618.step1.return.json, TD-TC-029618.step2.void-return.json<br>TC-029619 → TD-TC-029619.step1.return.json, TD-TC-029619.step2.void-return.json<br>TC-029620 → TD-TC-029620.step1.return.json, TD-TC-029620.step2.void-return.json<br>TC-029621 → TD-TC-029621.step1.return.json, TD-TC-029621.step2.void-return.json, TD-TC-029621.step3.void-return.json<br>TC-029622 → TD-TC-029622.step1.return.json, TD-TC-029622.step2.void-return.json, TD-TC-029622.step3.totals.json<br>TC-029623 → TD-TC-029623.step1.return.json, TD-TC-029623.step2.totals.json<br>TC-029626 → TD-TC-029626.json<br>TC-029627 → TD-TC-029627.step1.return.json, TD-TC-029627.step2.void-return.json<br>TC-029628 → TD-TC-029628.step1.return.json, TD-TC-029628.step2.void-return.json<br>TC-029629 → TD-TC-029629.step1.return.json, TD-TC-029629.step2.void-return.json<br>TC-029630 → TD-TC-029630.step1.return.json, TD-TC-029630.step2.void-return.json, TD-TC-029630.step3.void-return.json<br>TC-029631 → TD-TC-029631.step1.return.json, TD-TC-029631.step2.void-return.json, TD-TC-029631.step3.totals.json<br>TC-029632 → TD-TC-029632.step1.return.json, TD-TC-029632.step2.totals.json<br>TC-029635 → TD-TC-029635.json<br>TC-029636 → TD-TC-029636.step1.return.json, TD-TC-029636.step2.void-return.json<br>TC-029637 → TD-TC-029637.step1.return.json, TD-TC-029637.step2.void-return.json<br>TC-029638 → TD-TC-029638.step1.return.json, TD-TC-029638.step2.void-return.json<br>TC-029639 → TD-TC-029639.step1.return.json, TD-TC-029639.step2.void-return.json, TD-TC-029639.step3.void-return.json<br>TC-029640 → TD-TC-029640.step1.return.json, TD-TC-029640.step2.void-return.json, TD-TC-029640.step3.totals.json<br>TC-029641 → TD-TC-029641.step1.return.json, TD-TC-029641.step2.totals.json<br>TC-029644 → TD-TC-029644.json<br>TC-029645 → TD-TC-029645.step1.balance-inquiry.json, TD-TC-029645.step2.totals.json<br>TC-029648 → TD-TC-029648.json<br>TC-029649 → TD-TC-029649.step1.balance-inquiry.json, TD-TC-029649.step2.totals.json<br>TC-029652 → TD-TC-029652.json<br>TC-029653 → TD-TC-029653.step1.balance-inquiry.json, TD-TC-029653.step2.totals.json<br>TC-029656 → TD-TC-029656.json<br>TC-029657 → TD-TC-029657.step1.balance-inquiry.json, TD-TC-029657.step2.totals.json<br>TC-029669 → TD-TC-029669.step1.purchase.json, TD-TC-029669.step2.reversal.json, TD-TC-029669.step3.reversal.json<br>TC-029671 → TD-TC-029671.step1.purchase.json, TD-TC-029671.step2.reversal.json, TD-TC-029671.step3.reversal.json<br>TC-029673 → TD-TC-029673.step1.purchase.json, TD-TC-029673.step2.reversal.json, TD-TC-029673.step3.reversal.json<br>TC-029675 → TD-TC-029675.step1.purchase.json, TD-TC-029675.step2.reversal.json, TD-TC-029675.step3.reversal.json<br>TC-029684 → TD-TC-029684.json<br>TC-029685 → TD-TC-029685.json<br>TC-029686 → TD-TC-029686.json<br>TC-029687 → TD-TC-029687.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-029388.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029396** (BR42_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-029396.step1.purchase.json`, `TD-TC-029396.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-029396.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562681738018924`**<br>• **Card Discretionary Block Data** = **`31101019549332158910`**<br>• **Encrypted PIN Block Data** = **`9A01A0AC70393F9EAEF92A606ACD8EA72ABF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293961`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-029396.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5562681738018924`**<br>• **Card Discretionary Block Data** = **`3110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`293961`**<br>• **Approval Number** = **`I0DL5U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-029463 → TD-TC-029463.json<br>TC-029471 → TD-TC-029471.json<br>TC-029481 → TD-TC-029481.json<br>TC-029502 → TD-TC-029502.json<br>TC-029510 → TD-TC-029510.json<br>TC-029520 → TD-TC-029520.json<br>TC-029537 → TD-TC-029537.json<br>TC-029545 → TD-TC-029545.json<br>TC-029555 → TD-TC-029555.json<br>TC-029572 → TD-TC-029572.json<br>TC-029580 → TD-TC-029580.json<br>TC-029590 → TD-TC-029590.json<br>TC-029694 → TD-TC-029694.json<br>TC-029695 → TD-TC-029695.json<br>TC-029696 → TD-TC-029696.json<br>TC-029698 → TD-TC-029698.json<br>TC-029700 → TD-TC-029700.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029463** (BR42_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-029463.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5560850280557462`**<br>• **Card Discretionary Block Data** = **`27071014156636637310`**<br>• **Encrypted PIN Block Data** = **`1B23A1D3D4295238CB3461F306C46046F7BB`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`294631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-029388`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-029388 expected_response; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `d2688bbc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2; value null` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-029388 expected_response; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-029491`<br>Step `3`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened TD-TC-029491 step 3; whether the AO bucket is still sent after the authorization is completed is not decided by a rule - S-xx precedent NEEDS_SME.<br><br>**Action:** BUYPASS to confirm AO bucket after completion<br><br>**Recorded review:** `5e84572f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029491** (BR42_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-029491.step1.auth-only.json`, `TD-TC-029491.step2.completion.json`, `TD-TC-029491.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Label buckets`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket, no AO bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-029491 step 3; whether the AO bucket is still sent after the authorization is completed is not decided by a rule - S-xx precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm AO bucket after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-029614`<br>Step `2`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened TD-TC-029614 steps 1-2 and sidecar (declares the totals as awaited because a negative amount's representation is not stated); ATL105 defines no sign - S-xx precedent NEEDS_SME.<br><br>**Action:** sign of negative net not defined<br><br>**Recorded review:** `83d08f2a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029614** (BR42_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-029614.step1.return.json`, `TD-TC-029614.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → totals after Merchandise Return`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-029614 steps 1-2 and sidecar (declares the totals as awaited because a negative amount's representation is not stated); ATL105 defines no sign - S-xx precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** sign of negative net not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-029394 → TD-TC-029394.step1.purchase.json, TD-TC-029394.step2.timeout-reversal.json<br>TC-029409 → TD-TC-029409.step1.purchase.json, TD-TC-029409.step2.reversal.json<br>TC-029412 → TD-TC-029412.step1.purchase.json, TD-TC-029412.step2.timeout-reversal.json<br>TC-029427 → TD-TC-029427.step1.purchase.json, TD-TC-029427.step2.reversal.json<br>TC-029430 → TD-TC-029430.step1.purchase.json, TD-TC-029430.step2.timeout-reversal.json<br>TC-029445 → TD-TC-029445.step1.purchase.json, TD-TC-029445.step2.reversal.json<br>TC-029448 → TD-TC-029448.step1.purchase.json, TD-TC-029448.step2.timeout-reversal.json<br>TC-029478 → TD-TC-029478.step1.auth-only.json, TD-TC-029478.step2.cancellation.json<br>TC-029480 → TD-TC-029480.step1.auth-only.json, TD-TC-029480.step2.completion.json<br>TC-029517 → TD-TC-029517.step1.auth-only.json, TD-TC-029517.step2.cancellation.json<br>TC-029519 → TD-TC-029519.step1.auth-only.json, TD-TC-029519.step2.completion.json<br>TC-029552 → TD-TC-029552.step1.auth-only.json, TD-TC-029552.step2.cancellation.json<br>TC-029554 → TD-TC-029554.step1.auth-only.json, TD-TC-029554.step2.completion.json<br>TC-029587 → TD-TC-029587.step1.auth-only.json, TD-TC-029587.step2.cancellation.json<br>TC-029589 → TD-TC-029589.step1.auth-only.json, TD-TC-029589.step2.completion.json<br>TC-029610 → TD-TC-029610.step1.return.json, TD-TC-029610.step2.void-return.json<br>TC-029619 → TD-TC-029619.step1.return.json, TD-TC-029619.step2.void-return.json<br>TC-029628 → TD-TC-029628.step1.return.json, TD-TC-029628.step2.void-return.json<br>TC-029637 → TD-TC-029637.step1.return.json, TD-TC-029637.step2.void-return.json<br>TC-029696 → TD-TC-029696.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029394** (BR42_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029394.step1.purchase.json`, `TD-TC-029394.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-029394.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-029390`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-029390.step1; Card Type 011 is 'Debit checking' in Appendix E 2b (compendium p.274) and Bank of America PayPoint Debit is authorizer 41, type Debit (p.270), so expecting 020 Credit is a false positive; the only broken rule is the targeted Sequence Number.<br><br>**Conclusion:** Card Type for a debit card<br><br>**Recorded review:** `538115d9`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029390** (BR42_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-029390.step1.purchase.json`, `TD-TC-029390.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 (step 1)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-029390.step1; Card Type 011 is 'Debit checking' in Appendix E 2b (compendium p.274) and Bank of America PayPoint Debit is authorizer 41, type Debit (p.270), so expecting 020 Credit is a false positive; the only broken rule is the targeted Sequence Number.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type for a debit card

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-029500`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-029500; the validator relies on the credit list (10.1.2), but ATL105 2026-3 PDF p.95 (10.2.2) lists the debit-supported POS transactions and Mail/Phone Reversal is not among them, so the premise has an ATL105 basis (Chapter 10, G-09).<br><br>**Conclusion:** negative premise grounded in ATL105<br><br>**Recorded review:** `824d7146`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029500** (BR42_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) → declined<br>**File:** `TD-TC-029500.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C011) on a debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-029500; the validator relies on the credit list (10.1.2), but ATL105 2026-3 PDF p.95 (10.2.2) lists the debit-supported POS transactions and Mail/Phone Reversal is not among them, so the premise has an ATL105 basis (Chapter 10, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** negative premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-029388`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-029388.step1; 011 = Debit checking in Appendix E 2b (compendium p.274), matching authorizer 41 Bank of America PayPoint Debit (type Debit, p.270); the 'not 020 Credit' finding is a false positive.<br><br>**Conclusion:** Card Type for a debit card<br><br>**Recorded review:** `965de515`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029388** (BR42_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-029388.step1.purchase.json`, `TD-TC-029388.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0011 (step 1)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-029388.step1; 011 = Debit checking in Appendix E 2b (compendium p.274), matching authorizer 41 Bank of America PayPoint Debit (type Debit, p.270); the 'not 020 Credit' finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type for a debit card

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-029391`<br>Step `2`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-029391 step 2; the different terminal is a generated environment value, which the part D ba_dev_filter decision for C-07 records as not a test data defect (G-14).<br><br>**Conclusion:** terminal set up by BUYPASS for execution<br><br>**Recorded review:** `034379bb`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_paypoint_debit/Bank_of_America_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-029391** (BR42_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-029391.step1.purchase.json`, `TD-TC-029391.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-029391 step 2; the different terminal is a generated environment value, which the part D ba_dev_filter decision for C-07 records as not a test data defect (G-14).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** terminal set up by BUYPASS for execution

</td>
</tr>
</tbody>
</table>
