# Run Set 30-11-2026: Defect Sheet (Credit Union 24-FID Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-db01cda392`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `credit_union_24_fid_debit:main:20261130-222208-ecc164` (status `finalized`)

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

**Main:** [Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md>) · easy-read: [Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `credit_union_24_fid_debit@20261130-222208-ecc164`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-042572 → TD-TC-042572.step1.auth-only.json, TD-TC-042572.step2.completion.json, TD-TC-042572.step3.totals.json<br>TC-042573 → TD-TC-042573.step1.auth-only.json, TD-TC-042573.step2.totals.json<br>TC-042611 → TD-TC-042611.step1.auth-only.json, TD-TC-042611.step2.completion.json, TD-TC-042611.step3.totals.json<br>TC-042612 → TD-TC-042612.step1.auth-only.json, TD-TC-042612.step2.totals.json<br>TC-042646 → TD-TC-042646.step1.auth-only.json, TD-TC-042646.step2.completion.json, TD-TC-042646.step3.totals.json<br>TC-042647 → TD-TC-042647.step1.auth-only.json, TD-TC-042647.step2.totals.json<br>TC-042681 → TD-TC-042681.step1.auth-only.json, TD-TC-042681.step2.completion.json, TD-TC-042681.step3.totals.json<br>TC-042682 → TD-TC-042682.step1.auth-only.json, TD-TC-042682.step2.totals.json<br>TC-042694 → TD-TC-042694.step1.return.json, TD-TC-042694.step2.void-return.json, TD-TC-042694.step3.totals.json<br>TC-042703 → TD-TC-042703.step1.return.json, TD-TC-042703.step2.void-return.json, TD-TC-042703.step3.totals.json<br>TC-042712 → TD-TC-042712.step1.return.json, TD-TC-042712.step2.void-return.json, TD-TC-042712.step3.totals.json<br>TC-042721 → TD-TC-042721.step1.return.json, TD-TC-042721.step2.void-return.json, TD-TC-042721.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042572** (BR75_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-042572.step1.auth-only.json`, `TD-TC-042572.step2.completion.json`, `TD-TC-042572.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042572.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562798099077222`**<br>• **Card Discretionary Block Data** = **`31121019137986989310`**<br>• **Encrypted PIN Block Data** = **`A89C1FC91A9531A003F3B197EBEB055ACACE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`425721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042572.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5562798099077222`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`425721`**<br>• **Approval Number** = **`GMK93M`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-042572.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`SYVQXF0E`**<br>• **Software Version** = **`WIYH6IXD`**<br>• **Firmware Version** = **`PV4RKJJ1`**<br>• **Sequence Number** = **`425722`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-042572.step3.totals.json line 5](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042572.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-042472 → TD-TC-042472.step1.purchase.json, TD-TC-042472.step2.reversal.json<br>TC-042473 → TD-TC-042473.step1.purchase.json, TD-TC-042473.step2.timeout-reversal.json<br>TC-042474 → TD-TC-042474.step1.purchase.json, TD-TC-042474.step2.timeout-reversal.json<br>TC-042475 → TD-TC-042475.step1.purchase.json, TD-TC-042475.step2.timeout-reversal.json<br>TC-042479 → TD-TC-042479.step1.purchase.json, TD-TC-042479.step2.timeout-reversal.json, TD-TC-042479.step3.timeout-reversal.json<br>TC-042480 → TD-TC-042480.step1.purchase.json, TD-TC-042480.step2.timeout-reversal.json<br>TC-042489 → TD-TC-042489.step1.purchase.json, TD-TC-042489.step2.reversal.json<br>TC-042490 → TD-TC-042490.step1.purchase.json, TD-TC-042490.step2.reversal.json<br>TC-042491 → TD-TC-042491.step1.purchase.json, TD-TC-042491.step2.timeout-reversal.json<br>TC-042492 → TD-TC-042492.step1.purchase.json, TD-TC-042492.step2.timeout-reversal.json<br>TC-042493 → TD-TC-042493.step1.purchase.json, TD-TC-042493.step2.timeout-reversal.json<br>TC-042497 → TD-TC-042497.step1.purchase.json, TD-TC-042497.step2.timeout-reversal.json, TD-TC-042497.step3.timeout-reversal.json<br>TC-042498 → TD-TC-042498.step1.purchase.json, TD-TC-042498.step2.timeout-reversal.json<br>TC-042507 → TD-TC-042507.step1.purchase.json, TD-TC-042507.step2.reversal.json<br>TC-042508 → TD-TC-042508.step1.purchase.json, TD-TC-042508.step2.reversal.json<br>TC-042509 → TD-TC-042509.step1.purchase.json, TD-TC-042509.step2.timeout-reversal.json<br>TC-042510 → TD-TC-042510.step1.purchase.json, TD-TC-042510.step2.timeout-reversal.json<br>TC-042511 → TD-TC-042511.step1.purchase.json, TD-TC-042511.step2.timeout-reversal.json<br>TC-042515 → TD-TC-042515.step1.purchase.json, TD-TC-042515.step2.timeout-reversal.json, TD-TC-042515.step3.timeout-reversal.json<br>TC-042516 → TD-TC-042516.step1.purchase.json, TD-TC-042516.step2.timeout-reversal.json<br>TC-042525 → TD-TC-042525.step1.purchase.json, TD-TC-042525.step2.reversal.json<br>TC-042526 → TD-TC-042526.step1.purchase.json, TD-TC-042526.step2.reversal.json<br>TC-042527 → TD-TC-042527.step1.purchase.json, TD-TC-042527.step2.timeout-reversal.json<br>TC-042528 → TD-TC-042528.step1.purchase.json, TD-TC-042528.step2.timeout-reversal.json<br>TC-042529 → TD-TC-042529.step1.purchase.json, TD-TC-042529.step2.timeout-reversal.json<br>TC-042533 → TD-TC-042533.step1.purchase.json, TD-TC-042533.step2.timeout-reversal.json, TD-TC-042533.step3.timeout-reversal.json<br>TC-042534 → TD-TC-042534.step1.purchase.json, TD-TC-042534.step2.timeout-reversal.json<br>TC-042558 → TD-TC-042558.step1.auth-only.json, TD-TC-042558.step2.cancellation.json<br>TC-042559 → TD-TC-042559.step1.auth-only.json, TD-TC-042559.step2.cancellation.json<br>TC-042560 → TD-TC-042560.step1.auth-only.json, TD-TC-042560.step2.completion.json<br>TC-042561 → TD-TC-042561.step1.auth-only.json, TD-TC-042561.step2.completion.json<br>TC-042570 → TD-TC-042570.step1.auth-only.json, TD-TC-042570.step2.cancellation.json, TD-TC-042570.step3.cancellation.json<br>TC-042574 → TD-TC-042574.step1.auth-only.json, TD-TC-042574.step2.completion.json<br>TC-042581 → TD-TC-042581.json<br>TC-042597 → TD-TC-042597.step1.auth-only.json, TD-TC-042597.step2.cancellation.json<br>TC-042598 → TD-TC-042598.step1.auth-only.json, TD-TC-042598.step2.cancellation.json<br>TC-042599 → TD-TC-042599.step1.auth-only.json, TD-TC-042599.step2.completion.json<br>TC-042600 → TD-TC-042600.step1.auth-only.json, TD-TC-042600.step2.completion.json<br>TC-042609 → TD-TC-042609.step1.auth-only.json, TD-TC-042609.step2.cancellation.json, TD-TC-042609.step3.cancellation.json<br>TC-042613 → TD-TC-042613.step1.auth-only.json, TD-TC-042613.step2.completion.json<br>TC-042632 → TD-TC-042632.step1.auth-only.json, TD-TC-042632.step2.cancellation.json<br>TC-042633 → TD-TC-042633.step1.auth-only.json, TD-TC-042633.step2.cancellation.json<br>TC-042634 → TD-TC-042634.step1.auth-only.json, TD-TC-042634.step2.completion.json<br>TC-042635 → TD-TC-042635.step1.auth-only.json, TD-TC-042635.step2.completion.json<br>TC-042644 → TD-TC-042644.step1.auth-only.json, TD-TC-042644.step2.cancellation.json, TD-TC-042644.step3.cancellation.json<br>TC-042648 → TD-TC-042648.step1.auth-only.json, TD-TC-042648.step2.completion.json<br>TC-042667 → TD-TC-042667.step1.auth-only.json, TD-TC-042667.step2.cancellation.json<br>TC-042668 → TD-TC-042668.step1.auth-only.json, TD-TC-042668.step2.cancellation.json<br>TC-042669 → TD-TC-042669.step1.auth-only.json, TD-TC-042669.step2.completion.json<br>TC-042670 → TD-TC-042670.step1.auth-only.json, TD-TC-042670.step2.completion.json<br>TC-042679 → TD-TC-042679.step1.auth-only.json, TD-TC-042679.step2.cancellation.json, TD-TC-042679.step3.cancellation.json<br>TC-042683 → TD-TC-042683.step1.auth-only.json, TD-TC-042683.step2.completion.json<br>TC-042690 → TD-TC-042690.step1.return.json, TD-TC-042690.step2.void-return.json<br>TC-042691 → TD-TC-042691.step1.return.json, TD-TC-042691.step2.void-return.json<br>TC-042693 → TD-TC-042693.step1.return.json, TD-TC-042693.step2.void-return.json, TD-TC-042693.step3.void-return.json<br>TC-042699 → TD-TC-042699.step1.return.json, TD-TC-042699.step2.void-return.json<br>TC-042700 → TD-TC-042700.step1.return.json, TD-TC-042700.step2.void-return.json<br>TC-042702 → TD-TC-042702.step1.return.json, TD-TC-042702.step2.void-return.json, TD-TC-042702.step3.void-return.json<br>TC-042708 → TD-TC-042708.step1.return.json, TD-TC-042708.step2.void-return.json<br>TC-042709 → TD-TC-042709.step1.return.json, TD-TC-042709.step2.void-return.json<br>TC-042711 → TD-TC-042711.step1.return.json, TD-TC-042711.step2.void-return.json, TD-TC-042711.step3.void-return.json<br>TC-042717 → TD-TC-042717.step1.return.json, TD-TC-042717.step2.void-return.json<br>TC-042718 → TD-TC-042718.step1.return.json, TD-TC-042718.step2.void-return.json<br>TC-042720 → TD-TC-042720.step1.return.json, TD-TC-042720.step2.void-return.json, TD-TC-042720.step3.void-return.json<br>TC-042750 → TD-TC-042750.step1.purchase.json, TD-TC-042750.step2.reversal.json, TD-TC-042750.step3.reversal.json<br>TC-042752 → TD-TC-042752.step1.purchase.json, TD-TC-042752.step2.reversal.json, TD-TC-042752.step3.reversal.json<br>TC-042754 → TD-TC-042754.step1.purchase.json, TD-TC-042754.step2.reversal.json, TD-TC-042754.step3.reversal.json<br>TC-042756 → TD-TC-042756.step1.purchase.json, TD-TC-042756.step2.reversal.json, TD-TC-042756.step3.reversal.json<br>TC-042775 → TD-TC-042775.json<br>TC-042776 → TD-TC-042776.json<br>TC-042777 → TD-TC-042777.json<br>TC-042779 → TD-TC-042779.json<br>TC-042781 → TD-TC-042781.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-042471.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042472** (BR75_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042472.step1.purchase.json`, `TD-TC-042472.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042472.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560855923706582`**<br>• **Card Discretionary Block Data** = **`30061019775710205910`**<br>• **Encrypted PIN Block Data** = **`7F3E97F5A5AD3A06AD0D81B025769E2BA243`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042472.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560855923706582`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424721`**<br>• **Approval Number** = **`SUHFIJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-042472.step1.purchase.json line 10](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042472.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042776 → TD-TC-042776.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042776** (BR75_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-042776.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5560942532850066`**<br>• **Card Discretionary Block Data** = **`30051011302290997510`**<br>• **Encrypted PIN Block Data** = **`7EF837F86D7CA1F5D988B0951E52F3F50A70`**<br>• **Sequence Number** = **`427761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-042776.json line 27](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042776.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-042470 → TD-TC-042470.json<br>TC-042476 → TD-TC-042476.json<br>TC-042477 → TD-TC-042477.step1.purchase.json, TD-TC-042477.step2.reversal.json<br>TC-042478 → TD-TC-042478.step1.purchase.json, TD-TC-042478.step2.timeout-reversal.json<br>TC-042481 → TD-TC-042481.step1.purchase.json, TD-TC-042481.step2.timeout-reversal.json<br>TC-042482 → TD-TC-042482.step1.purchase.json, TD-TC-042482.step2.timeout-reversal.json<br>TC-042483 → TD-TC-042483.step1.purchase.json, TD-TC-042483.step2.timeout-reversal.json, TD-TC-042483.step3.timeout-reversal.json, TD-TC-042483.step4.timeout-reversal.json<br>TC-042484 → TD-TC-042484.step1.purchase.json, TD-TC-042484.step2.reversal.json, TD-TC-042484.step3.totals.json<br>TC-042485 → TD-TC-042485.step1.purchase.json, TD-TC-042485.step2.totals.json<br>TC-042488 → TD-TC-042488.json<br>TC-042494 → TD-TC-042494.json<br>TC-042495 → TD-TC-042495.step1.purchase.json, TD-TC-042495.step2.reversal.json<br>TC-042496 → TD-TC-042496.step1.purchase.json, TD-TC-042496.step2.timeout-reversal.json<br>TC-042499 → TD-TC-042499.step1.purchase.json, TD-TC-042499.step2.timeout-reversal.json<br>TC-042500 → TD-TC-042500.step1.purchase.json, TD-TC-042500.step2.timeout-reversal.json<br>TC-042501 → TD-TC-042501.step1.purchase.json, TD-TC-042501.step2.timeout-reversal.json, TD-TC-042501.step3.timeout-reversal.json, TD-TC-042501.step4.timeout-reversal.json<br>TC-042502 → TD-TC-042502.step1.purchase.json, TD-TC-042502.step2.reversal.json, TD-TC-042502.step3.totals.json<br>TC-042503 → TD-TC-042503.step1.purchase.json, TD-TC-042503.step2.totals.json<br>TC-042506 → TD-TC-042506.json<br>TC-042512 → TD-TC-042512.json<br>TC-042513 → TD-TC-042513.step1.purchase.json, TD-TC-042513.step2.reversal.json<br>TC-042514 → TD-TC-042514.step1.purchase.json, TD-TC-042514.step2.timeout-reversal.json<br>TC-042517 → TD-TC-042517.step1.purchase.json, TD-TC-042517.step2.timeout-reversal.json<br>TC-042518 → TD-TC-042518.step1.purchase.json, TD-TC-042518.step2.timeout-reversal.json<br>TC-042519 → TD-TC-042519.step1.purchase.json, TD-TC-042519.step2.timeout-reversal.json, TD-TC-042519.step3.timeout-reversal.json, TD-TC-042519.step4.timeout-reversal.json<br>TC-042520 → TD-TC-042520.step1.purchase.json, TD-TC-042520.step2.reversal.json, TD-TC-042520.step3.totals.json<br>TC-042521 → TD-TC-042521.step1.purchase.json, TD-TC-042521.step2.totals.json<br>TC-042524 → TD-TC-042524.json<br>TC-042530 → TD-TC-042530.json<br>TC-042531 → TD-TC-042531.step1.purchase.json, TD-TC-042531.step2.reversal.json<br>TC-042532 → TD-TC-042532.step1.purchase.json, TD-TC-042532.step2.timeout-reversal.json<br>TC-042535 → TD-TC-042535.step1.purchase.json, TD-TC-042535.step2.timeout-reversal.json<br>TC-042536 → TD-TC-042536.step1.purchase.json, TD-TC-042536.step2.timeout-reversal.json<br>TC-042537 → TD-TC-042537.step1.purchase.json, TD-TC-042537.step2.timeout-reversal.json, TD-TC-042537.step3.timeout-reversal.json, TD-TC-042537.step4.timeout-reversal.json<br>TC-042538 → TD-TC-042538.step1.purchase.json, TD-TC-042538.step2.reversal.json, TD-TC-042538.step3.totals.json<br>TC-042539 → TD-TC-042539.step1.purchase.json, TD-TC-042539.step2.totals.json<br>TC-042542 → TD-TC-042542.step1.auth-only.json, TD-TC-042542.step2.cancellation.json<br>TC-042543 → TD-TC-042543.step1.auth-only.json, TD-TC-042543.step2.completion.json<br>TC-042544 → TD-TC-042544.json<br>TC-042546 → TD-TC-042546.json<br>TC-042547 → TD-TC-042547.json<br>TC-042548 → TD-TC-042548.json<br>TC-042549 → TD-TC-042549.json<br>TC-042550 → TD-TC-042550.json<br>TC-042552 → TD-TC-042552.json<br>TC-042553 → TD-TC-042553.json<br>TC-042554 → TD-TC-042554.json<br>TC-042555 → TD-TC-042555.json<br>TC-042562 → TD-TC-042562.json<br>TC-042564 → TD-TC-042564.step1.auth-only.json, TD-TC-042564.step2.cancellation.json<br>TC-042565 → TD-TC-042565.step1.auth-only.json, TD-TC-042565.step2.completion.json<br>TC-042566 → TD-TC-042566.step1.auth-only.json, TD-TC-042566.step2.completion.json, TD-TC-042566.step3.reversal.json<br>TC-042567 → TD-TC-042567.step1.auth-only.json, TD-TC-042567.step2.completion.json, TD-TC-042567.step3.timeout-reversal.json<br>TC-042568 → TD-TC-042568.step1.auth-only.json, TD-TC-042568.step2.completion.json<br>TC-042569 → TD-TC-042569.step1.auth-only.json, TD-TC-042569.step2.completion.json<br>TC-042571 → TD-TC-042571.step1.auth-only.json, TD-TC-042571.step2.cancellation.json, TD-TC-042571.step3.totals.json<br>TC-042572 → TD-TC-042572.step1.auth-only.json, TD-TC-042572.step2.completion.json, TD-TC-042572.step3.totals.json<br>TC-042573 → TD-TC-042573.step1.auth-only.json, TD-TC-042573.step2.totals.json<br>TC-042575 → TD-TC-042575.json<br>TC-042576 → TD-TC-042576.json<br>TC-042579 → TD-TC-042579.json<br>TC-042580 → TD-TC-042580.json<br>TC-042582 → TD-TC-042582.json<br>TC-042583 → TD-TC-042583.json<br>TC-042585 → TD-TC-042585.json<br>TC-042586 → TD-TC-042586.json<br>TC-042587 → TD-TC-042587.json<br>TC-042588 → TD-TC-042588.json<br>TC-042589 → TD-TC-042589.json<br>TC-042591 → TD-TC-042591.json<br>TC-042592 → TD-TC-042592.json<br>TC-042593 → TD-TC-042593.json<br>TC-042594 → TD-TC-042594.json<br>TC-042601 → TD-TC-042601.json<br>TC-042603 → TD-TC-042603.step1.auth-only.json, TD-TC-042603.step2.cancellation.json<br>TC-042604 → TD-TC-042604.step1.auth-only.json, TD-TC-042604.step2.completion.json<br>TC-042605 → TD-TC-042605.step1.auth-only.json, TD-TC-042605.step2.completion.json, TD-TC-042605.step3.reversal.json<br>TC-042606 → TD-TC-042606.step1.auth-only.json, TD-TC-042606.step2.completion.json, TD-TC-042606.step3.timeout-reversal.json<br>TC-042607 → TD-TC-042607.step1.auth-only.json, TD-TC-042607.step2.completion.json<br>TC-042608 → TD-TC-042608.step1.auth-only.json, TD-TC-042608.step2.completion.json<br>TC-042610 → TD-TC-042610.step1.auth-only.json, TD-TC-042610.step2.cancellation.json, TD-TC-042610.step3.totals.json<br>TC-042611 → TD-TC-042611.step1.auth-only.json, TD-TC-042611.step2.completion.json, TD-TC-042611.step3.totals.json<br>TC-042612 → TD-TC-042612.step1.auth-only.json, TD-TC-042612.step2.totals.json<br>TC-042614 → TD-TC-042614.json<br>TC-042615 → TD-TC-042615.json<br>TC-042618 → TD-TC-042618.json<br>TC-042620 → TD-TC-042620.json<br>TC-042621 → TD-TC-042621.json<br>TC-042622 → TD-TC-042622.json<br>TC-042623 → TD-TC-042623.json<br>TC-042624 → TD-TC-042624.json<br>TC-042626 → TD-TC-042626.json<br>TC-042627 → TD-TC-042627.json<br>TC-042628 → TD-TC-042628.json<br>TC-042629 → TD-TC-042629.json<br>TC-042636 → TD-TC-042636.json<br>TC-042638 → TD-TC-042638.step1.auth-only.json, TD-TC-042638.step2.cancellation.json<br>TC-042639 → TD-TC-042639.step1.auth-only.json, TD-TC-042639.step2.completion.json<br>TC-042640 → TD-TC-042640.step1.auth-only.json, TD-TC-042640.step2.completion.json, TD-TC-042640.step3.reversal.json<br>TC-042641 → TD-TC-042641.step1.auth-only.json, TD-TC-042641.step2.completion.json, TD-TC-042641.step3.timeout-reversal.json<br>TC-042642 → TD-TC-042642.step1.auth-only.json, TD-TC-042642.step2.completion.json<br>TC-042643 → TD-TC-042643.step1.auth-only.json, TD-TC-042643.step2.completion.json<br>TC-042645 → TD-TC-042645.step1.auth-only.json, TD-TC-042645.step2.cancellation.json, TD-TC-042645.step3.totals.json<br>TC-042646 → TD-TC-042646.step1.auth-only.json, TD-TC-042646.step2.completion.json, TD-TC-042646.step3.totals.json<br>TC-042647 → TD-TC-042647.step1.auth-only.json, TD-TC-042647.step2.totals.json<br>TC-042649 → TD-TC-042649.json<br>TC-042650 → TD-TC-042650.json<br>TC-042653 → TD-TC-042653.json<br>TC-042655 → TD-TC-042655.json<br>TC-042656 → TD-TC-042656.json<br>TC-042657 → TD-TC-042657.json<br>TC-042658 → TD-TC-042658.json<br>TC-042659 → TD-TC-042659.json<br>TC-042661 → TD-TC-042661.json<br>TC-042662 → TD-TC-042662.json<br>TC-042663 → TD-TC-042663.json<br>TC-042664 → TD-TC-042664.json<br>TC-042671 → TD-TC-042671.json<br>TC-042673 → TD-TC-042673.step1.auth-only.json, TD-TC-042673.step2.cancellation.json<br>TC-042674 → TD-TC-042674.step1.auth-only.json, TD-TC-042674.step2.completion.json<br>TC-042675 → TD-TC-042675.step1.auth-only.json, TD-TC-042675.step2.completion.json, TD-TC-042675.step3.reversal.json<br>TC-042676 → TD-TC-042676.step1.auth-only.json, TD-TC-042676.step2.completion.json, TD-TC-042676.step3.timeout-reversal.json<br>TC-042677 → TD-TC-042677.step1.auth-only.json, TD-TC-042677.step2.completion.json<br>TC-042678 → TD-TC-042678.step1.auth-only.json, TD-TC-042678.step2.completion.json<br>TC-042680 → TD-TC-042680.step1.auth-only.json, TD-TC-042680.step2.cancellation.json, TD-TC-042680.step3.totals.json<br>TC-042681 → TD-TC-042681.step1.auth-only.json, TD-TC-042681.step2.completion.json, TD-TC-042681.step3.totals.json<br>TC-042682 → TD-TC-042682.step1.auth-only.json, TD-TC-042682.step2.totals.json<br>TC-042684 → TD-TC-042684.json<br>TC-042685 → TD-TC-042685.json<br>TC-042688 → TD-TC-042688.step1.return.json, TD-TC-042688.step2.void-return.json<br>TC-042689 → TD-TC-042689.json<br>TC-042692 → TD-TC-042692.step1.return.json, TD-TC-042692.step2.void-return.json<br>TC-042694 → TD-TC-042694.step1.return.json, TD-TC-042694.step2.void-return.json, TD-TC-042694.step3.totals.json<br>TC-042695 → TD-TC-042695.step1.return.json, TD-TC-042695.step2.totals.json<br>TC-042698 → TD-TC-042698.json<br>TC-042701 → TD-TC-042701.step1.return.json, TD-TC-042701.step2.void-return.json<br>TC-042703 → TD-TC-042703.step1.return.json, TD-TC-042703.step2.void-return.json, TD-TC-042703.step3.totals.json<br>TC-042704 → TD-TC-042704.step1.return.json, TD-TC-042704.step2.totals.json<br>TC-042707 → TD-TC-042707.json<br>TC-042710 → TD-TC-042710.step1.return.json, TD-TC-042710.step2.void-return.json<br>TC-042712 → TD-TC-042712.step1.return.json, TD-TC-042712.step2.void-return.json, TD-TC-042712.step3.totals.json<br>TC-042713 → TD-TC-042713.step1.return.json, TD-TC-042713.step2.totals.json<br>TC-042716 → TD-TC-042716.json<br>TC-042719 → TD-TC-042719.step1.return.json, TD-TC-042719.step2.void-return.json<br>TC-042721 → TD-TC-042721.step1.return.json, TD-TC-042721.step2.void-return.json, TD-TC-042721.step3.totals.json<br>TC-042722 → TD-TC-042722.step1.return.json, TD-TC-042722.step2.totals.json<br>TC-042725 → TD-TC-042725.json<br>TC-042726 → TD-TC-042726.step1.balance-inquiry.json, TD-TC-042726.step2.totals.json<br>TC-042729 → TD-TC-042729.json<br>TC-042730 → TD-TC-042730.step1.balance-inquiry.json, TD-TC-042730.step2.totals.json<br>TC-042733 → TD-TC-042733.json<br>TC-042734 → TD-TC-042734.step1.balance-inquiry.json, TD-TC-042734.step2.totals.json<br>TC-042737 → TD-TC-042737.json<br>TC-042738 → TD-TC-042738.step1.balance-inquiry.json, TD-TC-042738.step2.totals.json<br>TC-042741 → TD-TC-042741.json<br>TC-042742 → TD-TC-042742.json<br>TC-042743 → TD-TC-042743.json<br>TC-042744 → TD-TC-042744.json<br>TC-042745 → TD-TC-042745.json<br>TC-042746 → TD-TC-042746.json<br>TC-042747 → TD-TC-042747.json<br>TC-042748 → TD-TC-042748.json<br>TC-042749 → TD-TC-042749.json<br>TC-042751 → TD-TC-042751.json<br>TC-042753 → TD-TC-042753.json<br>TC-042755 → TD-TC-042755.json<br>TC-042757 → TD-TC-042757.json<br>TC-042759 → TD-TC-042759.json<br>TC-042761 → TD-TC-042761.json<br>TC-042763 → TD-TC-042763.json<br>TC-042765 → TD-TC-042765.json<br>TC-042766 → TD-TC-042766.json<br>TC-042767 → TD-TC-042767.json<br>TC-042768 → TD-TC-042768.json<br>TC-042769 → TD-TC-042769.json<br>TC-042770 → TD-TC-042770.json<br>TC-042771 → TD-TC-042771.json<br>TC-042772 → TD-TC-042772.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-042469.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042470** (BR75_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-042470.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5567365105152566`**<br>• **Card Discretionary Block Data** = **`32101011229218066110`**<br>• **Encrypted PIN Block Data** = **`3527C176ABC568E60047AF72C20B02D14002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-042470.json line 10](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042470.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-042485 → TD-TC-042485.step1.purchase.json, TD-TC-042485.step2.totals.json<br>TC-042503 → TD-TC-042503.step1.purchase.json, TD-TC-042503.step2.totals.json<br>TC-042521 → TD-TC-042521.step1.purchase.json, TD-TC-042521.step2.totals.json<br>TC-042539 → TD-TC-042539.step1.purchase.json, TD-TC-042539.step2.totals.json<br>TC-042572 → TD-TC-042572.step1.auth-only.json, TD-TC-042572.step2.completion.json, TD-TC-042572.step3.totals.json<br>TC-042573 → TD-TC-042573.step1.auth-only.json, TD-TC-042573.step2.totals.json<br>TC-042611 → TD-TC-042611.step1.auth-only.json, TD-TC-042611.step2.completion.json, TD-TC-042611.step3.totals.json<br>TC-042612 → TD-TC-042612.step1.auth-only.json, TD-TC-042612.step2.totals.json<br>TC-042646 → TD-TC-042646.step1.auth-only.json, TD-TC-042646.step2.completion.json, TD-TC-042646.step3.totals.json<br>TC-042647 → TD-TC-042647.step1.auth-only.json, TD-TC-042647.step2.totals.json<br>TC-042681 → TD-TC-042681.step1.auth-only.json, TD-TC-042681.step2.completion.json, TD-TC-042681.step3.totals.json<br>TC-042682 → TD-TC-042682.step1.auth-only.json, TD-TC-042682.step2.totals.json<br>TC-042694 → TD-TC-042694.step1.return.json, TD-TC-042694.step2.void-return.json, TD-TC-042694.step3.totals.json<br>TC-042695 → TD-TC-042695.step1.return.json, TD-TC-042695.step2.totals.json<br>TC-042703 → TD-TC-042703.step1.return.json, TD-TC-042703.step2.void-return.json, TD-TC-042703.step3.totals.json<br>TC-042704 → TD-TC-042704.step1.return.json, TD-TC-042704.step2.totals.json<br>TC-042712 → TD-TC-042712.step1.return.json, TD-TC-042712.step2.void-return.json, TD-TC-042712.step3.totals.json<br>TC-042713 → TD-TC-042713.step1.return.json, TD-TC-042713.step2.totals.json<br>TC-042721 → TD-TC-042721.step1.return.json, TD-TC-042721.step2.void-return.json, TD-TC-042721.step3.totals.json<br>TC-042722 → TD-TC-042722.step1.return.json, TD-TC-042722.step2.totals.json<br>TC-042726 → TD-TC-042726.step1.balance-inquiry.json, TD-TC-042726.step2.totals.json<br>TC-042730 → TD-TC-042730.step1.balance-inquiry.json, TD-TC-042730.step2.totals.json<br>TC-042734 → TD-TC-042734.step1.balance-inquiry.json, TD-TC-042734.step2.totals.json<br>TC-042738 → TD-TC-042738.step1.balance-inquiry.json, TD-TC-042738.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042485** (BR75_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-042485.step1.purchase.json`, `TD-TC-042485.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042485.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560995669722730`**<br>• **Card Discretionary Block Data** = **`30081010568351933610`**<br>• **Encrypted PIN Block Data** = **`57E259A701A223405B838E01D28C2FAB132B`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424851`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042485.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`1I0CKE31`**<br>• **Software Version** = **`YUOZU12B`**<br>• **Firmware Version** = **`FKWVYJHZ`**<br>• **Sequence Number** = **`424852`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-042485.step2.totals.json line 20](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042485.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-042472 → TD-TC-042472.step1.purchase.json, TD-TC-042472.step2.reversal.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042472** (BR75_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042472.step1.purchase.json`, `TD-TC-042472.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042472.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560855923706582`**<br>• **Card Discretionary Block Data** = **`30061019775710205910`**<br>• **Encrypted PIN Block Data** = **`7F3E97F5A5AD3A06AD0D81B025769E2BA243`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042472.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560855923706582`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424721`**<br>• **Approval Number** = **`SUHFIJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-042472.step2.reversal.json line 9](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_data/TD-TC-042472.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-042477 → TD-TC-042477.step1.purchase.json, TD-TC-042477.step2.reversal.json<br>TC-042478 → TD-TC-042478.step1.purchase.json, TD-TC-042478.step2.timeout-reversal.json<br>TC-042479 → TD-TC-042479.step1.purchase.json, TD-TC-042479.step2.timeout-reversal.json, TD-TC-042479.step3.timeout-reversal.json<br>TC-042481 → TD-TC-042481.step1.purchase.json, TD-TC-042481.step2.timeout-reversal.json<br>TC-042482 → TD-TC-042482.step1.purchase.json, TD-TC-042482.step2.timeout-reversal.json<br>TC-042483 → TD-TC-042483.step1.purchase.json, TD-TC-042483.step2.timeout-reversal.json, TD-TC-042483.step3.timeout-reversal.json, TD-TC-042483.step4.timeout-reversal.json<br>TC-042484 → TD-TC-042484.step1.purchase.json, TD-TC-042484.step2.reversal.json, TD-TC-042484.step3.totals.json<br>TC-042495 → TD-TC-042495.step1.purchase.json, TD-TC-042495.step2.reversal.json<br>TC-042496 → TD-TC-042496.step1.purchase.json, TD-TC-042496.step2.timeout-reversal.json<br>TC-042497 → TD-TC-042497.step1.purchase.json, TD-TC-042497.step2.timeout-reversal.json, TD-TC-042497.step3.timeout-reversal.json<br>TC-042499 → TD-TC-042499.step1.purchase.json, TD-TC-042499.step2.timeout-reversal.json<br>TC-042500 → TD-TC-042500.step1.purchase.json, TD-TC-042500.step2.timeout-reversal.json<br>TC-042501 → TD-TC-042501.step1.purchase.json, TD-TC-042501.step2.timeout-reversal.json, TD-TC-042501.step3.timeout-reversal.json, TD-TC-042501.step4.timeout-reversal.json<br>TC-042502 → TD-TC-042502.step1.purchase.json, TD-TC-042502.step2.reversal.json, TD-TC-042502.step3.totals.json<br>TC-042513 → TD-TC-042513.step1.purchase.json, TD-TC-042513.step2.reversal.json<br>TC-042514 → TD-TC-042514.step1.purchase.json, TD-TC-042514.step2.timeout-reversal.json<br>TC-042515 → TD-TC-042515.step1.purchase.json, TD-TC-042515.step2.timeout-reversal.json, TD-TC-042515.step3.timeout-reversal.json<br>TC-042517 → TD-TC-042517.step1.purchase.json, TD-TC-042517.step2.timeout-reversal.json<br>TC-042518 → TD-TC-042518.step1.purchase.json, TD-TC-042518.step2.timeout-reversal.json<br>TC-042519 → TD-TC-042519.step1.purchase.json, TD-TC-042519.step2.timeout-reversal.json, TD-TC-042519.step3.timeout-reversal.json, TD-TC-042519.step4.timeout-reversal.json<br>TC-042520 → TD-TC-042520.step1.purchase.json, TD-TC-042520.step2.reversal.json, TD-TC-042520.step3.totals.json<br>TC-042531 → TD-TC-042531.step1.purchase.json, TD-TC-042531.step2.reversal.json<br>TC-042532 → TD-TC-042532.step1.purchase.json, TD-TC-042532.step2.timeout-reversal.json<br>TC-042533 → TD-TC-042533.step1.purchase.json, TD-TC-042533.step2.timeout-reversal.json, TD-TC-042533.step3.timeout-reversal.json<br>TC-042535 → TD-TC-042535.step1.purchase.json, TD-TC-042535.step2.timeout-reversal.json<br>TC-042536 → TD-TC-042536.step1.purchase.json, TD-TC-042536.step2.timeout-reversal.json<br>TC-042537 → TD-TC-042537.step1.purchase.json, TD-TC-042537.step2.timeout-reversal.json, TD-TC-042537.step3.timeout-reversal.json, TD-TC-042537.step4.timeout-reversal.json<br>TC-042538 → TD-TC-042538.step1.purchase.json, TD-TC-042538.step2.reversal.json, TD-TC-042538.step3.totals.json<br>TC-042542 → TD-TC-042542.step1.auth-only.json, TD-TC-042542.step2.cancellation.json<br>TC-042564 → TD-TC-042564.step1.auth-only.json, TD-TC-042564.step2.cancellation.json<br>TC-042566 → TD-TC-042566.step1.auth-only.json, TD-TC-042566.step2.completion.json, TD-TC-042566.step3.reversal.json<br>TC-042567 → TD-TC-042567.step1.auth-only.json, TD-TC-042567.step2.completion.json, TD-TC-042567.step3.timeout-reversal.json<br>TC-042570 → TD-TC-042570.step1.auth-only.json, TD-TC-042570.step2.cancellation.json, TD-TC-042570.step3.cancellation.json<br>TC-042571 → TD-TC-042571.step1.auth-only.json, TD-TC-042571.step2.cancellation.json, TD-TC-042571.step3.totals.json<br>TC-042582 → TD-TC-042582.json<br>TC-042603 → TD-TC-042603.step1.auth-only.json, TD-TC-042603.step2.cancellation.json<br>TC-042605 → TD-TC-042605.step1.auth-only.json, TD-TC-042605.step2.completion.json, TD-TC-042605.step3.reversal.json<br>TC-042606 → TD-TC-042606.step1.auth-only.json, TD-TC-042606.step2.completion.json, TD-TC-042606.step3.timeout-reversal.json<br>TC-042609 → TD-TC-042609.step1.auth-only.json, TD-TC-042609.step2.cancellation.json, TD-TC-042609.step3.cancellation.json<br>TC-042610 → TD-TC-042610.step1.auth-only.json, TD-TC-042610.step2.cancellation.json, TD-TC-042610.step3.totals.json<br>TC-042638 → TD-TC-042638.step1.auth-only.json, TD-TC-042638.step2.cancellation.json<br>TC-042640 → TD-TC-042640.step1.auth-only.json, TD-TC-042640.step2.completion.json, TD-TC-042640.step3.reversal.json<br>TC-042641 → TD-TC-042641.step1.auth-only.json, TD-TC-042641.step2.completion.json, TD-TC-042641.step3.timeout-reversal.json<br>TC-042644 → TD-TC-042644.step1.auth-only.json, TD-TC-042644.step2.cancellation.json, TD-TC-042644.step3.cancellation.json<br>TC-042645 → TD-TC-042645.step1.auth-only.json, TD-TC-042645.step2.cancellation.json, TD-TC-042645.step3.totals.json<br>TC-042673 → TD-TC-042673.step1.auth-only.json, TD-TC-042673.step2.cancellation.json<br>TC-042675 → TD-TC-042675.step1.auth-only.json, TD-TC-042675.step2.completion.json, TD-TC-042675.step3.reversal.json<br>TC-042676 → TD-TC-042676.step1.auth-only.json, TD-TC-042676.step2.completion.json, TD-TC-042676.step3.timeout-reversal.json<br>TC-042679 → TD-TC-042679.step1.auth-only.json, TD-TC-042679.step2.cancellation.json, TD-TC-042679.step3.cancellation.json<br>TC-042680 → TD-TC-042680.step1.auth-only.json, TD-TC-042680.step2.cancellation.json, TD-TC-042680.step3.totals.json<br>TC-042688 → TD-TC-042688.step1.return.json, TD-TC-042688.step2.void-return.json<br>TC-042689 → TD-TC-042689.json<br>TC-042690 → TD-TC-042690.step1.return.json, TD-TC-042690.step2.void-return.json<br>TC-042691 → TD-TC-042691.step1.return.json, TD-TC-042691.step2.void-return.json<br>TC-042692 → TD-TC-042692.step1.return.json, TD-TC-042692.step2.void-return.json<br>TC-042693 → TD-TC-042693.step1.return.json, TD-TC-042693.step2.void-return.json, TD-TC-042693.step3.void-return.json<br>TC-042694 → TD-TC-042694.step1.return.json, TD-TC-042694.step2.void-return.json, TD-TC-042694.step3.totals.json<br>TC-042695 → TD-TC-042695.step1.return.json, TD-TC-042695.step2.totals.json<br>TC-042698 → TD-TC-042698.json<br>TC-042699 → TD-TC-042699.step1.return.json, TD-TC-042699.step2.void-return.json<br>TC-042700 → TD-TC-042700.step1.return.json, TD-TC-042700.step2.void-return.json<br>TC-042701 → TD-TC-042701.step1.return.json, TD-TC-042701.step2.void-return.json<br>TC-042702 → TD-TC-042702.step1.return.json, TD-TC-042702.step2.void-return.json, TD-TC-042702.step3.void-return.json<br>TC-042703 → TD-TC-042703.step1.return.json, TD-TC-042703.step2.void-return.json, TD-TC-042703.step3.totals.json<br>TC-042704 → TD-TC-042704.step1.return.json, TD-TC-042704.step2.totals.json<br>TC-042707 → TD-TC-042707.json<br>TC-042708 → TD-TC-042708.step1.return.json, TD-TC-042708.step2.void-return.json<br>TC-042709 → TD-TC-042709.step1.return.json, TD-TC-042709.step2.void-return.json<br>TC-042710 → TD-TC-042710.step1.return.json, TD-TC-042710.step2.void-return.json<br>TC-042711 → TD-TC-042711.step1.return.json, TD-TC-042711.step2.void-return.json, TD-TC-042711.step3.void-return.json<br>TC-042712 → TD-TC-042712.step1.return.json, TD-TC-042712.step2.void-return.json, TD-TC-042712.step3.totals.json<br>TC-042713 → TD-TC-042713.step1.return.json, TD-TC-042713.step2.totals.json<br>TC-042716 → TD-TC-042716.json<br>TC-042717 → TD-TC-042717.step1.return.json, TD-TC-042717.step2.void-return.json<br>TC-042718 → TD-TC-042718.step1.return.json, TD-TC-042718.step2.void-return.json<br>TC-042719 → TD-TC-042719.step1.return.json, TD-TC-042719.step2.void-return.json<br>TC-042720 → TD-TC-042720.step1.return.json, TD-TC-042720.step2.void-return.json, TD-TC-042720.step3.void-return.json<br>TC-042721 → TD-TC-042721.step1.return.json, TD-TC-042721.step2.void-return.json, TD-TC-042721.step3.totals.json<br>TC-042722 → TD-TC-042722.step1.return.json, TD-TC-042722.step2.totals.json<br>TC-042725 → TD-TC-042725.json<br>TC-042726 → TD-TC-042726.step1.balance-inquiry.json, TD-TC-042726.step2.totals.json<br>TC-042729 → TD-TC-042729.json<br>TC-042730 → TD-TC-042730.step1.balance-inquiry.json, TD-TC-042730.step2.totals.json<br>TC-042733 → TD-TC-042733.json<br>TC-042734 → TD-TC-042734.step1.balance-inquiry.json, TD-TC-042734.step2.totals.json<br>TC-042737 → TD-TC-042737.json<br>TC-042738 → TD-TC-042738.step1.balance-inquiry.json, TD-TC-042738.step2.totals.json<br>TC-042750 → TD-TC-042750.step1.purchase.json, TD-TC-042750.step2.reversal.json, TD-TC-042750.step3.reversal.json<br>TC-042752 → TD-TC-042752.step1.purchase.json, TD-TC-042752.step2.reversal.json, TD-TC-042752.step3.reversal.json<br>TC-042754 → TD-TC-042754.step1.purchase.json, TD-TC-042754.step2.reversal.json, TD-TC-042754.step3.reversal.json<br>TC-042756 → TD-TC-042756.step1.purchase.json, TD-TC-042756.step2.reversal.json, TD-TC-042756.step3.reversal.json<br>TC-042765 → TD-TC-042765.json<br>TC-042766 → TD-TC-042766.json<br>TC-042767 → TD-TC-042767.json<br>TC-042768 → TD-TC-042768.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-042469.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042477** (BR75_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-042477.step1.purchase.json`, `TD-TC-042477.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-042477.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532907105109971`**<br>• **Card Discretionary Block Data** = **`27041013802250377710`**<br>• **Encrypted PIN Block Data** = **`32665A8D7E6C84A66362234979465CD29DF8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-042477.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5532907105109971`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`424771`**<br>• **Approval Number** = **`5U9MHY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-042544 → TD-TC-042544.json<br>TC-042552 → TD-TC-042552.json<br>TC-042562 → TD-TC-042562.json<br>TC-042583 → TD-TC-042583.json<br>TC-042591 → TD-TC-042591.json<br>TC-042601 → TD-TC-042601.json<br>TC-042618 → TD-TC-042618.json<br>TC-042626 → TD-TC-042626.json<br>TC-042636 → TD-TC-042636.json<br>TC-042653 → TD-TC-042653.json<br>TC-042661 → TD-TC-042661.json<br>TC-042671 → TD-TC-042671.json<br>TC-042775 → TD-TC-042775.json<br>TC-042776 → TD-TC-042776.json<br>TC-042777 → TD-TC-042777.json<br>TC-042779 → TD-TC-042779.json<br>TC-042781 → TD-TC-042781.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042544** (BR75_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-042544.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5562721115785362`**<br>• **Card Discretionary Block Data** = **`31041011096081420210`**<br>• **Encrypted PIN Block Data** = **`1391A720FF0D452FDC0C231D376A2678FD5E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`425441`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/credit_union_24_fid_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-042469`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME.<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `6644a464`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042469** (BR75_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-042469.step1.purchase.json`, `TD-TC-042469.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME. ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-042572`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): Opened the totals file: CODE-RULE-053 excludes AO from the grand total but no rule states whether the AO bucket is sent after the authorization is completed.<br><br>**Action:** AO bucket after the completion - to confirm with BUYPASS<br><br>**Recorded review:** `bfab8ba1`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042572** (BR75_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-042572.step1.auth-only.json`, `TD-TC-042572.step2.completion.json`, `TD-TC-042572.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 card buckets`<br><br>**Step 2: What the test data sends / setup.** `only bucket 'DB  ' (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the totals file: CODE-RULE-053 excludes AO from the grand total but no rule states whether the AO bucket is sent after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completion - to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-042695`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values.<br><br>**Action:** Sign of a negative net amount in the Totals Request (not stated by ATL105)<br><br>**Recorded review:** `3e8dca57`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042695** (BR75_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-042695.step1.return.json`, `TD-TC-042695.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Request → Segment 105 card bucket`<br><br>**Step 2: What the test data sends / setup.** `Merchandise Return 1500, then totals DB count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values. ⚠️<br><br>**Step 4: Action.** Sign of a negative net amount in the Totals Request (not stated by ATL105)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-042475 → TD-TC-042475.step1.purchase.json, TD-TC-042475.step2.timeout-reversal.json<br>TC-042490 → TD-TC-042490.step1.purchase.json, TD-TC-042490.step2.reversal.json<br>TC-042493 → TD-TC-042493.step1.purchase.json, TD-TC-042493.step2.timeout-reversal.json<br>TC-042508 → TD-TC-042508.step1.purchase.json, TD-TC-042508.step2.reversal.json<br>TC-042511 → TD-TC-042511.step1.purchase.json, TD-TC-042511.step2.timeout-reversal.json<br>TC-042526 → TD-TC-042526.step1.purchase.json, TD-TC-042526.step2.reversal.json<br>TC-042529 → TD-TC-042529.step1.purchase.json, TD-TC-042529.step2.timeout-reversal.json<br>TC-042559 → TD-TC-042559.step1.auth-only.json, TD-TC-042559.step2.cancellation.json<br>TC-042561 → TD-TC-042561.step1.auth-only.json, TD-TC-042561.step2.completion.json<br>TC-042598 → TD-TC-042598.step1.auth-only.json, TD-TC-042598.step2.cancellation.json<br>TC-042600 → TD-TC-042600.step1.auth-only.json, TD-TC-042600.step2.completion.json<br>TC-042633 → TD-TC-042633.step1.auth-only.json, TD-TC-042633.step2.cancellation.json<br>TC-042635 → TD-TC-042635.step1.auth-only.json, TD-TC-042635.step2.completion.json<br>TC-042668 → TD-TC-042668.step1.auth-only.json, TD-TC-042668.step2.cancellation.json<br>TC-042670 → TD-TC-042670.step1.auth-only.json, TD-TC-042670.step2.completion.json<br>TC-042691 → TD-TC-042691.step1.return.json, TD-TC-042691.step2.void-return.json<br>TC-042700 → TD-TC-042700.step1.return.json, TD-TC-042700.step2.void-return.json<br>TC-042709 → TD-TC-042709.step1.return.json, TD-TC-042709.step2.void-return.json<br>TC-042718 → TD-TC-042718.step1.return.json, TD-TC-042718.step2.void-return.json<br>TC-042777 → TD-TC-042777.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042475** (BR75_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-042475.step1.purchase.json`, `TD-TC-042475.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-042475.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-042471`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)<br><br>**Recorded review:** `ab4ea66d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042471** (BR75_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-042471.step1.purchase.json`, `TD-TC-042471.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-042581`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.2.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br><br>**Conclusion:** Negative premise stated in ATL105<br><br>**Recorded review:** `03998420`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042581** (BR75_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Credit Union 24-FID Debit card (transaction not supported) → declined<br>**File:** `TD-TC-042581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective (Mail/Phone Reversal, Transaction Type C)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal sent on a Credit Union 24-FID Debit card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.2.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Negative premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-042469`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br><br>**Conclusion:** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)<br><br>**Recorded review:** `92d28dc8`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/credit_union_24_fid_debit/Credit_Union_24-FID_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-042469** (BR75_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-042469.step1.purchase.json`, `TD-TC-042469.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011 / 8011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test data: Card Type 011 is listed in Appendix E 2b as 'Debit checking' and fits this brand; the validator's only reason is 'not 020 (Credit)', which no ATL105 rule requires.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type (Appendix G) + Card Type 011 (Debit checking, Appendix E 2b)

</td>
</tr>
</tbody>
</table>
