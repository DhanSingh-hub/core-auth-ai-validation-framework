# Run Set 30-11-2026: Defect Sheet (Jeanie Direct Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/jeanie_direct_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-7a8242adef`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `jeanie_direct_debit:main:20261201-154322-5567e7` (status `finalized`)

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

**Main:** [Jeanie_Direct_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md>) · easy-read: [Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md>)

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

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `jeanie_direct_debit@20261201-154322-5567e7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-051487 → TD-TC-051487.step1.auth-only.json, TD-TC-051487.step2.completion.json, TD-TC-051487.step3.totals.json<br>TC-051488 → TD-TC-051488.step1.auth-only.json, TD-TC-051488.step2.totals.json<br>TC-051526 → TD-TC-051526.step1.auth-only.json, TD-TC-051526.step2.completion.json, TD-TC-051526.step3.totals.json<br>TC-051527 → TD-TC-051527.step1.auth-only.json, TD-TC-051527.step2.totals.json<br>TC-051561 → TD-TC-051561.step1.auth-only.json, TD-TC-051561.step2.completion.json, TD-TC-051561.step3.totals.json<br>TC-051562 → TD-TC-051562.step1.auth-only.json, TD-TC-051562.step2.totals.json<br>TC-051596 → TD-TC-051596.step1.auth-only.json, TD-TC-051596.step2.completion.json, TD-TC-051596.step3.totals.json<br>TC-051597 → TD-TC-051597.step1.auth-only.json, TD-TC-051597.step2.totals.json<br>TC-051609 → TD-TC-051609.step1.return.json, TD-TC-051609.step2.void-return.json, TD-TC-051609.step3.totals.json<br>TC-051618 → TD-TC-051618.step1.return.json, TD-TC-051618.step2.void-return.json, TD-TC-051618.step3.totals.json<br>TC-051627 → TD-TC-051627.step1.return.json, TD-TC-051627.step2.void-return.json, TD-TC-051627.step3.totals.json<br>TC-051636 → TD-TC-051636.step1.return.json, TD-TC-051636.step2.void-return.json, TD-TC-051636.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051487** (BR97_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-051487.step1.auth-only.json`, `TD-TC-051487.step2.completion.json`, `TD-TC-051487.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051487.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5569653376387211`**<br>• **Card Discretionary Block Data** = **`31091015949469187710`**<br>• **Encrypted PIN Block Data** = **`309F9BB84C21DEA3C1ABE37AB828F756329A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`514871`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051487.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5569653376387211`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`514871`**<br>• **Approval Number** = **`FSQ44B`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-051487.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4FP7RJBW`**<br>• **Software Version** = **`AQIKNANF`**<br>• **Firmware Version** = **`D0VFGLRC`**<br>• **Sequence Number** = **`514872`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** DB count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Check by hand:** step 3, [TD-TC-051487.step3.totals.json line 5](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data/TD-TC-051487.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-051387 → TD-TC-051387.step1.purchase.json, TD-TC-051387.step2.reversal.json<br>TC-051388 → TD-TC-051388.step1.purchase.json, TD-TC-051388.step2.timeout-reversal.json<br>TC-051389 → TD-TC-051389.step1.purchase.json, TD-TC-051389.step2.timeout-reversal.json<br>TC-051390 → TD-TC-051390.step1.purchase.json, TD-TC-051390.step2.timeout-reversal.json<br>TC-051394 → TD-TC-051394.step1.purchase.json, TD-TC-051394.step2.timeout-reversal.json, TD-TC-051394.step3.timeout-reversal.json<br>TC-051395 → TD-TC-051395.step1.purchase.json, TD-TC-051395.step2.timeout-reversal.json<br>TC-051404 → TD-TC-051404.step1.purchase.json, TD-TC-051404.step2.reversal.json<br>TC-051405 → TD-TC-051405.step1.purchase.json, TD-TC-051405.step2.reversal.json<br>TC-051406 → TD-TC-051406.step1.purchase.json, TD-TC-051406.step2.timeout-reversal.json<br>TC-051407 → TD-TC-051407.step1.purchase.json, TD-TC-051407.step2.timeout-reversal.json<br>TC-051408 → TD-TC-051408.step1.purchase.json, TD-TC-051408.step2.timeout-reversal.json<br>TC-051412 → TD-TC-051412.step1.purchase.json, TD-TC-051412.step2.timeout-reversal.json, TD-TC-051412.step3.timeout-reversal.json<br>TC-051413 → TD-TC-051413.step1.purchase.json, TD-TC-051413.step2.timeout-reversal.json<br>TC-051422 → TD-TC-051422.step1.purchase.json, TD-TC-051422.step2.reversal.json<br>TC-051423 → TD-TC-051423.step1.purchase.json, TD-TC-051423.step2.reversal.json<br>TC-051424 → TD-TC-051424.step1.purchase.json, TD-TC-051424.step2.timeout-reversal.json<br>TC-051425 → TD-TC-051425.step1.purchase.json, TD-TC-051425.step2.timeout-reversal.json<br>TC-051426 → TD-TC-051426.step1.purchase.json, TD-TC-051426.step2.timeout-reversal.json<br>TC-051430 → TD-TC-051430.step1.purchase.json, TD-TC-051430.step2.timeout-reversal.json, TD-TC-051430.step3.timeout-reversal.json<br>TC-051431 → TD-TC-051431.step1.purchase.json, TD-TC-051431.step2.timeout-reversal.json<br>TC-051440 → TD-TC-051440.step1.purchase.json, TD-TC-051440.step2.reversal.json<br>TC-051441 → TD-TC-051441.step1.purchase.json, TD-TC-051441.step2.reversal.json<br>TC-051442 → TD-TC-051442.step1.purchase.json, TD-TC-051442.step2.timeout-reversal.json<br>TC-051443 → TD-TC-051443.step1.purchase.json, TD-TC-051443.step2.timeout-reversal.json<br>TC-051444 → TD-TC-051444.step1.purchase.json, TD-TC-051444.step2.timeout-reversal.json<br>TC-051448 → TD-TC-051448.step1.purchase.json, TD-TC-051448.step2.timeout-reversal.json, TD-TC-051448.step3.timeout-reversal.json<br>TC-051449 → TD-TC-051449.step1.purchase.json, TD-TC-051449.step2.timeout-reversal.json<br>TC-051473 → TD-TC-051473.step1.auth-only.json, TD-TC-051473.step2.cancellation.json<br>TC-051474 → TD-TC-051474.step1.auth-only.json, TD-TC-051474.step2.cancellation.json<br>TC-051475 → TD-TC-051475.step1.auth-only.json, TD-TC-051475.step2.completion.json<br>TC-051476 → TD-TC-051476.step1.auth-only.json, TD-TC-051476.step2.completion.json<br>TC-051485 → TD-TC-051485.step1.auth-only.json, TD-TC-051485.step2.cancellation.json, TD-TC-051485.step3.cancellation.json<br>TC-051489 → TD-TC-051489.step1.auth-only.json, TD-TC-051489.step2.completion.json<br>TC-051496 → TD-TC-051496.json<br>TC-051512 → TD-TC-051512.step1.auth-only.json, TD-TC-051512.step2.cancellation.json<br>TC-051513 → TD-TC-051513.step1.auth-only.json, TD-TC-051513.step2.cancellation.json<br>TC-051514 → TD-TC-051514.step1.auth-only.json, TD-TC-051514.step2.completion.json<br>TC-051515 → TD-TC-051515.step1.auth-only.json, TD-TC-051515.step2.completion.json<br>TC-051524 → TD-TC-051524.step1.auth-only.json, TD-TC-051524.step2.cancellation.json, TD-TC-051524.step3.cancellation.json<br>TC-051528 → TD-TC-051528.step1.auth-only.json, TD-TC-051528.step2.completion.json<br>TC-051547 → TD-TC-051547.step1.auth-only.json, TD-TC-051547.step2.cancellation.json<br>TC-051548 → TD-TC-051548.step1.auth-only.json, TD-TC-051548.step2.cancellation.json<br>TC-051549 → TD-TC-051549.step1.auth-only.json, TD-TC-051549.step2.completion.json<br>TC-051550 → TD-TC-051550.step1.auth-only.json, TD-TC-051550.step2.completion.json<br>TC-051559 → TD-TC-051559.step1.auth-only.json, TD-TC-051559.step2.cancellation.json, TD-TC-051559.step3.cancellation.json<br>TC-051563 → TD-TC-051563.step1.auth-only.json, TD-TC-051563.step2.completion.json<br>TC-051582 → TD-TC-051582.step1.auth-only.json, TD-TC-051582.step2.cancellation.json<br>TC-051583 → TD-TC-051583.step1.auth-only.json, TD-TC-051583.step2.cancellation.json<br>TC-051584 → TD-TC-051584.step1.auth-only.json, TD-TC-051584.step2.completion.json<br>TC-051585 → TD-TC-051585.step1.auth-only.json, TD-TC-051585.step2.completion.json<br>TC-051594 → TD-TC-051594.step1.auth-only.json, TD-TC-051594.step2.cancellation.json, TD-TC-051594.step3.cancellation.json<br>TC-051598 → TD-TC-051598.step1.auth-only.json, TD-TC-051598.step2.completion.json<br>TC-051605 → TD-TC-051605.step1.return.json, TD-TC-051605.step2.void-return.json<br>TC-051606 → TD-TC-051606.step1.return.json, TD-TC-051606.step2.void-return.json<br>TC-051608 → TD-TC-051608.step1.return.json, TD-TC-051608.step2.void-return.json, TD-TC-051608.step3.void-return.json<br>TC-051614 → TD-TC-051614.step1.return.json, TD-TC-051614.step2.void-return.json<br>TC-051615 → TD-TC-051615.step1.return.json, TD-TC-051615.step2.void-return.json<br>TC-051617 → TD-TC-051617.step1.return.json, TD-TC-051617.step2.void-return.json, TD-TC-051617.step3.void-return.json<br>TC-051623 → TD-TC-051623.step1.return.json, TD-TC-051623.step2.void-return.json<br>TC-051624 → TD-TC-051624.step1.return.json, TD-TC-051624.step2.void-return.json<br>TC-051626 → TD-TC-051626.step1.return.json, TD-TC-051626.step2.void-return.json, TD-TC-051626.step3.void-return.json<br>TC-051632 → TD-TC-051632.step1.return.json, TD-TC-051632.step2.void-return.json<br>TC-051633 → TD-TC-051633.step1.return.json, TD-TC-051633.step2.void-return.json<br>TC-051635 → TD-TC-051635.step1.return.json, TD-TC-051635.step2.void-return.json, TD-TC-051635.step3.void-return.json<br>TC-051665 → TD-TC-051665.step1.purchase.json, TD-TC-051665.step2.reversal.json, TD-TC-051665.step3.reversal.json<br>TC-051667 → TD-TC-051667.step1.purchase.json, TD-TC-051667.step2.reversal.json, TD-TC-051667.step3.reversal.json<br>TC-051669 → TD-TC-051669.step1.purchase.json, TD-TC-051669.step2.reversal.json, TD-TC-051669.step3.reversal.json<br>TC-051671 → TD-TC-051671.step1.purchase.json, TD-TC-051671.step2.reversal.json, TD-TC-051671.step3.reversal.json<br>TC-051690 → TD-TC-051690.json<br>TC-051691 → TD-TC-051691.json<br>TC-051692 → TD-TC-051692.json<br>TC-051694 → TD-TC-051694.json<br>TC-051696 → TD-TC-051696.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-051386.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051387** (BR97_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051387.step1.purchase.json`, `TD-TC-051387.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051387.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5533338259081825`**<br>• **Card Discretionary Block Data** = **`31021015033683338510`**<br>• **Encrypted PIN Block Data** = **`C6D09EFAECE4C3AC93A2CA140E540DA8056A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513871`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051387.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5533338259081825`**<br>• **Card Discretionary Block Data** = **`3102`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513871`**<br>• **Approval Number** = **`S3DDKE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051387.step1.purchase.json line 10](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data/TD-TC-051387.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-051691 → TD-TC-051691.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051691** (BR97_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-051691.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5560886479098009`**<br>• **Card Discretionary Block Data** = **`28041011655910503710`**<br>• **Encrypted PIN Block Data** = **`ABC94E6CE7C4179832695566D80B4D670B2A`**<br>• **Sequence Number** = **`516911`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-051691.json line 27](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data/TD-TC-051691.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-051385 → TD-TC-051385.json<br>TC-051391 → TD-TC-051391.json<br>TC-051392 → TD-TC-051392.step1.purchase.json, TD-TC-051392.step2.reversal.json<br>TC-051393 → TD-TC-051393.step1.purchase.json, TD-TC-051393.step2.timeout-reversal.json<br>TC-051396 → TD-TC-051396.step1.purchase.json, TD-TC-051396.step2.timeout-reversal.json<br>TC-051397 → TD-TC-051397.step1.purchase.json, TD-TC-051397.step2.timeout-reversal.json<br>TC-051398 → TD-TC-051398.step1.purchase.json, TD-TC-051398.step2.timeout-reversal.json, TD-TC-051398.step3.timeout-reversal.json, TD-TC-051398.step4.timeout-reversal.json<br>TC-051399 → TD-TC-051399.step1.purchase.json, TD-TC-051399.step2.reversal.json, TD-TC-051399.step3.totals.json<br>TC-051400 → TD-TC-051400.step1.purchase.json, TD-TC-051400.step2.totals.json<br>TC-051403 → TD-TC-051403.json<br>TC-051409 → TD-TC-051409.json<br>TC-051410 → TD-TC-051410.step1.purchase.json, TD-TC-051410.step2.reversal.json<br>TC-051411 → TD-TC-051411.step1.purchase.json, TD-TC-051411.step2.timeout-reversal.json<br>TC-051414 → TD-TC-051414.step1.purchase.json, TD-TC-051414.step2.timeout-reversal.json<br>TC-051415 → TD-TC-051415.step1.purchase.json, TD-TC-051415.step2.timeout-reversal.json<br>TC-051416 → TD-TC-051416.step1.purchase.json, TD-TC-051416.step2.timeout-reversal.json, TD-TC-051416.step3.timeout-reversal.json, TD-TC-051416.step4.timeout-reversal.json<br>TC-051417 → TD-TC-051417.step1.purchase.json, TD-TC-051417.step2.reversal.json, TD-TC-051417.step3.totals.json<br>TC-051418 → TD-TC-051418.step1.purchase.json, TD-TC-051418.step2.totals.json<br>TC-051421 → TD-TC-051421.json<br>TC-051427 → TD-TC-051427.json<br>TC-051428 → TD-TC-051428.step1.purchase.json, TD-TC-051428.step2.reversal.json<br>TC-051429 → TD-TC-051429.step1.purchase.json, TD-TC-051429.step2.timeout-reversal.json<br>TC-051432 → TD-TC-051432.step1.purchase.json, TD-TC-051432.step2.timeout-reversal.json<br>TC-051433 → TD-TC-051433.step1.purchase.json, TD-TC-051433.step2.timeout-reversal.json<br>TC-051434 → TD-TC-051434.step1.purchase.json, TD-TC-051434.step2.timeout-reversal.json, TD-TC-051434.step3.timeout-reversal.json, TD-TC-051434.step4.timeout-reversal.json<br>TC-051435 → TD-TC-051435.step1.purchase.json, TD-TC-051435.step2.reversal.json, TD-TC-051435.step3.totals.json<br>TC-051436 → TD-TC-051436.step1.purchase.json, TD-TC-051436.step2.totals.json<br>TC-051439 → TD-TC-051439.json<br>TC-051445 → TD-TC-051445.json<br>TC-051446 → TD-TC-051446.step1.purchase.json, TD-TC-051446.step2.reversal.json<br>TC-051447 → TD-TC-051447.step1.purchase.json, TD-TC-051447.step2.timeout-reversal.json<br>TC-051450 → TD-TC-051450.step1.purchase.json, TD-TC-051450.step2.timeout-reversal.json<br>TC-051451 → TD-TC-051451.step1.purchase.json, TD-TC-051451.step2.timeout-reversal.json<br>TC-051452 → TD-TC-051452.step1.purchase.json, TD-TC-051452.step2.timeout-reversal.json, TD-TC-051452.step3.timeout-reversal.json, TD-TC-051452.step4.timeout-reversal.json<br>TC-051453 → TD-TC-051453.step1.purchase.json, TD-TC-051453.step2.reversal.json, TD-TC-051453.step3.totals.json<br>TC-051454 → TD-TC-051454.step1.purchase.json, TD-TC-051454.step2.totals.json<br>TC-051457 → TD-TC-051457.step1.auth-only.json, TD-TC-051457.step2.cancellation.json<br>TC-051458 → TD-TC-051458.step1.auth-only.json, TD-TC-051458.step2.completion.json<br>TC-051459 → TD-TC-051459.json<br>TC-051461 → TD-TC-051461.json<br>TC-051462 → TD-TC-051462.json<br>TC-051463 → TD-TC-051463.json<br>TC-051464 → TD-TC-051464.json<br>TC-051465 → TD-TC-051465.json<br>TC-051467 → TD-TC-051467.json<br>TC-051468 → TD-TC-051468.json<br>TC-051469 → TD-TC-051469.json<br>TC-051470 → TD-TC-051470.json<br>TC-051477 → TD-TC-051477.json<br>TC-051479 → TD-TC-051479.step1.auth-only.json, TD-TC-051479.step2.cancellation.json<br>TC-051480 → TD-TC-051480.step1.auth-only.json, TD-TC-051480.step2.completion.json<br>TC-051481 → TD-TC-051481.step1.auth-only.json, TD-TC-051481.step2.completion.json, TD-TC-051481.step3.reversal.json<br>TC-051482 → TD-TC-051482.step1.auth-only.json, TD-TC-051482.step2.completion.json, TD-TC-051482.step3.timeout-reversal.json<br>TC-051483 → TD-TC-051483.step1.auth-only.json, TD-TC-051483.step2.completion.json<br>TC-051484 → TD-TC-051484.step1.auth-only.json, TD-TC-051484.step2.completion.json<br>TC-051486 → TD-TC-051486.step1.auth-only.json, TD-TC-051486.step2.cancellation.json, TD-TC-051486.step3.totals.json<br>TC-051487 → TD-TC-051487.step1.auth-only.json, TD-TC-051487.step2.completion.json, TD-TC-051487.step3.totals.json<br>TC-051488 → TD-TC-051488.step1.auth-only.json, TD-TC-051488.step2.totals.json<br>TC-051490 → TD-TC-051490.json<br>TC-051491 → TD-TC-051491.json<br>TC-051494 → TD-TC-051494.json<br>TC-051495 → TD-TC-051495.json<br>TC-051497 → TD-TC-051497.json<br>TC-051498 → TD-TC-051498.json<br>TC-051500 → TD-TC-051500.json<br>TC-051501 → TD-TC-051501.json<br>TC-051502 → TD-TC-051502.json<br>TC-051503 → TD-TC-051503.json<br>TC-051504 → TD-TC-051504.json<br>TC-051506 → TD-TC-051506.json<br>TC-051507 → TD-TC-051507.json<br>TC-051508 → TD-TC-051508.json<br>TC-051509 → TD-TC-051509.json<br>TC-051516 → TD-TC-051516.json<br>TC-051518 → TD-TC-051518.step1.auth-only.json, TD-TC-051518.step2.cancellation.json<br>TC-051519 → TD-TC-051519.step1.auth-only.json, TD-TC-051519.step2.completion.json<br>TC-051520 → TD-TC-051520.step1.auth-only.json, TD-TC-051520.step2.completion.json, TD-TC-051520.step3.reversal.json<br>TC-051521 → TD-TC-051521.step1.auth-only.json, TD-TC-051521.step2.completion.json, TD-TC-051521.step3.timeout-reversal.json<br>TC-051522 → TD-TC-051522.step1.auth-only.json, TD-TC-051522.step2.completion.json<br>TC-051523 → TD-TC-051523.step1.auth-only.json, TD-TC-051523.step2.completion.json<br>TC-051525 → TD-TC-051525.step1.auth-only.json, TD-TC-051525.step2.cancellation.json, TD-TC-051525.step3.totals.json<br>TC-051526 → TD-TC-051526.step1.auth-only.json, TD-TC-051526.step2.completion.json, TD-TC-051526.step3.totals.json<br>TC-051527 → TD-TC-051527.step1.auth-only.json, TD-TC-051527.step2.totals.json<br>TC-051529 → TD-TC-051529.json<br>TC-051530 → TD-TC-051530.json<br>TC-051533 → TD-TC-051533.json<br>TC-051535 → TD-TC-051535.json<br>TC-051536 → TD-TC-051536.json<br>TC-051537 → TD-TC-051537.json<br>TC-051538 → TD-TC-051538.json<br>TC-051539 → TD-TC-051539.json<br>TC-051541 → TD-TC-051541.json<br>TC-051542 → TD-TC-051542.json<br>TC-051543 → TD-TC-051543.json<br>TC-051544 → TD-TC-051544.json<br>TC-051551 → TD-TC-051551.json<br>TC-051553 → TD-TC-051553.step1.auth-only.json, TD-TC-051553.step2.cancellation.json<br>TC-051554 → TD-TC-051554.step1.auth-only.json, TD-TC-051554.step2.completion.json<br>TC-051555 → TD-TC-051555.step1.auth-only.json, TD-TC-051555.step2.completion.json, TD-TC-051555.step3.reversal.json<br>TC-051556 → TD-TC-051556.step1.auth-only.json, TD-TC-051556.step2.completion.json, TD-TC-051556.step3.timeout-reversal.json<br>TC-051557 → TD-TC-051557.step1.auth-only.json, TD-TC-051557.step2.completion.json<br>TC-051558 → TD-TC-051558.step1.auth-only.json, TD-TC-051558.step2.completion.json<br>TC-051560 → TD-TC-051560.step1.auth-only.json, TD-TC-051560.step2.cancellation.json, TD-TC-051560.step3.totals.json<br>TC-051561 → TD-TC-051561.step1.auth-only.json, TD-TC-051561.step2.completion.json, TD-TC-051561.step3.totals.json<br>TC-051562 → TD-TC-051562.step1.auth-only.json, TD-TC-051562.step2.totals.json<br>TC-051564 → TD-TC-051564.json<br>TC-051565 → TD-TC-051565.json<br>TC-051568 → TD-TC-051568.json<br>TC-051570 → TD-TC-051570.json<br>TC-051571 → TD-TC-051571.json<br>TC-051572 → TD-TC-051572.json<br>TC-051573 → TD-TC-051573.json<br>TC-051574 → TD-TC-051574.json<br>TC-051576 → TD-TC-051576.json<br>TC-051577 → TD-TC-051577.json<br>TC-051578 → TD-TC-051578.json<br>TC-051579 → TD-TC-051579.json<br>TC-051586 → TD-TC-051586.json<br>TC-051588 → TD-TC-051588.step1.auth-only.json, TD-TC-051588.step2.cancellation.json<br>TC-051589 → TD-TC-051589.step1.auth-only.json, TD-TC-051589.step2.completion.json<br>TC-051590 → TD-TC-051590.step1.auth-only.json, TD-TC-051590.step2.completion.json, TD-TC-051590.step3.reversal.json<br>TC-051591 → TD-TC-051591.step1.auth-only.json, TD-TC-051591.step2.completion.json, TD-TC-051591.step3.timeout-reversal.json<br>TC-051592 → TD-TC-051592.step1.auth-only.json, TD-TC-051592.step2.completion.json<br>TC-051593 → TD-TC-051593.step1.auth-only.json, TD-TC-051593.step2.completion.json<br>TC-051595 → TD-TC-051595.step1.auth-only.json, TD-TC-051595.step2.cancellation.json, TD-TC-051595.step3.totals.json<br>TC-051596 → TD-TC-051596.step1.auth-only.json, TD-TC-051596.step2.completion.json, TD-TC-051596.step3.totals.json<br>TC-051597 → TD-TC-051597.step1.auth-only.json, TD-TC-051597.step2.totals.json<br>TC-051599 → TD-TC-051599.json<br>TC-051600 → TD-TC-051600.json<br>TC-051603 → TD-TC-051603.step1.return.json, TD-TC-051603.step2.void-return.json<br>TC-051604 → TD-TC-051604.json<br>TC-051607 → TD-TC-051607.step1.return.json, TD-TC-051607.step2.void-return.json<br>TC-051609 → TD-TC-051609.step1.return.json, TD-TC-051609.step2.void-return.json, TD-TC-051609.step3.totals.json<br>TC-051610 → TD-TC-051610.step1.return.json, TD-TC-051610.step2.totals.json<br>TC-051613 → TD-TC-051613.json<br>TC-051616 → TD-TC-051616.step1.return.json, TD-TC-051616.step2.void-return.json<br>TC-051618 → TD-TC-051618.step1.return.json, TD-TC-051618.step2.void-return.json, TD-TC-051618.step3.totals.json<br>TC-051619 → TD-TC-051619.step1.return.json, TD-TC-051619.step2.totals.json<br>TC-051622 → TD-TC-051622.json<br>TC-051625 → TD-TC-051625.step1.return.json, TD-TC-051625.step2.void-return.json<br>TC-051627 → TD-TC-051627.step1.return.json, TD-TC-051627.step2.void-return.json, TD-TC-051627.step3.totals.json<br>TC-051628 → TD-TC-051628.step1.return.json, TD-TC-051628.step2.totals.json<br>TC-051631 → TD-TC-051631.json<br>TC-051634 → TD-TC-051634.step1.return.json, TD-TC-051634.step2.void-return.json<br>TC-051636 → TD-TC-051636.step1.return.json, TD-TC-051636.step2.void-return.json, TD-TC-051636.step3.totals.json<br>TC-051637 → TD-TC-051637.step1.return.json, TD-TC-051637.step2.totals.json<br>TC-051640 → TD-TC-051640.json<br>TC-051641 → TD-TC-051641.step1.balance-inquiry.json, TD-TC-051641.step2.totals.json<br>TC-051644 → TD-TC-051644.json<br>TC-051645 → TD-TC-051645.step1.balance-inquiry.json, TD-TC-051645.step2.totals.json<br>TC-051648 → TD-TC-051648.json<br>TC-051649 → TD-TC-051649.step1.balance-inquiry.json, TD-TC-051649.step2.totals.json<br>TC-051652 → TD-TC-051652.json<br>TC-051653 → TD-TC-051653.step1.balance-inquiry.json, TD-TC-051653.step2.totals.json<br>TC-051656 → TD-TC-051656.json<br>TC-051657 → TD-TC-051657.json<br>TC-051658 → TD-TC-051658.json<br>TC-051659 → TD-TC-051659.json<br>TC-051660 → TD-TC-051660.json<br>TC-051661 → TD-TC-051661.json<br>TC-051662 → TD-TC-051662.json<br>TC-051663 → TD-TC-051663.json<br>TC-051664 → TD-TC-051664.json<br>TC-051666 → TD-TC-051666.json<br>TC-051668 → TD-TC-051668.json<br>TC-051670 → TD-TC-051670.json<br>TC-051672 → TD-TC-051672.json<br>TC-051674 → TD-TC-051674.json<br>TC-051676 → TD-TC-051676.json<br>TC-051678 → TD-TC-051678.json<br>TC-051680 → TD-TC-051680.json<br>TC-051681 → TD-TC-051681.json<br>TC-051682 → TD-TC-051682.json<br>TC-051683 → TD-TC-051683.json<br>TC-051684 → TD-TC-051684.json<br>TC-051685 → TD-TC-051685.json<br>TC-051686 → TD-TC-051686.json<br>TC-051687 → TD-TC-051687.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-051384.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051385** (BR97_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-051385.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5561279291184968`**<br>• **Card Discretionary Block Data** = **`30041016638003914810`**<br>• **Encrypted PIN Block Data** = **`CF564B50DB72C22323D48AA72C3510868390`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513851`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051385.json line 10](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data/TD-TC-051385.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-051400 → TD-TC-051400.step1.purchase.json, TD-TC-051400.step2.totals.json<br>TC-051418 → TD-TC-051418.step1.purchase.json, TD-TC-051418.step2.totals.json<br>TC-051436 → TD-TC-051436.step1.purchase.json, TD-TC-051436.step2.totals.json<br>TC-051454 → TD-TC-051454.step1.purchase.json, TD-TC-051454.step2.totals.json<br>TC-051487 → TD-TC-051487.step1.auth-only.json, TD-TC-051487.step2.completion.json, TD-TC-051487.step3.totals.json<br>TC-051488 → TD-TC-051488.step1.auth-only.json, TD-TC-051488.step2.totals.json<br>TC-051526 → TD-TC-051526.step1.auth-only.json, TD-TC-051526.step2.completion.json, TD-TC-051526.step3.totals.json<br>TC-051527 → TD-TC-051527.step1.auth-only.json, TD-TC-051527.step2.totals.json<br>TC-051561 → TD-TC-051561.step1.auth-only.json, TD-TC-051561.step2.completion.json, TD-TC-051561.step3.totals.json<br>TC-051562 → TD-TC-051562.step1.auth-only.json, TD-TC-051562.step2.totals.json<br>TC-051596 → TD-TC-051596.step1.auth-only.json, TD-TC-051596.step2.completion.json, TD-TC-051596.step3.totals.json<br>TC-051597 → TD-TC-051597.step1.auth-only.json, TD-TC-051597.step2.totals.json<br>TC-051609 → TD-TC-051609.step1.return.json, TD-TC-051609.step2.void-return.json, TD-TC-051609.step3.totals.json<br>TC-051610 → TD-TC-051610.step1.return.json, TD-TC-051610.step2.totals.json<br>TC-051618 → TD-TC-051618.step1.return.json, TD-TC-051618.step2.void-return.json, TD-TC-051618.step3.totals.json<br>TC-051619 → TD-TC-051619.step1.return.json, TD-TC-051619.step2.totals.json<br>TC-051627 → TD-TC-051627.step1.return.json, TD-TC-051627.step2.void-return.json, TD-TC-051627.step3.totals.json<br>TC-051628 → TD-TC-051628.step1.return.json, TD-TC-051628.step2.totals.json<br>TC-051636 → TD-TC-051636.step1.return.json, TD-TC-051636.step2.void-return.json, TD-TC-051636.step3.totals.json<br>TC-051637 → TD-TC-051637.step1.return.json, TD-TC-051637.step2.totals.json<br>TC-051641 → TD-TC-051641.step1.balance-inquiry.json, TD-TC-051641.step2.totals.json<br>TC-051645 → TD-TC-051645.step1.balance-inquiry.json, TD-TC-051645.step2.totals.json<br>TC-051649 → TD-TC-051649.step1.balance-inquiry.json, TD-TC-051649.step2.totals.json<br>TC-051653 → TD-TC-051653.step1.balance-inquiry.json, TD-TC-051653.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051400** (BR97_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-051400.step1.purchase.json`, `TD-TC-051400.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051400.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5569318842018994`**<br>• **Card Discretionary Block Data** = **`30091013545935876810`**<br>• **Encrypted PIN Block Data** = **`EA9C34162D1C2ADF3C58BDFDBB9C7830F517`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`514001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051400.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZO8WGX2U`**<br>• **Software Version** = **`TJHCHRHB`**<br>• **Firmware Version** = **`872ZTDB4`**<br>• **Sequence Number** = **`514002`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-051400.step2.totals.json line 20](<../../../../30_11_11_full_run/jeanie_direct_debit/test_data/TD-TC-051400.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-051392 → TD-TC-051392.step1.purchase.json, TD-TC-051392.step2.reversal.json<br>TC-051393 → TD-TC-051393.step1.purchase.json, TD-TC-051393.step2.timeout-reversal.json<br>TC-051394 → TD-TC-051394.step1.purchase.json, TD-TC-051394.step2.timeout-reversal.json, TD-TC-051394.step3.timeout-reversal.json<br>TC-051396 → TD-TC-051396.step1.purchase.json, TD-TC-051396.step2.timeout-reversal.json<br>TC-051397 → TD-TC-051397.step1.purchase.json, TD-TC-051397.step2.timeout-reversal.json<br>TC-051398 → TD-TC-051398.step1.purchase.json, TD-TC-051398.step2.timeout-reversal.json, TD-TC-051398.step3.timeout-reversal.json, TD-TC-051398.step4.timeout-reversal.json<br>TC-051399 → TD-TC-051399.step1.purchase.json, TD-TC-051399.step2.reversal.json, TD-TC-051399.step3.totals.json<br>TC-051410 → TD-TC-051410.step1.purchase.json, TD-TC-051410.step2.reversal.json<br>TC-051411 → TD-TC-051411.step1.purchase.json, TD-TC-051411.step2.timeout-reversal.json<br>TC-051412 → TD-TC-051412.step1.purchase.json, TD-TC-051412.step2.timeout-reversal.json, TD-TC-051412.step3.timeout-reversal.json<br>TC-051414 → TD-TC-051414.step1.purchase.json, TD-TC-051414.step2.timeout-reversal.json<br>TC-051415 → TD-TC-051415.step1.purchase.json, TD-TC-051415.step2.timeout-reversal.json<br>TC-051416 → TD-TC-051416.step1.purchase.json, TD-TC-051416.step2.timeout-reversal.json, TD-TC-051416.step3.timeout-reversal.json, TD-TC-051416.step4.timeout-reversal.json<br>TC-051417 → TD-TC-051417.step1.purchase.json, TD-TC-051417.step2.reversal.json, TD-TC-051417.step3.totals.json<br>TC-051428 → TD-TC-051428.step1.purchase.json, TD-TC-051428.step2.reversal.json<br>TC-051429 → TD-TC-051429.step1.purchase.json, TD-TC-051429.step2.timeout-reversal.json<br>TC-051430 → TD-TC-051430.step1.purchase.json, TD-TC-051430.step2.timeout-reversal.json, TD-TC-051430.step3.timeout-reversal.json<br>TC-051432 → TD-TC-051432.step1.purchase.json, TD-TC-051432.step2.timeout-reversal.json<br>TC-051433 → TD-TC-051433.step1.purchase.json, TD-TC-051433.step2.timeout-reversal.json<br>TC-051434 → TD-TC-051434.step1.purchase.json, TD-TC-051434.step2.timeout-reversal.json, TD-TC-051434.step3.timeout-reversal.json, TD-TC-051434.step4.timeout-reversal.json<br>TC-051435 → TD-TC-051435.step1.purchase.json, TD-TC-051435.step2.reversal.json, TD-TC-051435.step3.totals.json<br>TC-051446 → TD-TC-051446.step1.purchase.json, TD-TC-051446.step2.reversal.json<br>TC-051447 → TD-TC-051447.step1.purchase.json, TD-TC-051447.step2.timeout-reversal.json<br>TC-051448 → TD-TC-051448.step1.purchase.json, TD-TC-051448.step2.timeout-reversal.json, TD-TC-051448.step3.timeout-reversal.json<br>TC-051450 → TD-TC-051450.step1.purchase.json, TD-TC-051450.step2.timeout-reversal.json<br>TC-051451 → TD-TC-051451.step1.purchase.json, TD-TC-051451.step2.timeout-reversal.json<br>TC-051452 → TD-TC-051452.step1.purchase.json, TD-TC-051452.step2.timeout-reversal.json, TD-TC-051452.step3.timeout-reversal.json, TD-TC-051452.step4.timeout-reversal.json<br>TC-051453 → TD-TC-051453.step1.purchase.json, TD-TC-051453.step2.reversal.json, TD-TC-051453.step3.totals.json<br>TC-051457 → TD-TC-051457.step1.auth-only.json, TD-TC-051457.step2.cancellation.json<br>TC-051479 → TD-TC-051479.step1.auth-only.json, TD-TC-051479.step2.cancellation.json<br>TC-051481 → TD-TC-051481.step1.auth-only.json, TD-TC-051481.step2.completion.json, TD-TC-051481.step3.reversal.json<br>TC-051482 → TD-TC-051482.step1.auth-only.json, TD-TC-051482.step2.completion.json, TD-TC-051482.step3.timeout-reversal.json<br>TC-051485 → TD-TC-051485.step1.auth-only.json, TD-TC-051485.step2.cancellation.json, TD-TC-051485.step3.cancellation.json<br>TC-051486 → TD-TC-051486.step1.auth-only.json, TD-TC-051486.step2.cancellation.json, TD-TC-051486.step3.totals.json<br>TC-051497 → TD-TC-051497.json<br>TC-051518 → TD-TC-051518.step1.auth-only.json, TD-TC-051518.step2.cancellation.json<br>TC-051520 → TD-TC-051520.step1.auth-only.json, TD-TC-051520.step2.completion.json, TD-TC-051520.step3.reversal.json<br>TC-051521 → TD-TC-051521.step1.auth-only.json, TD-TC-051521.step2.completion.json, TD-TC-051521.step3.timeout-reversal.json<br>TC-051524 → TD-TC-051524.step1.auth-only.json, TD-TC-051524.step2.cancellation.json, TD-TC-051524.step3.cancellation.json<br>TC-051525 → TD-TC-051525.step1.auth-only.json, TD-TC-051525.step2.cancellation.json, TD-TC-051525.step3.totals.json<br>TC-051553 → TD-TC-051553.step1.auth-only.json, TD-TC-051553.step2.cancellation.json<br>TC-051555 → TD-TC-051555.step1.auth-only.json, TD-TC-051555.step2.completion.json, TD-TC-051555.step3.reversal.json<br>TC-051556 → TD-TC-051556.step1.auth-only.json, TD-TC-051556.step2.completion.json, TD-TC-051556.step3.timeout-reversal.json<br>TC-051559 → TD-TC-051559.step1.auth-only.json, TD-TC-051559.step2.cancellation.json, TD-TC-051559.step3.cancellation.json<br>TC-051560 → TD-TC-051560.step1.auth-only.json, TD-TC-051560.step2.cancellation.json, TD-TC-051560.step3.totals.json<br>TC-051588 → TD-TC-051588.step1.auth-only.json, TD-TC-051588.step2.cancellation.json<br>TC-051590 → TD-TC-051590.step1.auth-only.json, TD-TC-051590.step2.completion.json, TD-TC-051590.step3.reversal.json<br>TC-051591 → TD-TC-051591.step1.auth-only.json, TD-TC-051591.step2.completion.json, TD-TC-051591.step3.timeout-reversal.json<br>TC-051594 → TD-TC-051594.step1.auth-only.json, TD-TC-051594.step2.cancellation.json, TD-TC-051594.step3.cancellation.json<br>TC-051595 → TD-TC-051595.step1.auth-only.json, TD-TC-051595.step2.cancellation.json, TD-TC-051595.step3.totals.json<br>TC-051603 → TD-TC-051603.step1.return.json, TD-TC-051603.step2.void-return.json<br>TC-051604 → TD-TC-051604.json<br>TC-051605 → TD-TC-051605.step1.return.json, TD-TC-051605.step2.void-return.json<br>TC-051606 → TD-TC-051606.step1.return.json, TD-TC-051606.step2.void-return.json<br>TC-051607 → TD-TC-051607.step1.return.json, TD-TC-051607.step2.void-return.json<br>TC-051608 → TD-TC-051608.step1.return.json, TD-TC-051608.step2.void-return.json, TD-TC-051608.step3.void-return.json<br>TC-051609 → TD-TC-051609.step1.return.json, TD-TC-051609.step2.void-return.json, TD-TC-051609.step3.totals.json<br>TC-051610 → TD-TC-051610.step1.return.json, TD-TC-051610.step2.totals.json<br>TC-051613 → TD-TC-051613.json<br>TC-051614 → TD-TC-051614.step1.return.json, TD-TC-051614.step2.void-return.json<br>TC-051615 → TD-TC-051615.step1.return.json, TD-TC-051615.step2.void-return.json<br>TC-051616 → TD-TC-051616.step1.return.json, TD-TC-051616.step2.void-return.json<br>TC-051617 → TD-TC-051617.step1.return.json, TD-TC-051617.step2.void-return.json, TD-TC-051617.step3.void-return.json<br>TC-051618 → TD-TC-051618.step1.return.json, TD-TC-051618.step2.void-return.json, TD-TC-051618.step3.totals.json<br>TC-051619 → TD-TC-051619.step1.return.json, TD-TC-051619.step2.totals.json<br>TC-051622 → TD-TC-051622.json<br>TC-051623 → TD-TC-051623.step1.return.json, TD-TC-051623.step2.void-return.json<br>TC-051624 → TD-TC-051624.step1.return.json, TD-TC-051624.step2.void-return.json<br>TC-051625 → TD-TC-051625.step1.return.json, TD-TC-051625.step2.void-return.json<br>TC-051626 → TD-TC-051626.step1.return.json, TD-TC-051626.step2.void-return.json, TD-TC-051626.step3.void-return.json<br>TC-051627 → TD-TC-051627.step1.return.json, TD-TC-051627.step2.void-return.json, TD-TC-051627.step3.totals.json<br>TC-051628 → TD-TC-051628.step1.return.json, TD-TC-051628.step2.totals.json<br>TC-051631 → TD-TC-051631.json<br>TC-051632 → TD-TC-051632.step1.return.json, TD-TC-051632.step2.void-return.json<br>TC-051633 → TD-TC-051633.step1.return.json, TD-TC-051633.step2.void-return.json<br>TC-051634 → TD-TC-051634.step1.return.json, TD-TC-051634.step2.void-return.json<br>TC-051635 → TD-TC-051635.step1.return.json, TD-TC-051635.step2.void-return.json, TD-TC-051635.step3.void-return.json<br>TC-051636 → TD-TC-051636.step1.return.json, TD-TC-051636.step2.void-return.json, TD-TC-051636.step3.totals.json<br>TC-051637 → TD-TC-051637.step1.return.json, TD-TC-051637.step2.totals.json<br>TC-051640 → TD-TC-051640.json<br>TC-051641 → TD-TC-051641.step1.balance-inquiry.json, TD-TC-051641.step2.totals.json<br>TC-051644 → TD-TC-051644.json<br>TC-051645 → TD-TC-051645.step1.balance-inquiry.json, TD-TC-051645.step2.totals.json<br>TC-051648 → TD-TC-051648.json<br>TC-051649 → TD-TC-051649.step1.balance-inquiry.json, TD-TC-051649.step2.totals.json<br>TC-051652 → TD-TC-051652.json<br>TC-051653 → TD-TC-051653.step1.balance-inquiry.json, TD-TC-051653.step2.totals.json<br>TC-051665 → TD-TC-051665.step1.purchase.json, TD-TC-051665.step2.reversal.json, TD-TC-051665.step3.reversal.json<br>TC-051667 → TD-TC-051667.step1.purchase.json, TD-TC-051667.step2.reversal.json, TD-TC-051667.step3.reversal.json<br>TC-051669 → TD-TC-051669.step1.purchase.json, TD-TC-051669.step2.reversal.json, TD-TC-051669.step3.reversal.json<br>TC-051671 → TD-TC-051671.step1.purchase.json, TD-TC-051671.step2.reversal.json, TD-TC-051671.step3.reversal.json<br>TC-051680 → TD-TC-051680.json<br>TC-051681 → TD-TC-051681.json<br>TC-051682 → TD-TC-051682.json<br>TC-051683 → TD-TC-051683.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051384.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051392** (BR97_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-051392.step1.purchase.json`, `TD-TC-051392.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051392.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5564870803335069`**<br>• **Card Discretionary Block Data** = **`29061012623871924610`**<br>• **Encrypted PIN Block Data** = **`CCDF4271B29CEBA514BA525EE064B6CB6F60`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051392.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5564870803335069`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513921`**<br>• **Approval Number** = **`12E9EN`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/jeanie_direct_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-051459 → TD-TC-051459.json<br>TC-051467 → TD-TC-051467.json<br>TC-051477 → TD-TC-051477.json<br>TC-051498 → TD-TC-051498.json<br>TC-051506 → TD-TC-051506.json<br>TC-051516 → TD-TC-051516.json<br>TC-051533 → TD-TC-051533.json<br>TC-051541 → TD-TC-051541.json<br>TC-051551 → TD-TC-051551.json<br>TC-051568 → TD-TC-051568.json<br>TC-051576 → TD-TC-051576.json<br>TC-051586 → TD-TC-051586.json<br>TC-051690 → TD-TC-051690.json<br>TC-051691 → TD-TC-051691.json<br>TC-051692 → TD-TC-051692.json<br>TC-051694 → TD-TC-051694.json<br>TC-051696 → TD-TC-051696.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051459** (BR97_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-051459.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5564560905603205`**<br>• **Card Discretionary Block Data** = **`29051015861926703210`**<br>• **Encrypted PIN Block Data** = **`0B240D92CCEAD2DCAC2792FF3614F4D351AC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`514591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/jeanie_direct_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-051384`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened the test case record of TC-051384: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** one BUYPASS-confirmed Response Code<br><br>**Recorded review:** `97179f56`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051384** (BR97_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-051384.step1.purchase.json`, `TD-TC-051384.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable_values 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened the test case record of TC-051384: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** one BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-051487`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened the three legs of TC-051487: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** BUYPASS to confirm AO bucket treatment after the completion<br><br>**Recorded review:** `6ab37f9c`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051487** (BR97_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-051487.step1.auth-only.json`, `TD-TC-051487.step2.completion.json`, `TD-TC-051487.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only the DB bucket (count 00001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the three legs of TC-051487: the totals send only a DB bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-051610`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened both legs of TC-051610: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `c123f1e4`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051610** (BR97_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-051610.step1.return.json`, `TD-TC-051610.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `DB count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened both legs of TC-051610: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-051390 → TD-TC-051390.step1.purchase.json, TD-TC-051390.step2.timeout-reversal.json<br>TC-051405 → TD-TC-051405.step1.purchase.json, TD-TC-051405.step2.reversal.json<br>TC-051408 → TD-TC-051408.step1.purchase.json, TD-TC-051408.step2.timeout-reversal.json<br>TC-051423 → TD-TC-051423.step1.purchase.json, TD-TC-051423.step2.reversal.json<br>TC-051426 → TD-TC-051426.step1.purchase.json, TD-TC-051426.step2.timeout-reversal.json<br>TC-051441 → TD-TC-051441.step1.purchase.json, TD-TC-051441.step2.reversal.json<br>TC-051444 → TD-TC-051444.step1.purchase.json, TD-TC-051444.step2.timeout-reversal.json<br>TC-051474 → TD-TC-051474.step1.auth-only.json, TD-TC-051474.step2.cancellation.json<br>TC-051476 → TD-TC-051476.step1.auth-only.json, TD-TC-051476.step2.completion.json<br>TC-051513 → TD-TC-051513.step1.auth-only.json, TD-TC-051513.step2.cancellation.json<br>TC-051515 → TD-TC-051515.step1.auth-only.json, TD-TC-051515.step2.completion.json<br>TC-051548 → TD-TC-051548.step1.auth-only.json, TD-TC-051548.step2.cancellation.json<br>TC-051550 → TD-TC-051550.step1.auth-only.json, TD-TC-051550.step2.completion.json<br>TC-051583 → TD-TC-051583.step1.auth-only.json, TD-TC-051583.step2.cancellation.json<br>TC-051585 → TD-TC-051585.step1.auth-only.json, TD-TC-051585.step2.completion.json<br>TC-051606 → TD-TC-051606.step1.return.json, TD-TC-051606.step2.void-return.json<br>TC-051615 → TD-TC-051615.step1.return.json, TD-TC-051615.step2.void-return.json<br>TC-051624 → TD-TC-051624.step1.return.json, TD-TC-051624.step2.void-return.json<br>TC-051633 → TD-TC-051633.step1.return.json, TD-TC-051633.step2.void-return.json<br>TC-051692 → TD-TC-051692.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051390** (BR97_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051390.step1.purchase.json`, `TD-TC-051390.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-051390.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-051386`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened both legs of TC-051386: Prompt Code 0011 = Card Type 011, 'code E-2b 011' = 'Debit checking Debit' (Appendix E, compendium p.274), and Jeanie is a Direct Debit authorizer (Appendix C 97). The finding only says it is not 020 (Credit), which is wrong for this debit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) valid for a Direct Debit card; 020 Credit does not apply<br><br>**Recorded review:** `946e424e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051386** (BR97_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051386.step1.purchase.json`, `TD-TC-051386.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened both legs of TC-051386: Prompt Code 0011 = Card Type 011, 'code E-2b 011' = 'Debit checking Debit' (Appendix E, compendium p.274), and Jeanie is a Direct Debit authorizer (Appendix C 97). The finding only says it is not 020 (Credit), which is wrong for this debit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) valid for a Direct Debit card; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-051496`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-051496 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.2.2 debit list (ATL105 2026-3 PDF p.95, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br><br>**Conclusion:** premise backed by the Jeanie Direct Debit supported-transaction list<br><br>**Recorded review:** `175d10a7`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051496** (BR97_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Jeanie Direct Debit card (transaction not supported) → declined<br>**File:** `TD-TC-051496.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Segment 100 Transaction Type C`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported (expected Response Code 1)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-051496 (Transaction Type C). The finding cites the credit list (Section 10.1.2, PDF p.81); the Section 10.2.2 debit list (ATL105 2026-3 PDF p.95, via spec-find) has no Mail/Phone Reversal, so the test's premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise backed by the Jeanie Direct Debit supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-051384`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened both legs of TC-051384: Prompt Code 0011 = Card Type 011, 'code E-2b 011' = 'Debit checking Debit' (Appendix E, compendium p.274), and Jeanie is a Direct Debit authorizer (Appendix C 97). The finding only says it is not 020 (Credit), which is wrong for this debit BR.<br><br>**Conclusion:** Card Type 011 (Debit checking) valid for a Direct Debit card; 020 Credit does not apply<br><br>**Recorded review:** `8f55f557`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051384** (BR97_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-051384.step1.purchase.json`, `TD-TC-051384.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened both legs of TC-051384: Prompt Code 0011 = Card Type 011, 'code E-2b 011' = 'Debit checking Debit' (Appendix E, compendium p.274), and Jeanie is a Direct Debit authorizer (Appendix C 97). The finding only says it is not 020 (Credit), which is wrong for this debit BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Card Type 011 (Debit checking) valid for a Direct Debit card; 020 Credit does not apply

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-051387`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened both legs of TC-051387: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `485fc406`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/jeanie_direct_debit/Jeanie_Direct_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051387** (BR97_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Jeanie Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051387.step1.purchase.json`, `TD-TC-051387.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both legs of TC-051387: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
