# Run Set 30-11-2026: Defect Sheet (Visa Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/visa_credit/test_cases/test_cases.jsonl>) (844 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/visa_credit/test_data>) (1,437 files)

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

**Main:** `atl105-full-generated-ab40abe673`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `visa_credit:main:20261201-160325-5adfa7` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 843 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Visa_Credit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md>) · easy-read: [Visa_Credit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md>)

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

13-25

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

26-30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (5 results)

</td>
<td align="left" valign="top">

26-30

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

Generated from the finalized batch(es) `visa_credit@20261201-160325-5adfa7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**28 TCs** (Main)<br>TC-012860 → TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json<br>TC-012861 → TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json<br>TC-012883 → TD-TC-012883.step1.auth-only.json, TD-TC-012883.step2.completion.json, TD-TC-012883.step3.totals.json<br>TC-012884 → TD-TC-012884.step1.auth-only.json, TD-TC-012884.step2.totals.json<br>TC-012906 → TD-TC-012906.step1.auth-only.json, TD-TC-012906.step2.completion.json, TD-TC-012906.step3.totals.json<br>TC-012907 → TD-TC-012907.step1.auth-only.json, TD-TC-012907.step2.totals.json<br>TC-012926 → TD-TC-012926.step1.auth-only.json, TD-TC-012926.step2.completion.json, TD-TC-012926.step3.totals.json<br>TC-012927 → TD-TC-012927.step1.auth-only.json, TD-TC-012927.step2.totals.json<br>TC-012946 → TD-TC-012946.step1.auth-only.json, TD-TC-012946.step2.completion.json, TD-TC-012946.step3.totals.json<br>TC-012947 → TD-TC-012947.step1.auth-only.json, TD-TC-012947.step2.totals.json<br>TC-012966 → TD-TC-012966.step1.auth-only.json, TD-TC-012966.step2.completion.json, TD-TC-012966.step3.totals.json<br>TC-012967 → TD-TC-012967.step1.auth-only.json, TD-TC-012967.step2.totals.json<br>TC-012986 → TD-TC-012986.step1.auth-only.json, TD-TC-012986.step2.completion.json, TD-TC-012986.step3.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-013006 → TD-TC-013006.step1.auth-only.json, TD-TC-013006.step2.completion.json, TD-TC-013006.step3.totals.json<br>TC-013007 → TD-TC-013007.step1.auth-only.json, TD-TC-013007.step2.totals.json<br>TC-013020 → TD-TC-013020.step1.moto-auth-only.json, TD-TC-013020.step2.completion.json, TD-TC-013020.step3.totals.json<br>TC-013021 → TD-TC-013021.step1.moto-auth-only.json, TD-TC-013021.step2.totals.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json<br>TC-013056 → TD-TC-013056.step1.return.json, TD-TC-013056.step2.void-return.json, TD-TC-013056.step3.totals.json<br>TC-013065 → TD-TC-013065.step1.return.json, TD-TC-013065.step2.void-return.json, TD-TC-013065.step3.totals.json<br>TC-013074 → TD-TC-013074.step1.return.json, TD-TC-013074.step2.void-return.json, TD-TC-013074.step3.totals.json<br>TC-013083 → TD-TC-013083.step1.return.json, TD-TC-013083.step2.void-return.json, TD-TC-013083.step3.totals.json<br>TC-013091 → TD-TC-013091.step1.return.json, TD-TC-013091.step2.void-return.json, TD-TC-013091.step3.totals.json<br>TC-013099 → TD-TC-013099.step1.return.json, TD-TC-013099.step2.void-return.json, TD-TC-013099.step3.totals.json<br>TC-013107 → TD-TC-013107.step1.return.json, TD-TC-013107.step2.void-return.json, TD-TC-013107.step3.totals.json<br>TC-013115 → TD-TC-013115.step1.return.json, TD-TC-013115.step2.void-return.json, TD-TC-013115.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-012860.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`4832485946016689`**<br>• **Card Discretionary Block Data** = **`270720186596243`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`128601`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012860.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4832485946016689`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`128601`**<br>• **Approval Number** = **`NYENTG`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-012860.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`TNX1O98R`**<br>• **Software Version** = **`SP9BQ01Q`**<br>• **Firmware Version** = **`CYHYW0EM`**<br>• **Sequence Number** = **`128602`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-012860.step3.totals.json line 5](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**265 TCs** (Main)<br>TC-012482 → TD-TC-012482.step1.purchase.json, TD-TC-012482.step2.reversal.json<br>TC-012483 → TD-TC-012483.step1.purchase.json, TD-TC-012483.step2.timeout-reversal.json<br>TC-012484 → TD-TC-012484.step1.purchase.json, TD-TC-012484.step2.timeout-reversal.json<br>TC-012491 → TD-TC-012491.step1.purchase.json, TD-TC-012491.step2.timeout-reversal.json, TD-TC-012491.step3.timeout-reversal.json<br>TC-012492 → TD-TC-012492.step1.purchase.json, TD-TC-012492.step2.timeout-reversal.json<br>TC-012526 → TD-TC-012526.step1.purchase.json, TD-TC-012526.step2.reversal.json<br>TC-012527 → TD-TC-012527.step1.purchase.json, TD-TC-012527.step2.reversal.json<br>TC-012528 → TD-TC-012528.step1.purchase.json, TD-TC-012528.step2.timeout-reversal.json<br>TC-012529 → TD-TC-012529.step1.purchase.json, TD-TC-012529.step2.timeout-reversal.json<br>TC-012537 → TD-TC-012537.step1.purchase.json, TD-TC-012537.step2.timeout-reversal.json, TD-TC-012537.step3.timeout-reversal.json<br>TC-012538 → TD-TC-012538.step1.purchase.json, TD-TC-012538.step2.timeout-reversal.json<br>TC-012551 → TD-TC-012551.json<br>TC-012570 → TD-TC-012570.step1.purchase.json, TD-TC-012570.step2.reversal.json<br>TC-012571 → TD-TC-012571.step1.purchase.json, TD-TC-012571.step2.reversal.json<br>TC-012572 → TD-TC-012572.step1.purchase.json, TD-TC-012572.step2.timeout-reversal.json<br>TC-012573 → TD-TC-012573.step1.purchase.json, TD-TC-012573.step2.timeout-reversal.json<br>TC-012581 → TD-TC-012581.step1.purchase.json, TD-TC-012581.step2.timeout-reversal.json, TD-TC-012581.step3.timeout-reversal.json<br>TC-012582 → TD-TC-012582.step1.purchase.json, TD-TC-012582.step2.timeout-reversal.json<br>TC-012593 → TD-TC-012593.json<br>TC-012595 → TD-TC-012595.json<br>TC-012596 → TD-TC-012596.json<br>TC-012597 → TD-TC-012597.json<br>TC-012621 → TD-TC-012621.step1.purchase.json, TD-TC-012621.step2.reversal.json<br>TC-012622 → TD-TC-012622.step1.purchase.json, TD-TC-012622.step2.reversal.json<br>TC-012623 → TD-TC-012623.step1.purchase.json, TD-TC-012623.step2.timeout-reversal.json<br>TC-012624 → TD-TC-012624.step1.purchase.json, TD-TC-012624.step2.timeout-reversal.json<br>TC-012631 → TD-TC-012631.step1.purchase.json, TD-TC-012631.step2.timeout-reversal.json, TD-TC-012631.step3.timeout-reversal.json<br>TC-012632 → TD-TC-012632.step1.purchase.json, TD-TC-012632.step2.timeout-reversal.json<br>TC-012643 → TD-TC-012643.json<br>TC-012660 → TD-TC-012660.step1.purchase.json, TD-TC-012660.step2.reversal.json<br>TC-012661 → TD-TC-012661.step1.purchase.json, TD-TC-012661.step2.reversal.json<br>TC-012662 → TD-TC-012662.step1.purchase.json, TD-TC-012662.step2.timeout-reversal.json<br>TC-012663 → TD-TC-012663.step1.purchase.json, TD-TC-012663.step2.timeout-reversal.json<br>TC-012671 → TD-TC-012671.step1.purchase.json, TD-TC-012671.step2.timeout-reversal.json, TD-TC-012671.step3.timeout-reversal.json<br>TC-012672 → TD-TC-012672.step1.purchase.json, TD-TC-012672.step2.timeout-reversal.json<br>TC-012683 → TD-TC-012683.json<br>TC-012702 → TD-TC-012702.step1.purchase.json, TD-TC-012702.step2.reversal.json<br>TC-012703 → TD-TC-012703.step1.purchase.json, TD-TC-012703.step2.reversal.json<br>TC-012704 → TD-TC-012704.step1.purchase.json, TD-TC-012704.step2.timeout-reversal.json<br>TC-012705 → TD-TC-012705.step1.purchase.json, TD-TC-012705.step2.timeout-reversal.json<br>TC-012712 → TD-TC-012712.step1.purchase.json, TD-TC-012712.step2.timeout-reversal.json, TD-TC-012712.step3.timeout-reversal.json<br>TC-012713 → TD-TC-012713.step1.purchase.json, TD-TC-012713.step2.timeout-reversal.json<br>TC-012724 → TD-TC-012724.json<br>TC-012742 → TD-TC-012742.step1.purchase.json, TD-TC-012742.step2.reversal.json<br>TC-012743 → TD-TC-012743.step1.purchase.json, TD-TC-012743.step2.reversal.json<br>TC-012744 → TD-TC-012744.step1.purchase.json, TD-TC-012744.step2.timeout-reversal.json<br>TC-012745 → TD-TC-012745.step1.purchase.json, TD-TC-012745.step2.timeout-reversal.json<br>TC-012753 → TD-TC-012753.step1.purchase.json, TD-TC-012753.step2.timeout-reversal.json, TD-TC-012753.step3.timeout-reversal.json<br>TC-012754 → TD-TC-012754.step1.purchase.json, TD-TC-012754.step2.timeout-reversal.json<br>TC-012765 → TD-TC-012765.json<br>TC-012788 → TD-TC-012788.step1.purchase.json, TD-TC-012788.step2.reversal.json<br>TC-012789 → TD-TC-012789.step1.purchase.json, TD-TC-012789.step2.reversal.json<br>TC-012790 → TD-TC-012790.step1.purchase.json, TD-TC-012790.step2.timeout-reversal.json<br>TC-012791 → TD-TC-012791.step1.purchase.json, TD-TC-012791.step2.timeout-reversal.json<br>TC-012798 → TD-TC-012798.step1.purchase.json, TD-TC-012798.step2.timeout-reversal.json, TD-TC-012798.step3.timeout-reversal.json<br>TC-012799 → TD-TC-012799.step1.purchase.json, TD-TC-012799.step2.timeout-reversal.json<br>TC-012810 → TD-TC-012810.json<br>TC-012814 → TD-TC-012814.step1.moto-purchase.json, TD-TC-012814.step2.moto-reversal.json<br>TC-012815 → TD-TC-012815.step1.moto-purchase.json, TD-TC-012815.step2.moto-reversal.json<br>TC-012816 → TD-TC-012816.step1.moto-purchase.json, TD-TC-012816.step2.timeout-reversal.json<br>TC-012817 → TD-TC-012817.step1.moto-purchase.json, TD-TC-012817.step2.timeout-reversal.json<br>TC-012821 → TD-TC-012821.step1.moto-purchase.json, TD-TC-012821.step2.moto-reversal.json, TD-TC-012821.step3.moto-reversal.json<br>TC-012822 → TD-TC-012822.step1.moto-purchase.json, TD-TC-012822.step2.timeout-reversal.json, TD-TC-012822.step3.timeout-reversal.json<br>TC-012826 → TD-TC-012826.json<br>TC-012828 → TD-TC-012828.step1.moto-purchase.json, TD-TC-012828.step2.moto-reversal.json<br>TC-012829 → TD-TC-012829.step1.moto-purchase.json, TD-TC-012829.step2.moto-reversal.json<br>TC-012830 → TD-TC-012830.step1.moto-purchase.json, TD-TC-012830.step2.timeout-reversal.json<br>TC-012831 → TD-TC-012831.step1.moto-purchase.json, TD-TC-012831.step2.timeout-reversal.json<br>TC-012835 → TD-TC-012835.step1.moto-purchase.json, TD-TC-012835.step2.moto-reversal.json, TD-TC-012835.step3.moto-reversal.json<br>TC-012836 → TD-TC-012836.step1.moto-purchase.json, TD-TC-012836.step2.timeout-reversal.json, TD-TC-012836.step3.timeout-reversal.json<br>TC-012840 → TD-TC-012840.json<br>TC-012843 → TD-TC-012843.step1.auth-only.json, TD-TC-012843.step2.cancellation.json<br>TC-012844 → TD-TC-012844.step1.auth-only.json, TD-TC-012844.step2.cancellation.json<br>TC-012845 → TD-TC-012845.step1.auth-only.json, TD-TC-012845.step2.completion.json<br>TC-012846 → TD-TC-012846.step1.auth-only.json, TD-TC-012846.step2.completion.json<br>TC-012857 → TD-TC-012857.step1.auth-only.json, TD-TC-012857.step2.cancellation.json, TD-TC-012857.step3.cancellation.json<br>TC-012863 → TD-TC-012863.step1.auth-only.json, TD-TC-012863.step2.completion.json<br>TC-012864 → TD-TC-012864.json<br>TC-012866 → TD-TC-012866.step1.auth-only.json, TD-TC-012866.step2.cancellation.json<br>TC-012867 → TD-TC-012867.step1.auth-only.json, TD-TC-012867.step2.cancellation.json<br>TC-012868 → TD-TC-012868.step1.auth-only.json, TD-TC-012868.step2.completion.json<br>TC-012869 → TD-TC-012869.step1.auth-only.json, TD-TC-012869.step2.completion.json<br>TC-012880 → TD-TC-012880.step1.auth-only.json, TD-TC-012880.step2.cancellation.json, TD-TC-012880.step3.cancellation.json<br>TC-012886 → TD-TC-012886.step1.auth-only.json, TD-TC-012886.step2.completion.json<br>TC-012887 → TD-TC-012887.json<br>TC-012891 → TD-TC-012891.step1.auth-only.json, TD-TC-012891.step2.cancellation.json<br>TC-012892 → TD-TC-012892.step1.auth-only.json, TD-TC-012892.step2.cancellation.json<br>TC-012893 → TD-TC-012893.step1.auth-only.json, TD-TC-012893.step2.completion.json<br>TC-012894 → TD-TC-012894.step1.auth-only.json, TD-TC-012894.step2.completion.json<br>TC-012903 → TD-TC-012903.step1.auth-only.json, TD-TC-012903.step2.cancellation.json, TD-TC-012903.step3.cancellation.json<br>TC-012908 → TD-TC-012908.step1.auth-only.json, TD-TC-012908.step2.completion.json<br>TC-012909 → TD-TC-012909.json<br>TC-012911 → TD-TC-012911.step1.auth-only.json, TD-TC-012911.step2.cancellation.json<br>TC-012912 → TD-TC-012912.step1.auth-only.json, TD-TC-012912.step2.cancellation.json<br>TC-012913 → TD-TC-012913.step1.auth-only.json, TD-TC-012913.step2.completion.json<br>TC-012914 → TD-TC-012914.step1.auth-only.json, TD-TC-012914.step2.completion.json<br>TC-012923 → TD-TC-012923.step1.auth-only.json, TD-TC-012923.step2.cancellation.json, TD-TC-012923.step3.cancellation.json<br>TC-012928 → TD-TC-012928.step1.auth-only.json, TD-TC-012928.step2.completion.json<br>TC-012929 → TD-TC-012929.json<br>TC-012931 → TD-TC-012931.step1.auth-only.json, TD-TC-012931.step2.cancellation.json<br>TC-012932 → TD-TC-012932.step1.auth-only.json, TD-TC-012932.step2.cancellation.json<br>TC-012933 → TD-TC-012933.step1.auth-only.json, TD-TC-012933.step2.completion.json<br>TC-012934 → TD-TC-012934.step1.auth-only.json, TD-TC-012934.step2.completion.json<br>TC-012943 → TD-TC-012943.step1.auth-only.json, TD-TC-012943.step2.cancellation.json, TD-TC-012943.step3.cancellation.json<br>TC-012948 → TD-TC-012948.step1.auth-only.json, TD-TC-012948.step2.completion.json<br>TC-012949 → TD-TC-012949.json<br>TC-012951 → TD-TC-012951.step1.auth-only.json, TD-TC-012951.step2.cancellation.json<br>TC-012952 → TD-TC-012952.step1.auth-only.json, TD-TC-012952.step2.cancellation.json<br>TC-012953 → TD-TC-012953.step1.auth-only.json, TD-TC-012953.step2.completion.json<br>TC-012954 → TD-TC-012954.step1.auth-only.json, TD-TC-012954.step2.completion.json<br>TC-012963 → TD-TC-012963.step1.auth-only.json, TD-TC-012963.step2.cancellation.json, TD-TC-012963.step3.cancellation.json<br>TC-012968 → TD-TC-012968.step1.auth-only.json, TD-TC-012968.step2.completion.json<br>TC-012969 → TD-TC-012969.json<br>TC-012971 → TD-TC-012971.step1.auth-only.json, TD-TC-012971.step2.cancellation.json<br>TC-012972 → TD-TC-012972.step1.auth-only.json, TD-TC-012972.step2.cancellation.json<br>TC-012973 → TD-TC-012973.step1.auth-only.json, TD-TC-012973.step2.completion.json<br>TC-012974 → TD-TC-012974.step1.auth-only.json, TD-TC-012974.step2.completion.json<br>TC-012983 → TD-TC-012983.step1.auth-only.json, TD-TC-012983.step2.cancellation.json, TD-TC-012983.step3.cancellation.json<br>TC-012988 → TD-TC-012988.step1.auth-only.json, TD-TC-012988.step2.completion.json<br>TC-012989 → TD-TC-012989.json<br>TC-012991 → TD-TC-012991.step1.auth-only.json, TD-TC-012991.step2.cancellation.json<br>TC-012992 → TD-TC-012992.step1.auth-only.json, TD-TC-012992.step2.cancellation.json<br>TC-012993 → TD-TC-012993.step1.auth-only.json, TD-TC-012993.step2.completion.json<br>TC-012994 → TD-TC-012994.step1.auth-only.json, TD-TC-012994.step2.completion.json<br>TC-013003 → TD-TC-013003.step1.auth-only.json, TD-TC-013003.step2.cancellation.json, TD-TC-013003.step3.cancellation.json<br>TC-013008 → TD-TC-013008.step1.auth-only.json, TD-TC-013008.step2.completion.json<br>TC-013009 → TD-TC-013009.json<br>TC-013011 → TD-TC-013011.step1.moto-auth-only.json, TD-TC-013011.step2.cancellation.json<br>TC-013012 → TD-TC-013012.step1.moto-auth-only.json, TD-TC-013012.step2.cancellation.json<br>TC-013013 → TD-TC-013013.step1.moto-auth-only.json, TD-TC-013013.step2.completion.json<br>TC-013014 → TD-TC-013014.step1.moto-auth-only.json, TD-TC-013014.step2.completion.json<br>TC-013017 → TD-TC-013017.step1.moto-auth-only.json, TD-TC-013017.step2.cancellation.json, TD-TC-013017.step3.cancellation.json<br>TC-013022 → TD-TC-013022.step1.moto-auth-only.json, TD-TC-013022.step2.completion.json<br>TC-013023 → TD-TC-013023.json<br>TC-013030 → TD-TC-013030.json<br>TC-013031 → TD-TC-013031.json<br>TC-013032 → TD-TC-013032.json<br>TC-013033 → TD-TC-013033.json<br>TC-013034 → TD-TC-013034.json<br>TC-013035 → TD-TC-013035.json<br>TC-013037 → TD-TC-013037.step1.moto-auth-only.json, TD-TC-013037.step2.cancellation.json<br>TC-013038 → TD-TC-013038.step1.moto-auth-only.json, TD-TC-013038.step2.cancellation.json<br>TC-013039 → TD-TC-013039.step1.moto-auth-only.json, TD-TC-013039.step2.completion.json<br>TC-013040 → TD-TC-013040.step1.moto-auth-only.json, TD-TC-013040.step2.completion.json<br>TC-013043 → TD-TC-013043.step1.moto-auth-only.json, TD-TC-013043.step2.cancellation.json, TD-TC-013043.step3.cancellation.json<br>TC-013048 → TD-TC-013048.step1.moto-auth-only.json, TD-TC-013048.step2.completion.json<br>TC-013049 → TD-TC-013049.json<br>TC-013052 → TD-TC-013052.step1.return.json, TD-TC-013052.step2.void-return.json<br>TC-013053 → TD-TC-013053.step1.return.json, TD-TC-013053.step2.void-return.json<br>TC-013055 → TD-TC-013055.step1.return.json, TD-TC-013055.step2.void-return.json, TD-TC-013055.step3.void-return.json<br>TC-013059 → TD-TC-013059.json<br>TC-013061 → TD-TC-013061.step1.return.json, TD-TC-013061.step2.void-return.json<br>TC-013062 → TD-TC-013062.step1.return.json, TD-TC-013062.step2.void-return.json<br>TC-013064 → TD-TC-013064.step1.return.json, TD-TC-013064.step2.void-return.json, TD-TC-013064.step3.void-return.json<br>TC-013068 → TD-TC-013068.json<br>TC-013070 → TD-TC-013070.step1.return.json, TD-TC-013070.step2.void-return.json<br>TC-013071 → TD-TC-013071.step1.return.json, TD-TC-013071.step2.void-return.json<br>TC-013073 → TD-TC-013073.step1.return.json, TD-TC-013073.step2.void-return.json, TD-TC-013073.step3.void-return.json<br>TC-013076 → TD-TC-013076.json<br>TC-013079 → TD-TC-013079.step1.return.json, TD-TC-013079.step2.void-return.json<br>TC-013080 → TD-TC-013080.step1.return.json, TD-TC-013080.step2.void-return.json<br>TC-013082 → TD-TC-013082.step1.return.json, TD-TC-013082.step2.void-return.json, TD-TC-013082.step3.void-return.json<br>TC-013085 → TD-TC-013085.json<br>TC-013087 → TD-TC-013087.step1.return.json, TD-TC-013087.step2.void-return.json<br>TC-013088 → TD-TC-013088.step1.return.json, TD-TC-013088.step2.void-return.json<br>TC-013090 → TD-TC-013090.step1.return.json, TD-TC-013090.step2.void-return.json, TD-TC-013090.step3.void-return.json<br>TC-013093 → TD-TC-013093.json<br>TC-013095 → TD-TC-013095.step1.return.json, TD-TC-013095.step2.void-return.json<br>TC-013096 → TD-TC-013096.step1.return.json, TD-TC-013096.step2.void-return.json<br>TC-013098 → TD-TC-013098.step1.return.json, TD-TC-013098.step2.void-return.json, TD-TC-013098.step3.void-return.json<br>TC-013101 → TD-TC-013101.json<br>TC-013103 → TD-TC-013103.step1.return.json, TD-TC-013103.step2.void-return.json<br>TC-013104 → TD-TC-013104.step1.return.json, TD-TC-013104.step2.void-return.json<br>TC-013106 → TD-TC-013106.step1.return.json, TD-TC-013106.step2.void-return.json, TD-TC-013106.step3.void-return.json<br>TC-013109 → TD-TC-013109.json<br>TC-013111 → TD-TC-013111.step1.return.json, TD-TC-013111.step2.void-return.json<br>TC-013112 → TD-TC-013112.step1.return.json, TD-TC-013112.step2.void-return.json<br>TC-013114 → TD-TC-013114.step1.return.json, TD-TC-013114.step2.void-return.json, TD-TC-013114.step3.void-return.json<br>TC-013117 → TD-TC-013117.json<br>TC-013121 → TD-TC-013121.json<br>TC-013125 → TD-TC-013125.json<br>TC-013128 → TD-TC-013128.json<br>TC-013131 → TD-TC-013131.json<br>TC-013134 → TD-TC-013134.json<br>TC-013137 → TD-TC-013137.json<br>TC-013140 → TD-TC-013140.json<br>TC-013143 → TD-TC-013143.json<br>TC-013145 → TD-TC-013145.json<br>TC-013147 → TD-TC-013147.json<br>TC-013149 → TD-TC-013149.json<br>TC-013151 → TD-TC-013151.json<br>TC-013153 → TD-TC-013153.json<br>TC-013155 → TD-TC-013155.json<br>TC-013157 → TD-TC-013157.json<br>TC-013159 → TD-TC-013159.json<br>TC-013161 → TD-TC-013161.json<br>TC-013163 → TD-TC-013163.json<br>TC-013165 → TD-TC-013165.json<br>TC-013167 → TD-TC-013167.json<br>TC-013169 → TD-TC-013169.json<br>TC-013171 → TD-TC-013171.json<br>TC-013173 → TD-TC-013173.step1.purchase.json, TD-TC-013173.step2.reversal.json, TD-TC-013173.step3.reversal.json<br>TC-013175 → TD-TC-013175.json<br>TC-013177 → TD-TC-013177.step1.purchase.json, TD-TC-013177.step2.reversal.json, TD-TC-013177.step3.reversal.json<br>TC-013179 → TD-TC-013179.json<br>TC-013181 → TD-TC-013181.step1.purchase.json, TD-TC-013181.step2.reversal.json, TD-TC-013181.step3.reversal.json<br>TC-013182 → TD-TC-013182.json<br>TC-013184 → TD-TC-013184.step1.purchase.json, TD-TC-013184.step2.reversal.json, TD-TC-013184.step3.reversal.json<br>TC-013185 → TD-TC-013185.json<br>TC-013187 → TD-TC-013187.step1.purchase.json, TD-TC-013187.step2.reversal.json, TD-TC-013187.step3.reversal.json<br>TC-013188 → TD-TC-013188.json<br>TC-013190 → TD-TC-013190.step1.purchase.json, TD-TC-013190.step2.reversal.json, TD-TC-013190.step3.reversal.json<br>TC-013191 → TD-TC-013191.json<br>TC-013193 → TD-TC-013193.step1.purchase.json, TD-TC-013193.step2.reversal.json, TD-TC-013193.step3.reversal.json<br>TC-013194 → TD-TC-013194.json<br>TC-013196 → TD-TC-013196.json<br>TC-013198 → TD-TC-013198.json<br>TC-013200 → TD-TC-013200.json<br>TC-013202 → TD-TC-013202.json<br>TC-013204 → TD-TC-013204.json<br>TC-013206 → TD-TC-013206.json<br>TC-013208 → TD-TC-013208.json<br>TC-013218 → TD-TC-013218.step1.purchase.json, TD-TC-013218.step2.timeout-reversal.json, TD-TC-013218.step3.timeout-reversal.json<br>TC-013219 → TD-TC-013219.step1.purchase.json, TD-TC-013219.step2.timeout-reversal.json<br>TC-013221 → TD-TC-013221.json<br>TC-013224 → TD-TC-013224.step1.purchase.json, TD-TC-013224.step2.timeout-reversal.json, TD-TC-013224.step3.timeout-reversal.json<br>TC-013225 → TD-TC-013225.step1.purchase.json, TD-TC-013225.step2.timeout-reversal.json<br>TC-013227 → TD-TC-013227.json<br>TC-013230 → TD-TC-013230.step1.purchase.json, TD-TC-013230.step2.timeout-reversal.json, TD-TC-013230.step3.timeout-reversal.json<br>TC-013231 → TD-TC-013231.step1.purchase.json, TD-TC-013231.step2.timeout-reversal.json<br>TC-013232 → TD-TC-013232.json<br>TC-013235 → TD-TC-013235.step1.purchase.json, TD-TC-013235.step2.timeout-reversal.json, TD-TC-013235.step3.timeout-reversal.json<br>TC-013236 → TD-TC-013236.step1.purchase.json, TD-TC-013236.step2.timeout-reversal.json<br>TC-013237 → TD-TC-013237.json<br>TC-013240 → TD-TC-013240.step1.purchase.json, TD-TC-013240.step2.timeout-reversal.json, TD-TC-013240.step3.timeout-reversal.json<br>TC-013241 → TD-TC-013241.step1.purchase.json, TD-TC-013241.step2.timeout-reversal.json<br>TC-013242 → TD-TC-013242.json<br>TC-013253 → TD-TC-013253.step1.auth-only.json, TD-TC-013253.step2.cancellation.json, TD-TC-013253.step3.cancellation.json<br>TC-013254 → TD-TC-013254.json<br>TC-013265 → TD-TC-013265.step1.auth-only.json, TD-TC-013265.step2.cancellation.json, TD-TC-013265.step3.cancellation.json<br>TC-013266 → TD-TC-013266.json<br>TC-013277 → TD-TC-013277.step1.auth-only.json, TD-TC-013277.step2.cancellation.json, TD-TC-013277.step3.cancellation.json<br>TC-013278 → TD-TC-013278.json<br>TC-013287 → TD-TC-013287.step1.auth-only.json, TD-TC-013287.step2.cancellation.json, TD-TC-013287.step3.cancellation.json<br>TC-013288 → TD-TC-013288.json<br>TC-013297 → TD-TC-013297.step1.auth-only.json, TD-TC-013297.step2.cancellation.json, TD-TC-013297.step3.cancellation.json<br>TC-013298 → TD-TC-013298.json<br>TC-013302 → TD-TC-013302.step1.purchase.json, TD-TC-013302.step2.timeout-reversal.json, TD-TC-013302.step3.timeout-reversal.json<br>TC-013303 → TD-TC-013303.step1.purchase.json, TD-TC-013303.step2.timeout-reversal.json<br>TC-013308 → TD-TC-013308.step1.purchase.json, TD-TC-013308.step2.timeout-reversal.json, TD-TC-013308.step3.timeout-reversal.json<br>TC-013309 → TD-TC-013309.step1.purchase.json, TD-TC-013309.step2.timeout-reversal.json<br>TC-013313 → TD-TC-013313.step1.purchase.json, TD-TC-013313.step2.timeout-reversal.json, TD-TC-013313.step3.timeout-reversal.json<br>TC-013314 → TD-TC-013314.step1.purchase.json, TD-TC-013314.step2.timeout-reversal.json<br>TC-013317 → TD-TC-013317.step1.purchase.json, TD-TC-013317.step2.timeout-reversal.json, TD-TC-013317.step3.timeout-reversal.json<br>TC-013318 → TD-TC-013318.step1.purchase.json, TD-TC-013318.step2.timeout-reversal.json<br>TC-013321 → TD-TC-013321.step1.purchase.json, TD-TC-013321.step2.timeout-reversal.json, TD-TC-013321.step3.timeout-reversal.json<br>TC-013322 → TD-TC-013322.step1.purchase.json, TD-TC-013322.step2.timeout-reversal.json<br>TC-013337 → TD-TC-013337.json<br>TC-013338 → TD-TC-013338.json<br>TC-013340 → TD-TC-013340.json<br>TC-013342 → TD-TC-013342.json<br>TC-013343 → TD-TC-013343.json<br>TC-013344 → TD-TC-013344.json<br>TC-013346 → TD-TC-013346.json<br>TC-013347 → TD-TC-013347.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Account Number is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '4301405462589788' has BIN 430140, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-012507.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012482** (BR2_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-012482.step1.purchase.json`, `TD-TC-012482.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012482.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4301405462589788`** ⚠️<br>• **Card Discretionary Block Data** = **`270520180965413`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012482.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4301405462589788`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124821`**<br>• **Approval Number** = **`PH22FE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '4301405462589788' has BIN 430140, which is not in the MasterCard range. ⚠️<br>• **Actual** = `4301405462589788` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-012482.step1.purchase.json line 14](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012482.step1.purchase.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-012742 → TD-TC-012742.step1.purchase.json, TD-TC-012742.step2.reversal.json<br>TC-012743 → TD-TC-012743.step1.purchase.json, TD-TC-012743.step2.reversal.json<br>TC-012744 → TD-TC-012744.step1.purchase.json, TD-TC-012744.step2.timeout-reversal.json<br>TC-012745 → TD-TC-012745.step1.purchase.json, TD-TC-012745.step2.timeout-reversal.json<br>TC-012753 → TD-TC-012753.step1.purchase.json, TD-TC-012753.step2.timeout-reversal.json, TD-TC-012753.step3.timeout-reversal.json<br>TC-012754 → TD-TC-012754.step1.purchase.json, TD-TC-012754.step2.timeout-reversal.json<br>TC-012765 → TD-TC-012765.json<br>TC-012828 → TD-TC-012828.step1.moto-purchase.json, TD-TC-012828.step2.moto-reversal.json<br>TC-012829 → TD-TC-012829.step1.moto-purchase.json, TD-TC-012829.step2.moto-reversal.json<br>TC-012830 → TD-TC-012830.step1.moto-purchase.json, TD-TC-012830.step2.timeout-reversal.json<br>TC-012831 → TD-TC-012831.step1.moto-purchase.json, TD-TC-012831.step2.timeout-reversal.json<br>TC-012835 → TD-TC-012835.step1.moto-purchase.json, TD-TC-012835.step2.moto-reversal.json, TD-TC-012835.step3.moto-reversal.json<br>TC-012836 → TD-TC-012836.step1.moto-purchase.json, TD-TC-012836.step2.timeout-reversal.json, TD-TC-012836.step3.timeout-reversal.json<br>TC-012840 → TD-TC-012840.json<br>TC-012971 → TD-TC-012971.step1.auth-only.json, TD-TC-012971.step2.cancellation.json<br>TC-012972 → TD-TC-012972.step1.auth-only.json, TD-TC-012972.step2.cancellation.json<br>TC-012973 → TD-TC-012973.step1.auth-only.json, TD-TC-012973.step2.completion.json<br>TC-012974 → TD-TC-012974.step1.auth-only.json, TD-TC-012974.step2.completion.json<br>TC-012983 → TD-TC-012983.step1.auth-only.json, TD-TC-012983.step2.cancellation.json, TD-TC-012983.step3.cancellation.json<br>TC-012988 → TD-TC-012988.step1.auth-only.json, TD-TC-012988.step2.completion.json<br>TC-012989 → TD-TC-012989.json<br>TC-013037 → TD-TC-013037.step1.moto-auth-only.json, TD-TC-013037.step2.cancellation.json<br>TC-013038 → TD-TC-013038.step1.moto-auth-only.json, TD-TC-013038.step2.cancellation.json<br>TC-013039 → TD-TC-013039.step1.moto-auth-only.json, TD-TC-013039.step2.completion.json<br>TC-013040 → TD-TC-013040.step1.moto-auth-only.json, TD-TC-013040.step2.completion.json<br>TC-013043 → TD-TC-013043.step1.moto-auth-only.json, TD-TC-013043.step2.cancellation.json, TD-TC-013043.step3.cancellation.json<br>TC-013048 → TD-TC-013048.step1.moto-auth-only.json, TD-TC-013048.step2.completion.json<br>TC-013049 → TD-TC-013049.json<br>TC-013103 → TD-TC-013103.step1.return.json, TD-TC-013103.step2.void-return.json<br>TC-013104 → TD-TC-013104.step1.return.json, TD-TC-013104.step2.void-return.json<br>TC-013106 → TD-TC-013106.step1.return.json, TD-TC-013106.step2.void-return.json, TD-TC-013106.step3.void-return.json<br>TC-013109 → TD-TC-013109.json<br>TC-013140 → TD-TC-013140.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012742** (BR2_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012742.step1.purchase.json`, `TD-TC-012742.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012742.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4188448142601316`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`127421`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-012742.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4188448142601316`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`4MWKUH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-012742.step1.purchase.json line 27](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013343 → TD-TC-013343.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013343** (BR2_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-013343.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br>• **Account Number** = **`4503747657183513`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Pump Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-013343.json line 35](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-013343.json#L35>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013344 → TD-TC-013344.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1227' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013343.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013344** (BR2_TS174_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined"*<br>**Goal:** Required field Prompt Code sent empty<br>**File:** `TD-TC-013344.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `070`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br>• **Account Number** = **`4222412468453395`**<br>• **Card Discretionary Block Data** = **`1227`** ⚠️<br>• **Pump Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133441`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 5: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '1227' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1227` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-013344.json line 12](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-013344.json#L12>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**574 TCs** (Main)<br>TC-012466 → TD-TC-012466.json<br>TC-012467 → TD-TC-012467.json<br>TC-012468 → TD-TC-012468.json<br>TC-012469 → TD-TC-012469.json<br>TC-012470 → TD-TC-012470.json<br>TC-012471 → TD-TC-012471.json<br>TC-012472 → TD-TC-012472.json<br>TC-012473 → TD-TC-012473.json<br>TC-012474 → TD-TC-012474.json<br>TC-012475 → TD-TC-012475.json<br>TC-012476 → TD-TC-012476.json<br>TC-012477 → TD-TC-012477.json<br>TC-012478 → TD-TC-012478.json<br>TC-012479 → TD-TC-012479.json<br>TC-012480 → TD-TC-012480.json<br>TC-012485 → TD-TC-012485.json<br>TC-012486 → TD-TC-012486.json<br>TC-012487 → TD-TC-012487.step1.purchase.json, TD-TC-012487.step2.reversal.json<br>TC-012488 → TD-TC-012488.step1.purchase.json, TD-TC-012488.step2.timeout-reversal.json<br>TC-012489 → TD-TC-012489.step1.purchase.json, TD-TC-012489.step2.void.json<br>TC-012490 → TD-TC-012490.step1.purchase.json, TD-TC-012490.step2.split-tender.json<br>TC-012493 → TD-TC-012493.step1.purchase.json, TD-TC-012493.step2.timeout-reversal.json<br>TC-012494 → TD-TC-012494.step1.purchase.json, TD-TC-012494.step2.timeout-reversal.json<br>TC-012495 → TD-TC-012495.step1.purchase.json, TD-TC-012495.step2.timeout-reversal.json<br>TC-012496 → TD-TC-012496.step1.purchase.json, TD-TC-012496.step2.timeout-reversal.json, TD-TC-012496.step3.timeout-reversal.json, TD-TC-012496.step4.timeout-reversal.json<br>TC-012497 → TD-TC-012497.step1.purchase.json, TD-TC-012497.step2.reversal.json, TD-TC-012497.step3.totals.json<br>TC-012498 → TD-TC-012498.step1.purchase.json, TD-TC-012498.step2.totals.json<br>TC-012499 → TD-TC-012499.json<br>TC-012500 → TD-TC-012500.json<br>TC-012501 → TD-TC-012501.json<br>TC-012502 → TD-TC-012502.json<br>TC-012503 → TD-TC-012503.json<br>TC-012504 → TD-TC-012504.json<br>TC-012505 → TD-TC-012505.json<br>TC-012506 → TD-TC-012506.json<br>TC-012508 → TD-TC-012508.json<br>TC-012509 → TD-TC-012509.json<br>TC-012510 → TD-TC-012510.json<br>TC-012511 → TD-TC-012511.json<br>TC-012512 → TD-TC-012512.json<br>TC-012513 → TD-TC-012513.json<br>TC-012514 → TD-TC-012514.json<br>TC-012515 → TD-TC-012515.json<br>TC-012516 → TD-TC-012516.json<br>TC-012517 → TD-TC-012517.json<br>TC-012518 → TD-TC-012518.json<br>TC-012519 → TD-TC-012519.json<br>TC-012520 → TD-TC-012520.json<br>TC-012521 → TD-TC-012521.json<br>TC-012522 → TD-TC-012522.json<br>TC-012523 → TD-TC-012523.json<br>TC-012524 → TD-TC-012524.json<br>TC-012525 → TD-TC-012525.json<br>TC-012530 → TD-TC-012530.json<br>TC-012531 → TD-TC-012531.json<br>TC-012532 → TD-TC-012532.json<br>TC-012533 → TD-TC-012533.step1.purchase.json, TD-TC-012533.step2.reversal.json<br>TC-012534 → TD-TC-012534.step1.purchase.json, TD-TC-012534.step2.timeout-reversal.json<br>TC-012535 → TD-TC-012535.step1.purchase.json, TD-TC-012535.step2.void.json<br>TC-012536 → TD-TC-012536.step1.purchase.json, TD-TC-012536.step2.split-tender.json<br>TC-012539 → TD-TC-012539.step1.purchase.json, TD-TC-012539.step2.timeout-reversal.json<br>TC-012540 → TD-TC-012540.step1.purchase.json, TD-TC-012540.step2.timeout-reversal.json<br>TC-012541 → TD-TC-012541.step1.purchase.json, TD-TC-012541.step2.timeout-reversal.json<br>TC-012542 → TD-TC-012542.step1.purchase.json, TD-TC-012542.step2.timeout-reversal.json, TD-TC-012542.step3.timeout-reversal.json, TD-TC-012542.step4.timeout-reversal.json<br>TC-012543 → TD-TC-012543.step1.purchase.json, TD-TC-012543.step2.reversal.json, TD-TC-012543.step3.totals.json<br>TC-012544 → TD-TC-012544.step1.purchase.json, TD-TC-012544.step2.totals.json<br>TC-012545 → TD-TC-012545.json<br>TC-012546 → TD-TC-012546.json<br>TC-012547 → TD-TC-012547.json<br>TC-012548 → TD-TC-012548.json<br>TC-012549 → TD-TC-012549.json<br>TC-012550 → TD-TC-012550.json<br>TC-012552 → TD-TC-012552.json<br>TC-012553 → TD-TC-012553.json<br>TC-012554 → TD-TC-012554.step1.purchase.json, TD-TC-012554.step2.reversal.json<br>TC-012555 → TD-TC-012555.json<br>TC-012557 → TD-TC-012557.json<br>TC-012558 → TD-TC-012558.json<br>TC-012559 → TD-TC-012559.json<br>TC-012560 → TD-TC-012560.json<br>TC-012562 → TD-TC-012562.json<br>TC-012563 → TD-TC-012563.json<br>TC-012564 → TD-TC-012564.json<br>TC-012565 → TD-TC-012565.json<br>TC-012566 → TD-TC-012566.json<br>TC-012575 → TD-TC-012575.json<br>TC-012576 → TD-TC-012576.json<br>TC-012577 → TD-TC-012577.step1.purchase.json, TD-TC-012577.step2.reversal.json<br>TC-012578 → TD-TC-012578.step1.purchase.json, TD-TC-012578.step2.timeout-reversal.json<br>TC-012579 → TD-TC-012579.step1.purchase.json, TD-TC-012579.step2.void.json<br>TC-012580 → TD-TC-012580.step1.purchase.json, TD-TC-012580.step2.split-tender.json<br>TC-012583 → TD-TC-012583.step1.purchase.json, TD-TC-012583.step2.timeout-reversal.json<br>TC-012584 → TD-TC-012584.step1.purchase.json, TD-TC-012584.step2.timeout-reversal.json<br>TC-012585 → TD-TC-012585.step1.purchase.json, TD-TC-012585.step2.timeout-reversal.json<br>TC-012586 → TD-TC-012586.step1.purchase.json, TD-TC-012586.step2.timeout-reversal.json, TD-TC-012586.step3.timeout-reversal.json, TD-TC-012586.step4.timeout-reversal.json<br>TC-012587 → TD-TC-012587.step1.purchase.json, TD-TC-012587.step2.reversal.json, TD-TC-012587.step3.totals.json<br>TC-012588 → TD-TC-012588.step1.purchase.json, TD-TC-012588.step2.totals.json<br>TC-012589 → TD-TC-012589.json<br>TC-012590 → TD-TC-012590.json<br>TC-012591 → TD-TC-012591.json<br>TC-012592 → TD-TC-012592.json<br>TC-012594 → TD-TC-012594.json<br>TC-012599 → TD-TC-012599.json<br>TC-012600 → TD-TC-012600.json<br>TC-012601 → TD-TC-012601.json<br>TC-012602 → TD-TC-012602.json<br>TC-012603 → TD-TC-012603.json<br>TC-012604 → TD-TC-012604.json<br>TC-012605 → TD-TC-012605.json<br>TC-012606 → TD-TC-012606.json<br>TC-012608 → TD-TC-012608.json<br>TC-012609 → TD-TC-012609.json<br>TC-012610 → TD-TC-012610.json<br>TC-012611 → TD-TC-012611.json<br>TC-012613 → TD-TC-012613.json<br>TC-012614 → TD-TC-012614.json<br>TC-012615 → TD-TC-012615.json<br>TC-012616 → TD-TC-012616.json<br>TC-012617 → TD-TC-012617.json<br>TC-012626 → TD-TC-012626.json<br>TC-012627 → TD-TC-012627.step1.purchase.json, TD-TC-012627.step2.reversal.json<br>TC-012628 → TD-TC-012628.step1.purchase.json, TD-TC-012628.step2.timeout-reversal.json<br>TC-012629 → TD-TC-012629.step1.purchase.json, TD-TC-012629.step2.void.json<br>TC-012630 → TD-TC-012630.step1.purchase.json, TD-TC-012630.step2.split-tender.json<br>TC-012633 → TD-TC-012633.step1.purchase.json, TD-TC-012633.step2.timeout-reversal.json<br>TC-012634 → TD-TC-012634.step1.purchase.json, TD-TC-012634.step2.timeout-reversal.json<br>TC-012635 → TD-TC-012635.step1.purchase.json, TD-TC-012635.step2.timeout-reversal.json<br>TC-012636 → TD-TC-012636.step1.purchase.json, TD-TC-012636.step2.timeout-reversal.json, TD-TC-012636.step3.timeout-reversal.json, TD-TC-012636.step4.timeout-reversal.json<br>TC-012637 → TD-TC-012637.step1.purchase.json, TD-TC-012637.step2.reversal.json, TD-TC-012637.step3.totals.json<br>TC-012638 → TD-TC-012638.step1.purchase.json, TD-TC-012638.step2.totals.json<br>TC-012639 → TD-TC-012639.json<br>TC-012640 → TD-TC-012640.json<br>TC-012641 → TD-TC-012641.json<br>TC-012642 → TD-TC-012642.json<br>TC-012644 → TD-TC-012644.json<br>TC-012645 → TD-TC-012645.json<br>TC-012647 → TD-TC-012647.json<br>TC-012648 → TD-TC-012648.json<br>TC-012649 → TD-TC-012649.json<br>TC-012650 → TD-TC-012650.json<br>TC-012652 → TD-TC-012652.json<br>TC-012653 → TD-TC-012653.json<br>TC-012654 → TD-TC-012654.json<br>TC-012655 → TD-TC-012655.json<br>TC-012656 → TD-TC-012656.json<br>TC-012665 → TD-TC-012665.json<br>TC-012667 → TD-TC-012667.step1.purchase.json, TD-TC-012667.step2.reversal.json<br>TC-012668 → TD-TC-012668.step1.purchase.json, TD-TC-012668.step2.timeout-reversal.json<br>TC-012669 → TD-TC-012669.step1.purchase.json, TD-TC-012669.step2.void.json<br>TC-012670 → TD-TC-012670.step1.purchase.json, TD-TC-012670.step2.split-tender.json<br>TC-012673 → TD-TC-012673.step1.purchase.json, TD-TC-012673.step2.timeout-reversal.json<br>TC-012674 → TD-TC-012674.step1.purchase.json, TD-TC-012674.step2.timeout-reversal.json<br>TC-012675 → TD-TC-012675.step1.purchase.json, TD-TC-012675.step2.timeout-reversal.json<br>TC-012676 → TD-TC-012676.step1.purchase.json, TD-TC-012676.step2.timeout-reversal.json, TD-TC-012676.step3.timeout-reversal.json, TD-TC-012676.step4.timeout-reversal.json<br>TC-012677 → TD-TC-012677.step1.purchase.json, TD-TC-012677.step2.reversal.json, TD-TC-012677.step3.totals.json<br>TC-012678 → TD-TC-012678.step1.purchase.json, TD-TC-012678.step2.totals.json<br>TC-012679 → TD-TC-012679.json<br>TC-012680 → TD-TC-012680.json<br>TC-012681 → TD-TC-012681.json<br>TC-012682 → TD-TC-012682.json<br>TC-012684 → TD-TC-012684.json<br>TC-012685 → TD-TC-012685.json<br>TC-012686 → TD-TC-012686.json<br>TC-012687 → TD-TC-012687.json<br>TC-012689 → TD-TC-012689.json<br>TC-012690 → TD-TC-012690.json<br>TC-012691 → TD-TC-012691.json<br>TC-012692 → TD-TC-012692.json<br>TC-012694 → TD-TC-012694.json<br>TC-012695 → TD-TC-012695.json<br>TC-012696 → TD-TC-012696.json<br>TC-012697 → TD-TC-012697.json<br>TC-012698 → TD-TC-012698.json<br>TC-012707 → TD-TC-012707.json<br>TC-012708 → TD-TC-012708.step1.purchase.json, TD-TC-012708.step2.reversal.json<br>TC-012709 → TD-TC-012709.step1.purchase.json, TD-TC-012709.step2.timeout-reversal.json<br>TC-012710 → TD-TC-012710.step1.purchase.json, TD-TC-012710.step2.void.json<br>TC-012711 → TD-TC-012711.step1.purchase.json, TD-TC-012711.step2.split-tender.json<br>TC-012714 → TD-TC-012714.step1.purchase.json, TD-TC-012714.step2.timeout-reversal.json<br>TC-012715 → TD-TC-012715.step1.purchase.json, TD-TC-012715.step2.timeout-reversal.json<br>TC-012716 → TD-TC-012716.step1.purchase.json, TD-TC-012716.step2.timeout-reversal.json<br>TC-012717 → TD-TC-012717.step1.purchase.json, TD-TC-012717.step2.timeout-reversal.json, TD-TC-012717.step3.timeout-reversal.json, TD-TC-012717.step4.timeout-reversal.json<br>TC-012718 → TD-TC-012718.step1.purchase.json, TD-TC-012718.step2.reversal.json, TD-TC-012718.step3.totals.json<br>TC-012719 → TD-TC-012719.step1.purchase.json, TD-TC-012719.step2.totals.json<br>TC-012720 → TD-TC-012720.json<br>TC-012721 → TD-TC-012721.json<br>TC-012722 → TD-TC-012722.json<br>TC-012723 → TD-TC-012723.json<br>TC-012725 → TD-TC-012725.json<br>TC-012726 → TD-TC-012726.json<br>TC-012727 → TD-TC-012727.json<br>TC-012729 → TD-TC-012729.json<br>TC-012730 → TD-TC-012730.json<br>TC-012731 → TD-TC-012731.json<br>TC-012732 → TD-TC-012732.json<br>TC-012734 → TD-TC-012734.json<br>TC-012735 → TD-TC-012735.json<br>TC-012736 → TD-TC-012736.json<br>TC-012737 → TD-TC-012737.json<br>TC-012738 → TD-TC-012738.json<br>TC-012746 → TD-TC-012746.json<br>TC-012747 → TD-TC-012747.json<br>TC-012748 → TD-TC-012748.json<br>TC-012749 → TD-TC-012749.step1.purchase.json, TD-TC-012749.step2.reversal.json<br>TC-012750 → TD-TC-012750.step1.purchase.json, TD-TC-012750.step2.timeout-reversal.json<br>TC-012751 → TD-TC-012751.step1.purchase.json, TD-TC-012751.step2.void.json<br>TC-012752 → TD-TC-012752.step1.purchase.json, TD-TC-012752.step2.split-tender.json<br>TC-012755 → TD-TC-012755.step1.purchase.json, TD-TC-012755.step2.timeout-reversal.json<br>TC-012756 → TD-TC-012756.step1.purchase.json, TD-TC-012756.step2.timeout-reversal.json<br>TC-012757 → TD-TC-012757.step1.purchase.json, TD-TC-012757.step2.timeout-reversal.json<br>TC-012758 → TD-TC-012758.step1.purchase.json, TD-TC-012758.step2.timeout-reversal.json, TD-TC-012758.step3.timeout-reversal.json, TD-TC-012758.step4.timeout-reversal.json<br>TC-012759 → TD-TC-012759.step1.purchase.json, TD-TC-012759.step2.reversal.json, TD-TC-012759.step3.totals.json<br>TC-012760 → TD-TC-012760.step1.purchase.json, TD-TC-012760.step2.totals.json<br>TC-012761 → TD-TC-012761.json<br>TC-012762 → TD-TC-012762.json<br>TC-012763 → TD-TC-012763.json<br>TC-012766 → TD-TC-012766.json<br>TC-012767 → TD-TC-012767.json<br>TC-012768 → TD-TC-012768.json<br>TC-012769 → TD-TC-012769.json<br>TC-012771 → TD-TC-012771.json<br>TC-012772 → TD-TC-012772.json<br>TC-012773 → TD-TC-012773.json<br>TC-012775 → TD-TC-012775.json<br>TC-012776 → TD-TC-012776.json<br>TC-012777 → TD-TC-012777.json<br>TC-012778 → TD-TC-012778.json<br>TC-012780 → TD-TC-012780.json<br>TC-012781 → TD-TC-012781.json<br>TC-012782 → TD-TC-012782.json<br>TC-012783 → TD-TC-012783.json<br>TC-012784 → TD-TC-012784.json<br>TC-012793 → TD-TC-012793.json<br>TC-012794 → TD-TC-012794.step1.purchase.json, TD-TC-012794.step2.reversal.json<br>TC-012795 → TD-TC-012795.step1.purchase.json, TD-TC-012795.step2.timeout-reversal.json<br>TC-012796 → TD-TC-012796.step1.purchase.json, TD-TC-012796.step2.void.json<br>TC-012797 → TD-TC-012797.step1.purchase.json, TD-TC-012797.step2.split-tender.json<br>TC-012800 → TD-TC-012800.step1.purchase.json, TD-TC-012800.step2.timeout-reversal.json<br>TC-012801 → TD-TC-012801.step1.purchase.json, TD-TC-012801.step2.timeout-reversal.json<br>TC-012802 → TD-TC-012802.step1.purchase.json, TD-TC-012802.step2.timeout-reversal.json<br>TC-012803 → TD-TC-012803.step1.purchase.json, TD-TC-012803.step2.timeout-reversal.json, TD-TC-012803.step3.timeout-reversal.json, TD-TC-012803.step4.timeout-reversal.json<br>TC-012804 → TD-TC-012804.step1.purchase.json, TD-TC-012804.step2.reversal.json, TD-TC-012804.step3.totals.json<br>TC-012805 → TD-TC-012805.step1.purchase.json, TD-TC-012805.step2.totals.json<br>TC-012806 → TD-TC-012806.json<br>TC-012807 → TD-TC-012807.json<br>TC-012808 → TD-TC-012808.json<br>TC-012809 → TD-TC-012809.json<br>TC-012811 → TD-TC-012811.json<br>TC-012812 → TD-TC-012812.step1.moto-purchase.json, TD-TC-012812.step2.moto-reversal.json<br>TC-012813 → TD-TC-012813.json<br>TC-012818 → TD-TC-012818.json<br>TC-012819 → TD-TC-012819.step1.moto-purchase.json, TD-TC-012819.step2.moto-reversal.json<br>TC-012820 → TD-TC-012820.step1.moto-purchase.json, TD-TC-012820.step2.timeout-reversal.json<br>TC-012823 → TD-TC-012823.step1.moto-purchase.json, TD-TC-012823.step2.timeout-reversal.json<br>TC-012824 → TD-TC-012824.step1.moto-purchase.json, TD-TC-012824.step2.moto-reversal.json, TD-TC-012824.step3.totals.json<br>TC-012825 → TD-TC-012825.step1.moto-purchase.json, TD-TC-012825.step2.totals.json<br>TC-012827 → TD-TC-012827.json<br>TC-012832 → TD-TC-012832.json<br>TC-012833 → TD-TC-012833.step1.moto-purchase.json, TD-TC-012833.step2.moto-reversal.json<br>TC-012834 → TD-TC-012834.step1.moto-purchase.json, TD-TC-012834.step2.timeout-reversal.json<br>TC-012837 → TD-TC-012837.step1.moto-purchase.json, TD-TC-012837.step2.timeout-reversal.json<br>TC-012838 → TD-TC-012838.step1.moto-purchase.json, TD-TC-012838.step2.moto-reversal.json, TD-TC-012838.step3.totals.json<br>TC-012839 → TD-TC-012839.step1.moto-purchase.json, TD-TC-012839.step2.totals.json<br>TC-012841 → TD-TC-012841.json<br>TC-012842 → TD-TC-012842.json<br>TC-012847 → TD-TC-012847.step1.auth-only.json, TD-TC-012847.step2.cancellation.json<br>TC-012848 → TD-TC-012848.step1.auth-only.json, TD-TC-012848.step2.completion.json<br>TC-012849 → TD-TC-012849.step1.auth-only.json, TD-TC-012849.step2.completion.json, TD-TC-012849.step3.reversal.json<br>TC-012850 → TD-TC-012850.step1.auth-only.json, TD-TC-012850.step2.completion.json, TD-TC-012850.step3.timeout-reversal.json<br>TC-012851 → TD-TC-012851.step1.auth-only.json, TD-TC-012851.step2.completion.json<br>TC-012852 → TD-TC-012852.step1.auth-only.json, TD-TC-012852.step2.completion.json<br>TC-012853 → TD-TC-012853.step1.auth-only.json, TD-TC-012853.step2.cancellation.json<br>TC-012854 → TD-TC-012854.step1.auth-only.json, TD-TC-012854.step2.split-tender.json<br>TC-012855 → TD-TC-012855.step1.auth-only.json, TD-TC-012855.step2.completion.json<br>TC-012856 → TD-TC-012856.step1.auth-only.json, TD-TC-012856.step2.completion.json<br>TC-012858 → TD-TC-012858.step1.auth-only.json, TD-TC-012858.step2.cancellation.json<br>TC-012859 → TD-TC-012859.step1.auth-only.json, TD-TC-012859.step2.cancellation.json, TD-TC-012859.step3.totals.json<br>TC-012860 → TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completion.json, TD-TC-012860.step3.totals.json<br>TC-012861 → TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json<br>TC-012862 → TD-TC-012862.json<br>TC-012865 → TD-TC-012865.json<br>TC-012870 → TD-TC-012870.step1.auth-only.json, TD-TC-012870.step2.cancellation.json<br>TC-012871 → TD-TC-012871.step1.auth-only.json, TD-TC-012871.step2.completion.json<br>TC-012872 → TD-TC-012872.step1.auth-only.json, TD-TC-012872.step2.completion.json, TD-TC-012872.step3.reversal.json<br>TC-012873 → TD-TC-012873.step1.auth-only.json, TD-TC-012873.step2.completion.json, TD-TC-012873.step3.timeout-reversal.json<br>TC-012874 → TD-TC-012874.step1.auth-only.json, TD-TC-012874.step2.completion.json<br>TC-012875 → TD-TC-012875.step1.auth-only.json, TD-TC-012875.step2.completion.json<br>TC-012876 → TD-TC-012876.step1.auth-only.json, TD-TC-012876.step2.cancellation.json<br>TC-012877 → TD-TC-012877.step1.auth-only.json, TD-TC-012877.step2.split-tender.json<br>TC-012878 → TD-TC-012878.step1.auth-only.json, TD-TC-012878.step2.completion.json<br>TC-012879 → TD-TC-012879.step1.auth-only.json, TD-TC-012879.step2.completion.json<br>TC-012881 → TD-TC-012881.step1.auth-only.json, TD-TC-012881.step2.cancellation.json<br>TC-012882 → TD-TC-012882.step1.auth-only.json, TD-TC-012882.step2.cancellation.json, TD-TC-012882.step3.totals.json<br>TC-012883 → TD-TC-012883.step1.auth-only.json, TD-TC-012883.step2.completion.json, TD-TC-012883.step3.totals.json<br>TC-012884 → TD-TC-012884.step1.auth-only.json, TD-TC-012884.step2.totals.json<br>TC-012885 → TD-TC-012885.json<br>TC-012888 → TD-TC-012888.step1.auth-only.json, TD-TC-012888.step2.cancellation.json<br>TC-012889 → TD-TC-012889.step1.auth-only.json, TD-TC-012889.step2.completion.json<br>TC-012890 → TD-TC-012890.json<br>TC-012895 → TD-TC-012895.step1.auth-only.json, TD-TC-012895.step2.cancellation.json<br>TC-012896 → TD-TC-012896.step1.auth-only.json, TD-TC-012896.step2.completion.json<br>TC-012897 → TD-TC-012897.step1.auth-only.json, TD-TC-012897.step2.completion.json, TD-TC-012897.step3.reversal.json<br>TC-012898 → TD-TC-012898.step1.auth-only.json, TD-TC-012898.step2.completion.json, TD-TC-012898.step3.timeout-reversal.json<br>TC-012899 → TD-TC-012899.step1.auth-only.json, TD-TC-012899.step2.completion.json<br>TC-012900 → TD-TC-012900.step1.auth-only.json, TD-TC-012900.step2.completion.json<br>TC-012901 → TD-TC-012901.step1.auth-only.json, TD-TC-012901.step2.cancellation.json<br>TC-012902 → TD-TC-012902.step1.auth-only.json, TD-TC-012902.step2.split-tender.json<br>TC-012904 → TD-TC-012904.step1.auth-only.json, TD-TC-012904.step2.cancellation.json<br>TC-012905 → TD-TC-012905.step1.auth-only.json, TD-TC-012905.step2.cancellation.json, TD-TC-012905.step3.totals.json<br>TC-012906 → TD-TC-012906.step1.auth-only.json, TD-TC-012906.step2.completion.json, TD-TC-012906.step3.totals.json<br>TC-012907 → TD-TC-012907.step1.auth-only.json, TD-TC-012907.step2.totals.json<br>TC-012910 → TD-TC-012910.json<br>TC-012915 → TD-TC-012915.step1.auth-only.json, TD-TC-012915.step2.cancellation.json<br>TC-012916 → TD-TC-012916.step1.auth-only.json, TD-TC-012916.step2.completion.json<br>TC-012917 → TD-TC-012917.step1.auth-only.json, TD-TC-012917.step2.completion.json, TD-TC-012917.step3.reversal.json<br>TC-012918 → TD-TC-012918.step1.auth-only.json, TD-TC-012918.step2.completion.json, TD-TC-012918.step3.timeout-reversal.json<br>TC-012919 → TD-TC-012919.step1.auth-only.json, TD-TC-012919.step2.completion.json<br>TC-012920 → TD-TC-012920.step1.auth-only.json, TD-TC-012920.step2.completion.json<br>TC-012921 → TD-TC-012921.step1.auth-only.json, TD-TC-012921.step2.cancellation.json<br>TC-012922 → TD-TC-012922.step1.auth-only.json, TD-TC-012922.step2.split-tender.json<br>TC-012924 → TD-TC-012924.step1.auth-only.json, TD-TC-012924.step2.cancellation.json<br>TC-012925 → TD-TC-012925.step1.auth-only.json, TD-TC-012925.step2.cancellation.json, TD-TC-012925.step3.totals.json<br>TC-012926 → TD-TC-012926.step1.auth-only.json, TD-TC-012926.step2.completion.json, TD-TC-012926.step3.totals.json<br>TC-012927 → TD-TC-012927.step1.auth-only.json, TD-TC-012927.step2.totals.json<br>TC-012930 → TD-TC-012930.json<br>TC-012935 → TD-TC-012935.step1.auth-only.json, TD-TC-012935.step2.cancellation.json<br>TC-012936 → TD-TC-012936.step1.auth-only.json, TD-TC-012936.step2.completion.json<br>TC-012937 → TD-TC-012937.step1.auth-only.json, TD-TC-012937.step2.completion.json, TD-TC-012937.step3.reversal.json<br>TC-012938 → TD-TC-012938.step1.auth-only.json, TD-TC-012938.step2.completion.json, TD-TC-012938.step3.timeout-reversal.json<br>TC-012939 → TD-TC-012939.step1.auth-only.json, TD-TC-012939.step2.completion.json<br>TC-012940 → TD-TC-012940.step1.auth-only.json, TD-TC-012940.step2.completion.json<br>TC-012941 → TD-TC-012941.step1.auth-only.json, TD-TC-012941.step2.cancellation.json<br>TC-012942 → TD-TC-012942.step1.auth-only.json, TD-TC-012942.step2.split-tender.json<br>TC-012944 → TD-TC-012944.step1.auth-only.json, TD-TC-012944.step2.cancellation.json<br>TC-012945 → TD-TC-012945.step1.auth-only.json, TD-TC-012945.step2.cancellation.json, TD-TC-012945.step3.totals.json<br>TC-012946 → TD-TC-012946.step1.auth-only.json, TD-TC-012946.step2.completion.json, TD-TC-012946.step3.totals.json<br>TC-012947 → TD-TC-012947.step1.auth-only.json, TD-TC-012947.step2.totals.json<br>TC-012950 → TD-TC-012950.json<br>TC-012955 → TD-TC-012955.step1.auth-only.json, TD-TC-012955.step2.cancellation.json<br>TC-012956 → TD-TC-012956.step1.auth-only.json, TD-TC-012956.step2.completion.json<br>TC-012957 → TD-TC-012957.step1.auth-only.json, TD-TC-012957.step2.completion.json, TD-TC-012957.step3.reversal.json<br>TC-012958 → TD-TC-012958.step1.auth-only.json, TD-TC-012958.step2.completion.json, TD-TC-012958.step3.timeout-reversal.json<br>TC-012959 → TD-TC-012959.step1.auth-only.json, TD-TC-012959.step2.completion.json<br>TC-012960 → TD-TC-012960.step1.auth-only.json, TD-TC-012960.step2.completion.json<br>TC-012961 → TD-TC-012961.step1.auth-only.json, TD-TC-012961.step2.cancellation.json<br>TC-012962 → TD-TC-012962.step1.auth-only.json, TD-TC-012962.step2.split-tender.json<br>TC-012964 → TD-TC-012964.step1.auth-only.json, TD-TC-012964.step2.cancellation.json<br>TC-012965 → TD-TC-012965.step1.auth-only.json, TD-TC-012965.step2.cancellation.json, TD-TC-012965.step3.totals.json<br>TC-012966 → TD-TC-012966.step1.auth-only.json, TD-TC-012966.step2.completion.json, TD-TC-012966.step3.totals.json<br>TC-012967 → TD-TC-012967.step1.auth-only.json, TD-TC-012967.step2.totals.json<br>TC-012970 → TD-TC-012970.json<br>TC-012975 → TD-TC-012975.step1.auth-only.json, TD-TC-012975.step2.cancellation.json<br>TC-012976 → TD-TC-012976.step1.auth-only.json, TD-TC-012976.step2.completion.json<br>TC-012977 → TD-TC-012977.step1.auth-only.json, TD-TC-012977.step2.completion.json, TD-TC-012977.step3.reversal.json<br>TC-012978 → TD-TC-012978.step1.auth-only.json, TD-TC-012978.step2.completion.json, TD-TC-012978.step3.timeout-reversal.json<br>TC-012979 → TD-TC-012979.step1.auth-only.json, TD-TC-012979.step2.completion.json<br>TC-012980 → TD-TC-012980.step1.auth-only.json, TD-TC-012980.step2.completion.json<br>TC-012981 → TD-TC-012981.step1.auth-only.json, TD-TC-012981.step2.cancellation.json<br>TC-012982 → TD-TC-012982.step1.auth-only.json, TD-TC-012982.step2.split-tender.json<br>TC-012984 → TD-TC-012984.step1.auth-only.json, TD-TC-012984.step2.cancellation.json<br>TC-012985 → TD-TC-012985.step1.auth-only.json, TD-TC-012985.step2.cancellation.json, TD-TC-012985.step3.totals.json<br>TC-012986 → TD-TC-012986.step1.auth-only.json, TD-TC-012986.step2.completion.json, TD-TC-012986.step3.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-012990 → TD-TC-012990.json<br>TC-012995 → TD-TC-012995.step1.auth-only.json, TD-TC-012995.step2.cancellation.json<br>TC-012996 → TD-TC-012996.step1.auth-only.json, TD-TC-012996.step2.completion.json<br>TC-012997 → TD-TC-012997.step1.auth-only.json, TD-TC-012997.step2.completion.json, TD-TC-012997.step3.reversal.json<br>TC-012998 → TD-TC-012998.step1.auth-only.json, TD-TC-012998.step2.completion.json, TD-TC-012998.step3.timeout-reversal.json<br>TC-012999 → TD-TC-012999.step1.auth-only.json, TD-TC-012999.step2.completion.json<br>TC-013000 → TD-TC-013000.step1.auth-only.json, TD-TC-013000.step2.completion.json<br>TC-013001 → TD-TC-013001.step1.auth-only.json, TD-TC-013001.step2.cancellation.json<br>TC-013002 → TD-TC-013002.step1.auth-only.json, TD-TC-013002.step2.split-tender.json<br>TC-013004 → TD-TC-013004.step1.auth-only.json, TD-TC-013004.step2.cancellation.json<br>TC-013005 → TD-TC-013005.step1.auth-only.json, TD-TC-013005.step2.cancellation.json, TD-TC-013005.step3.totals.json<br>TC-013006 → TD-TC-013006.step1.auth-only.json, TD-TC-013006.step2.completion.json, TD-TC-013006.step3.totals.json<br>TC-013007 → TD-TC-013007.step1.auth-only.json, TD-TC-013007.step2.totals.json<br>TC-013010 → TD-TC-013010.json<br>TC-013015 → TD-TC-013015.step1.moto-auth-only.json, TD-TC-013015.step2.cancellation.json<br>TC-013016 → TD-TC-013016.step1.moto-auth-only.json, TD-TC-013016.step2.completion.json<br>TC-013018 → TD-TC-013018.step1.moto-auth-only.json, TD-TC-013018.step2.cancellation.json<br>TC-013019 → TD-TC-013019.step1.moto-auth-only.json, TD-TC-013019.step2.cancellation.json, TD-TC-013019.step3.totals.json<br>TC-013020 → TD-TC-013020.step1.moto-auth-only.json, TD-TC-013020.step2.completion.json, TD-TC-013020.step3.totals.json<br>TC-013021 → TD-TC-013021.step1.moto-auth-only.json, TD-TC-013021.step2.totals.json<br>TC-013024 → TD-TC-013024.json<br>TC-013025 → TD-TC-013025.json<br>TC-013026 → TD-TC-013026.json<br>TC-013027 → TD-TC-013027.json<br>TC-013028 → TD-TC-013028.json<br>TC-013029 → TD-TC-013029.json<br>TC-013036 → TD-TC-013036.json<br>TC-013041 → TD-TC-013041.step1.moto-auth-only.json, TD-TC-013041.step2.cancellation.json<br>TC-013042 → TD-TC-013042.step1.moto-auth-only.json, TD-TC-013042.step2.completion.json<br>TC-013044 → TD-TC-013044.step1.moto-auth-only.json, TD-TC-013044.step2.cancellation.json<br>TC-013045 → TD-TC-013045.step1.moto-auth-only.json, TD-TC-013045.step2.cancellation.json, TD-TC-013045.step3.totals.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json<br>TC-013050 → TD-TC-013050.json<br>TC-013051 → TD-TC-013051.json<br>TC-013054 → TD-TC-013054.step1.return.json, TD-TC-013054.step2.void-return.json<br>TC-013056 → TD-TC-013056.step1.return.json, TD-TC-013056.step2.void-return.json, TD-TC-013056.step3.totals.json<br>… and 174 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Account Number is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '4870813597449052' has BIN 487081, which is not in the MasterCard range.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-012598.<br><br>**Fix:** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012466** (BR2_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-012466.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`** ⚠️<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '4870813597449052' has BIN 487081, which is not in the MasterCard range. ⚠️<br>• **Actual** = `4870813597449052` ⚠️<br>• **Expected** = A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Corrected version.** A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).<br><br>**Check by hand:** step 1, [TD-TC-012466.json line 14](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012466.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-012727 → TD-TC-012727.json<br>TC-012729 → TD-TC-012729.json<br>TC-012730 → TD-TC-012730.json<br>TC-012731 → TD-TC-012731.json<br>TC-012732 → TD-TC-012732.json<br>TC-012734 → TD-TC-012734.json<br>TC-012735 → TD-TC-012735.json<br>TC-012736 → TD-TC-012736.json<br>TC-012737 → TD-TC-012737.json<br>TC-012738 → TD-TC-012738.json<br>TC-012746 → TD-TC-012746.json<br>TC-012747 → TD-TC-012747.json<br>TC-012748 → TD-TC-012748.json<br>TC-012749 → TD-TC-012749.step1.purchase.json, TD-TC-012749.step2.reversal.json<br>TC-012750 → TD-TC-012750.step1.purchase.json, TD-TC-012750.step2.timeout-reversal.json<br>TC-012751 → TD-TC-012751.step1.purchase.json, TD-TC-012751.step2.void.json<br>TC-012752 → TD-TC-012752.step1.purchase.json, TD-TC-012752.step2.split-tender.json<br>TC-012755 → TD-TC-012755.step1.purchase.json, TD-TC-012755.step2.timeout-reversal.json<br>TC-012756 → TD-TC-012756.step1.purchase.json, TD-TC-012756.step2.timeout-reversal.json<br>TC-012757 → TD-TC-012757.step1.purchase.json, TD-TC-012757.step2.timeout-reversal.json<br>TC-012758 → TD-TC-012758.step1.purchase.json, TD-TC-012758.step2.timeout-reversal.json, TD-TC-012758.step3.timeout-reversal.json, TD-TC-012758.step4.timeout-reversal.json<br>TC-012759 → TD-TC-012759.step1.purchase.json, TD-TC-012759.step2.reversal.json, TD-TC-012759.step3.totals.json<br>TC-012760 → TD-TC-012760.step1.purchase.json, TD-TC-012760.step2.totals.json<br>TC-012761 → TD-TC-012761.json<br>TC-012762 → TD-TC-012762.json<br>TC-012763 → TD-TC-012763.json<br>TC-012766 → TD-TC-012766.json<br>TC-012767 → TD-TC-012767.json<br>TC-012768 → TD-TC-012768.json<br>TC-012769 → TD-TC-012769.json<br>TC-012771 → TD-TC-012771.json<br>TC-012772 → TD-TC-012772.json<br>TC-012827 → TD-TC-012827.json<br>TC-012832 → TD-TC-012832.json<br>TC-012833 → TD-TC-012833.step1.moto-purchase.json, TD-TC-012833.step2.moto-reversal.json<br>TC-012834 → TD-TC-012834.step1.moto-purchase.json, TD-TC-012834.step2.timeout-reversal.json<br>TC-012837 → TD-TC-012837.step1.moto-purchase.json, TD-TC-012837.step2.timeout-reversal.json<br>TC-012838 → TD-TC-012838.step1.moto-purchase.json, TD-TC-012838.step2.moto-reversal.json, TD-TC-012838.step3.totals.json<br>TC-012839 → TD-TC-012839.step1.moto-purchase.json, TD-TC-012839.step2.totals.json<br>TC-012841 → TD-TC-012841.json<br>TC-012970 → TD-TC-012970.json<br>TC-012975 → TD-TC-012975.step1.auth-only.json, TD-TC-012975.step2.cancellation.json<br>TC-012976 → TD-TC-012976.step1.auth-only.json, TD-TC-012976.step2.completion.json<br>TC-012977 → TD-TC-012977.step1.auth-only.json, TD-TC-012977.step2.completion.json, TD-TC-012977.step3.reversal.json<br>TC-012978 → TD-TC-012978.step1.auth-only.json, TD-TC-012978.step2.completion.json, TD-TC-012978.step3.timeout-reversal.json<br>TC-012979 → TD-TC-012979.step1.auth-only.json, TD-TC-012979.step2.completion.json<br>TC-012980 → TD-TC-012980.step1.auth-only.json, TD-TC-012980.step2.completion.json<br>TC-012981 → TD-TC-012981.step1.auth-only.json, TD-TC-012981.step2.cancellation.json<br>TC-012982 → TD-TC-012982.step1.auth-only.json, TD-TC-012982.step2.split-tender.json<br>TC-012984 → TD-TC-012984.step1.auth-only.json, TD-TC-012984.step2.cancellation.json<br>TC-012985 → TD-TC-012985.step1.auth-only.json, TD-TC-012985.step2.cancellation.json, TD-TC-012985.step3.totals.json<br>TC-012986 → TD-TC-012986.step1.auth-only.json, TD-TC-012986.step2.completion.json, TD-TC-012986.step3.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-013036 → TD-TC-013036.json<br>TC-013041 → TD-TC-013041.step1.moto-auth-only.json, TD-TC-013041.step2.cancellation.json<br>TC-013042 → TD-TC-013042.step1.moto-auth-only.json, TD-TC-013042.step2.completion.json<br>TC-013044 → TD-TC-013044.step1.moto-auth-only.json, TD-TC-013044.step2.cancellation.json<br>TC-013045 → TD-TC-013045.step1.moto-auth-only.json, TD-TC-013045.step2.cancellation.json, TD-TC-013045.step3.totals.json<br>TC-013046 → TD-TC-013046.step1.moto-auth-only.json, TD-TC-013046.step2.completion.json, TD-TC-013046.step3.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json<br>TC-013050 → TD-TC-013050.json<br>TC-013102 → TD-TC-013102.json<br>TC-013105 → TD-TC-013105.step1.return.json, TD-TC-013105.step2.void-return.json<br>TC-013107 → TD-TC-013107.step1.return.json, TD-TC-013107.step2.void-return.json, TD-TC-013107.step3.totals.json<br>TC-013108 → TD-TC-013108.step1.return.json, TD-TC-013108.step2.totals.json<br>TC-013138 → TD-TC-013138.json<br>TC-013139 → TD-TC-013139.step1.balance-inquiry.json, TD-TC-013139.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012727** (BR2_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012727.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4049118607944712`**<br>• **Card Discretionary Block Data** = **`0730`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`127271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-012727.json line 27](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012727.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**10 TCs** (Main)<br>TC-012861 → TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json<br>TC-012884 → TD-TC-012884.step1.auth-only.json, TD-TC-012884.step2.totals.json<br>TC-012907 → TD-TC-012907.step1.auth-only.json, TD-TC-012907.step2.totals.json<br>TC-012927 → TD-TC-012927.step1.auth-only.json, TD-TC-012927.step2.totals.json<br>TC-012947 → TD-TC-012947.step1.auth-only.json, TD-TC-012947.step2.totals.json<br>TC-012967 → TD-TC-012967.step1.auth-only.json, TD-TC-012967.step2.totals.json<br>TC-012987 → TD-TC-012987.step1.auth-only.json, TD-TC-012987.step2.totals.json<br>TC-013007 → TD-TC-013007.step1.auth-only.json, TD-TC-013007.step2.totals.json<br>TC-013021 → TD-TC-013021.step1.moto-auth-only.json, TD-TC-013021.step2.totals.json<br>TC-013047 → TD-TC-013047.step1.moto-auth-only.json, TD-TC-013047.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012861** (BR2_TS11_TC22)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-012861.step1.auth-only.json`, `TD-TC-012861.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-012861.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`4489703749999356`**<br>• **Card Discretionary Block Data** = **`270420112888966`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`128611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012861.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`QE4WLJVU`**<br>• **Software Version** = **`HPXWZ2WN`**<br>• **Firmware Version** = **`TDXI9TOT`**<br>• **Sequence Number** = **`128612`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-012861.step2.totals.json line 20](<../../../../30_11_11_full_run/visa_credit/test_data/TD-TC-012861.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**296 TCs** (Main)<br>TC-012488 → TD-TC-012488.step1.purchase.json, TD-TC-012488.step2.timeout-reversal.json<br>TC-012489 → TD-TC-012489.step1.purchase.json, TD-TC-012489.step2.void.json<br>TC-012491 → TD-TC-012491.step1.purchase.json, TD-TC-012491.step2.timeout-reversal.json, TD-TC-012491.step3.timeout-reversal.json<br>TC-012493 → TD-TC-012493.step1.purchase.json, TD-TC-012493.step2.timeout-reversal.json<br>TC-012494 → TD-TC-012494.step1.purchase.json, TD-TC-012494.step2.timeout-reversal.json<br>TC-012495 → TD-TC-012495.step1.purchase.json, TD-TC-012495.step2.timeout-reversal.json<br>TC-012496 → TD-TC-012496.step1.purchase.json, TD-TC-012496.step2.timeout-reversal.json, TD-TC-012496.step3.timeout-reversal.json, TD-TC-012496.step4.timeout-reversal.json<br>TC-012497 → TD-TC-012497.step1.purchase.json, TD-TC-012497.step2.reversal.json, TD-TC-012497.step3.totals.json<br>TC-012533 → TD-TC-012533.step1.purchase.json, TD-TC-012533.step2.reversal.json<br>TC-012534 → TD-TC-012534.step1.purchase.json, TD-TC-012534.step2.timeout-reversal.json<br>TC-012535 → TD-TC-012535.step1.purchase.json, TD-TC-012535.step2.void.json<br>TC-012537 → TD-TC-012537.step1.purchase.json, TD-TC-012537.step2.timeout-reversal.json, TD-TC-012537.step3.timeout-reversal.json<br>TC-012539 → TD-TC-012539.step1.purchase.json, TD-TC-012539.step2.timeout-reversal.json<br>TC-012540 → TD-TC-012540.step1.purchase.json, TD-TC-012540.step2.timeout-reversal.json<br>TC-012541 → TD-TC-012541.step1.purchase.json, TD-TC-012541.step2.timeout-reversal.json<br>TC-012542 → TD-TC-012542.step1.purchase.json, TD-TC-012542.step2.timeout-reversal.json, TD-TC-012542.step3.timeout-reversal.json, TD-TC-012542.step4.timeout-reversal.json<br>TC-012543 → TD-TC-012543.step1.purchase.json, TD-TC-012543.step2.reversal.json, TD-TC-012543.step3.totals.json<br>TC-012554 → TD-TC-012554.step1.purchase.json, TD-TC-012554.step2.reversal.json<br>TC-012577 → TD-TC-012577.step1.purchase.json, TD-TC-012577.step2.reversal.json<br>TC-012578 → TD-TC-012578.step1.purchase.json, TD-TC-012578.step2.timeout-reversal.json<br>TC-012579 → TD-TC-012579.step1.purchase.json, TD-TC-012579.step2.void.json<br>TC-012581 → TD-TC-012581.step1.purchase.json, TD-TC-012581.step2.timeout-reversal.json, TD-TC-012581.step3.timeout-reversal.json<br>TC-012583 → TD-TC-012583.step1.purchase.json, TD-TC-012583.step2.timeout-reversal.json<br>TC-012584 → TD-TC-012584.step1.purchase.json, TD-TC-012584.step2.timeout-reversal.json<br>TC-012585 → TD-TC-012585.step1.purchase.json, TD-TC-012585.step2.timeout-reversal.json<br>TC-012586 → TD-TC-012586.step1.purchase.json, TD-TC-012586.step2.timeout-reversal.json, TD-TC-012586.step3.timeout-reversal.json, TD-TC-012586.step4.timeout-reversal.json<br>TC-012587 → TD-TC-012587.step1.purchase.json, TD-TC-012587.step2.reversal.json, TD-TC-012587.step3.totals.json<br>TC-012598 → TD-TC-012598.json<br>TC-012599 → TD-TC-012599.json<br>TC-012600 → TD-TC-012600.json<br>TC-012601 → TD-TC-012601.json<br>TC-012602 → TD-TC-012602.json<br>TC-012603 → TD-TC-012603.json<br>TC-012604 → TD-TC-012604.json<br>TC-012605 → TD-TC-012605.json<br>TC-012627 → TD-TC-012627.step1.purchase.json, TD-TC-012627.step2.reversal.json<br>TC-012628 → TD-TC-012628.step1.purchase.json, TD-TC-012628.step2.timeout-reversal.json<br>TC-012629 → TD-TC-012629.step1.purchase.json, TD-TC-012629.step2.void.json<br>TC-012631 → TD-TC-012631.step1.purchase.json, TD-TC-012631.step2.timeout-reversal.json, TD-TC-012631.step3.timeout-reversal.json<br>TC-012633 → TD-TC-012633.step1.purchase.json, TD-TC-012633.step2.timeout-reversal.json<br>TC-012634 → TD-TC-012634.step1.purchase.json, TD-TC-012634.step2.timeout-reversal.json<br>TC-012635 → TD-TC-012635.step1.purchase.json, TD-TC-012635.step2.timeout-reversal.json<br>TC-012636 → TD-TC-012636.step1.purchase.json, TD-TC-012636.step2.timeout-reversal.json, TD-TC-012636.step3.timeout-reversal.json, TD-TC-012636.step4.timeout-reversal.json<br>TC-012637 → TD-TC-012637.step1.purchase.json, TD-TC-012637.step2.reversal.json, TD-TC-012637.step3.totals.json<br>TC-012667 → TD-TC-012667.step1.purchase.json, TD-TC-012667.step2.reversal.json<br>TC-012668 → TD-TC-012668.step1.purchase.json, TD-TC-012668.step2.timeout-reversal.json<br>TC-012669 → TD-TC-012669.step1.purchase.json, TD-TC-012669.step2.void.json<br>TC-012671 → TD-TC-012671.step1.purchase.json, TD-TC-012671.step2.timeout-reversal.json, TD-TC-012671.step3.timeout-reversal.json<br>TC-012673 → TD-TC-012673.step1.purchase.json, TD-TC-012673.step2.timeout-reversal.json<br>TC-012674 → TD-TC-012674.step1.purchase.json, TD-TC-012674.step2.timeout-reversal.json<br>TC-012675 → TD-TC-012675.step1.purchase.json, TD-TC-012675.step2.timeout-reversal.json<br>TC-012676 → TD-TC-012676.step1.purchase.json, TD-TC-012676.step2.timeout-reversal.json, TD-TC-012676.step3.timeout-reversal.json, TD-TC-012676.step4.timeout-reversal.json<br>TC-012677 → TD-TC-012677.step1.purchase.json, TD-TC-012677.step2.reversal.json, TD-TC-012677.step3.totals.json<br>TC-012708 → TD-TC-012708.step1.purchase.json, TD-TC-012708.step2.reversal.json<br>TC-012709 → TD-TC-012709.step1.purchase.json, TD-TC-012709.step2.timeout-reversal.json<br>TC-012710 → TD-TC-012710.step1.purchase.json, TD-TC-012710.step2.void.json<br>TC-012712 → TD-TC-012712.step1.purchase.json, TD-TC-012712.step2.timeout-reversal.json, TD-TC-012712.step3.timeout-reversal.json<br>TC-012714 → TD-TC-012714.step1.purchase.json, TD-TC-012714.step2.timeout-reversal.json<br>TC-012715 → TD-TC-012715.step1.purchase.json, TD-TC-012715.step2.timeout-reversal.json<br>TC-012716 → TD-TC-012716.step1.purchase.json, TD-TC-012716.step2.timeout-reversal.json<br>TC-012717 → TD-TC-012717.step1.purchase.json, TD-TC-012717.step2.timeout-reversal.json, TD-TC-012717.step3.timeout-reversal.json, TD-TC-012717.step4.timeout-reversal.json<br>TC-012718 → TD-TC-012718.step1.purchase.json, TD-TC-012718.step2.reversal.json, TD-TC-012718.step3.totals.json<br>TC-012749 → TD-TC-012749.step1.purchase.json, TD-TC-012749.step2.reversal.json<br>TC-012750 → TD-TC-012750.step1.purchase.json, TD-TC-012750.step2.timeout-reversal.json<br>TC-012751 → TD-TC-012751.step1.purchase.json, TD-TC-012751.step2.void.json<br>TC-012753 → TD-TC-012753.step1.purchase.json, TD-TC-012753.step2.timeout-reversal.json, TD-TC-012753.step3.timeout-reversal.json<br>TC-012755 → TD-TC-012755.step1.purchase.json, TD-TC-012755.step2.timeout-reversal.json<br>TC-012756 → TD-TC-012756.step1.purchase.json, TD-TC-012756.step2.timeout-reversal.json<br>TC-012757 → TD-TC-012757.step1.purchase.json, TD-TC-012757.step2.timeout-reversal.json<br>TC-012758 → TD-TC-012758.step1.purchase.json, TD-TC-012758.step2.timeout-reversal.json, TD-TC-012758.step3.timeout-reversal.json, TD-TC-012758.step4.timeout-reversal.json<br>TC-012759 → TD-TC-012759.step1.purchase.json, TD-TC-012759.step2.reversal.json, TD-TC-012759.step3.totals.json<br>TC-012794 → TD-TC-012794.step1.purchase.json, TD-TC-012794.step2.reversal.json<br>TC-012795 → TD-TC-012795.step1.purchase.json, TD-TC-012795.step2.timeout-reversal.json<br>TC-012796 → TD-TC-012796.step1.purchase.json, TD-TC-012796.step2.void.json<br>TC-012798 → TD-TC-012798.step1.purchase.json, TD-TC-012798.step2.timeout-reversal.json, TD-TC-012798.step3.timeout-reversal.json<br>TC-012800 → TD-TC-012800.step1.purchase.json, TD-TC-012800.step2.timeout-reversal.json<br>TC-012801 → TD-TC-012801.step1.purchase.json, TD-TC-012801.step2.timeout-reversal.json<br>TC-012802 → TD-TC-012802.step1.purchase.json, TD-TC-012802.step2.timeout-reversal.json<br>TC-012803 → TD-TC-012803.step1.purchase.json, TD-TC-012803.step2.timeout-reversal.json, TD-TC-012803.step3.timeout-reversal.json, TD-TC-012803.step4.timeout-reversal.json<br>TC-012804 → TD-TC-012804.step1.purchase.json, TD-TC-012804.step2.reversal.json, TD-TC-012804.step3.totals.json<br>TC-012812 → TD-TC-012812.step1.moto-purchase.json, TD-TC-012812.step2.moto-reversal.json<br>TC-012819 → TD-TC-012819.step1.moto-purchase.json, TD-TC-012819.step2.moto-reversal.json<br>TC-012820 → TD-TC-012820.step1.moto-purchase.json, TD-TC-012820.step2.timeout-reversal.json<br>TC-012821 → TD-TC-012821.step1.moto-purchase.json, TD-TC-012821.step2.moto-reversal.json, TD-TC-012821.step3.moto-reversal.json<br>TC-012822 → TD-TC-012822.step1.moto-purchase.json, TD-TC-012822.step2.timeout-reversal.json, TD-TC-012822.step3.timeout-reversal.json<br>TC-012823 → TD-TC-012823.step1.moto-purchase.json, TD-TC-012823.step2.timeout-reversal.json<br>TC-012824 → TD-TC-012824.step1.moto-purchase.json, TD-TC-012824.step2.moto-reversal.json, TD-TC-012824.step3.totals.json<br>TC-012833 → TD-TC-012833.step1.moto-purchase.json, TD-TC-012833.step2.moto-reversal.json<br>TC-012834 → TD-TC-012834.step1.moto-purchase.json, TD-TC-012834.step2.timeout-reversal.json<br>TC-012835 → TD-TC-012835.step1.moto-purchase.json, TD-TC-012835.step2.moto-reversal.json, TD-TC-012835.step3.moto-reversal.json<br>TC-012836 → TD-TC-012836.step1.moto-purchase.json, TD-TC-012836.step2.timeout-reversal.json, TD-TC-012836.step3.timeout-reversal.json<br>TC-012837 → TD-TC-012837.step1.moto-purchase.json, TD-TC-012837.step2.timeout-reversal.json<br>TC-012838 → TD-TC-012838.step1.moto-purchase.json, TD-TC-012838.step2.moto-reversal.json, TD-TC-012838.step3.totals.json<br>TC-012847 → TD-TC-012847.step1.auth-only.json, TD-TC-012847.step2.cancellation.json<br>TC-012849 → TD-TC-012849.step1.auth-only.json, TD-TC-012849.step2.completion.json, TD-TC-012849.step3.reversal.json<br>TC-012850 → TD-TC-012850.step1.auth-only.json, TD-TC-012850.step2.completion.json, TD-TC-012850.step3.timeout-reversal.json<br>TC-012853 → TD-TC-012853.step1.auth-only.json, TD-TC-012853.step2.cancellation.json<br>TC-012857 → TD-TC-012857.step1.auth-only.json, TD-TC-012857.step2.cancellation.json, TD-TC-012857.step3.cancellation.json<br>TC-012858 → TD-TC-012858.step1.auth-only.json, TD-TC-012858.step2.cancellation.json<br>TC-012859 → TD-TC-012859.step1.auth-only.json, TD-TC-012859.step2.cancellation.json, TD-TC-012859.step3.totals.json<br>TC-012870 → TD-TC-012870.step1.auth-only.json, TD-TC-012870.step2.cancellation.json<br>TC-012872 → TD-TC-012872.step1.auth-only.json, TD-TC-012872.step2.completion.json, TD-TC-012872.step3.reversal.json<br>TC-012873 → TD-TC-012873.step1.auth-only.json, TD-TC-012873.step2.completion.json, TD-TC-012873.step3.timeout-reversal.json<br>TC-012876 → TD-TC-012876.step1.auth-only.json, TD-TC-012876.step2.cancellation.json<br>TC-012880 → TD-TC-012880.step1.auth-only.json, TD-TC-012880.step2.cancellation.json, TD-TC-012880.step3.cancellation.json<br>TC-012881 → TD-TC-012881.step1.auth-only.json, TD-TC-012881.step2.cancellation.json<br>TC-012882 → TD-TC-012882.step1.auth-only.json, TD-TC-012882.step2.cancellation.json, TD-TC-012882.step3.totals.json<br>TC-012888 → TD-TC-012888.step1.auth-only.json, TD-TC-012888.step2.cancellation.json<br>TC-012895 → TD-TC-012895.step1.auth-only.json, TD-TC-012895.step2.cancellation.json<br>TC-012897 → TD-TC-012897.step1.auth-only.json, TD-TC-012897.step2.completion.json, TD-TC-012897.step3.reversal.json<br>TC-012898 → TD-TC-012898.step1.auth-only.json, TD-TC-012898.step2.completion.json, TD-TC-012898.step3.timeout-reversal.json<br>TC-012901 → TD-TC-012901.step1.auth-only.json, TD-TC-012901.step2.cancellation.json<br>TC-012903 → TD-TC-012903.step1.auth-only.json, TD-TC-012903.step2.cancellation.json, TD-TC-012903.step3.cancellation.json<br>TC-012904 → TD-TC-012904.step1.auth-only.json, TD-TC-012904.step2.cancellation.json<br>TC-012905 → TD-TC-012905.step1.auth-only.json, TD-TC-012905.step2.cancellation.json, TD-TC-012905.step3.totals.json<br>TC-012915 → TD-TC-012915.step1.auth-only.json, TD-TC-012915.step2.cancellation.json<br>TC-012917 → TD-TC-012917.step1.auth-only.json, TD-TC-012917.step2.completion.json, TD-TC-012917.step3.reversal.json<br>TC-012918 → TD-TC-012918.step1.auth-only.json, TD-TC-012918.step2.completion.json, TD-TC-012918.step3.timeout-reversal.json<br>TC-012921 → TD-TC-012921.step1.auth-only.json, TD-TC-012921.step2.cancellation.json<br>TC-012923 → TD-TC-012923.step1.auth-only.json, TD-TC-012923.step2.cancellation.json, TD-TC-012923.step3.cancellation.json<br>TC-012924 → TD-TC-012924.step1.auth-only.json, TD-TC-012924.step2.cancellation.json<br>TC-012925 → TD-TC-012925.step1.auth-only.json, TD-TC-012925.step2.cancellation.json, TD-TC-012925.step3.totals.json<br>TC-012935 → TD-TC-012935.step1.auth-only.json, TD-TC-012935.step2.cancellation.json<br>TC-012937 → TD-TC-012937.step1.auth-only.json, TD-TC-012937.step2.completion.json, TD-TC-012937.step3.reversal.json<br>TC-012938 → TD-TC-012938.step1.auth-only.json, TD-TC-012938.step2.completion.json, TD-TC-012938.step3.timeout-reversal.json<br>TC-012941 → TD-TC-012941.step1.auth-only.json, TD-TC-012941.step2.cancellation.json<br>TC-012943 → TD-TC-012943.step1.auth-only.json, TD-TC-012943.step2.cancellation.json, TD-TC-012943.step3.cancellation.json<br>TC-012944 → TD-TC-012944.step1.auth-only.json, TD-TC-012944.step2.cancellation.json<br>TC-012945 → TD-TC-012945.step1.auth-only.json, TD-TC-012945.step2.cancellation.json, TD-TC-012945.step3.totals.json<br>TC-012955 → TD-TC-012955.step1.auth-only.json, TD-TC-012955.step2.cancellation.json<br>TC-012957 → TD-TC-012957.step1.auth-only.json, TD-TC-012957.step2.completion.json, TD-TC-012957.step3.reversal.json<br>TC-012958 → TD-TC-012958.step1.auth-only.json, TD-TC-012958.step2.completion.json, TD-TC-012958.step3.timeout-reversal.json<br>TC-012961 → TD-TC-012961.step1.auth-only.json, TD-TC-012961.step2.cancellation.json<br>TC-012963 → TD-TC-012963.step1.auth-only.json, TD-TC-012963.step2.cancellation.json, TD-TC-012963.step3.cancellation.json<br>TC-012964 → TD-TC-012964.step1.auth-only.json, TD-TC-012964.step2.cancellation.json<br>TC-012965 → TD-TC-012965.step1.auth-only.json, TD-TC-012965.step2.cancellation.json, TD-TC-012965.step3.totals.json<br>TC-012975 → TD-TC-012975.step1.auth-only.json, TD-TC-012975.step2.cancellation.json<br>TC-012977 → TD-TC-012977.step1.auth-only.json, TD-TC-012977.step2.completion.json, TD-TC-012977.step3.reversal.json<br>TC-012978 → TD-TC-012978.step1.auth-only.json, TD-TC-012978.step2.completion.json, TD-TC-012978.step3.timeout-reversal.json<br>TC-012981 → TD-TC-012981.step1.auth-only.json, TD-TC-012981.step2.cancellation.json<br>TC-012983 → TD-TC-012983.step1.auth-only.json, TD-TC-012983.step2.cancellation.json, TD-TC-012983.step3.cancellation.json<br>TC-012984 → TD-TC-012984.step1.auth-only.json, TD-TC-012984.step2.cancellation.json<br>TC-012985 → TD-TC-012985.step1.auth-only.json, TD-TC-012985.step2.cancellation.json, TD-TC-012985.step3.totals.json<br>TC-012995 → TD-TC-012995.step1.auth-only.json, TD-TC-012995.step2.cancellation.json<br>TC-012997 → TD-TC-012997.step1.auth-only.json, TD-TC-012997.step2.completion.json, TD-TC-012997.step3.reversal.json<br>TC-012998 → TD-TC-012998.step1.auth-only.json, TD-TC-012998.step2.completion.json, TD-TC-012998.step3.timeout-reversal.json<br>TC-013001 → TD-TC-013001.step1.auth-only.json, TD-TC-013001.step2.cancellation.json<br>TC-013003 → TD-TC-013003.step1.auth-only.json, TD-TC-013003.step2.cancellation.json, TD-TC-013003.step3.cancellation.json<br>TC-013004 → TD-TC-013004.step1.auth-only.json, TD-TC-013004.step2.cancellation.json<br>TC-013005 → TD-TC-013005.step1.auth-only.json, TD-TC-013005.step2.cancellation.json, TD-TC-013005.step3.totals.json<br>TC-013015 → TD-TC-013015.step1.moto-auth-only.json, TD-TC-013015.step2.cancellation.json<br>TC-013017 → TD-TC-013017.step1.moto-auth-only.json, TD-TC-013017.step2.cancellation.json, TD-TC-013017.step3.cancellation.json<br>TC-013018 → TD-TC-013018.step1.moto-auth-only.json, TD-TC-013018.step2.cancellation.json<br>TC-013019 → TD-TC-013019.step1.moto-auth-only.json, TD-TC-013019.step2.cancellation.json, TD-TC-013019.step3.totals.json<br>TC-013024 → TD-TC-013024.json<br>TC-013025 → TD-TC-013025.json<br>TC-013026 → TD-TC-013026.json<br>TC-013027 → TD-TC-013027.json<br>TC-013028 → TD-TC-013028.json<br>TC-013029 → TD-TC-013029.json<br>TC-013041 → TD-TC-013041.step1.moto-auth-only.json, TD-TC-013041.step2.cancellation.json<br>TC-013043 → TD-TC-013043.step1.moto-auth-only.json, TD-TC-013043.step2.cancellation.json, TD-TC-013043.step3.cancellation.json<br>TC-013044 → TD-TC-013044.step1.moto-auth-only.json, TD-TC-013044.step2.cancellation.json<br>TC-013045 → TD-TC-013045.step1.moto-auth-only.json, TD-TC-013045.step2.cancellation.json, TD-TC-013045.step3.totals.json<br>TC-013051 → TD-TC-013051.json<br>TC-013052 → TD-TC-013052.step1.return.json, TD-TC-013052.step2.void-return.json<br>TC-013053 → TD-TC-013053.step1.return.json, TD-TC-013053.step2.void-return.json<br>TC-013054 → TD-TC-013054.step1.return.json, TD-TC-013054.step2.void-return.json<br>TC-013055 → TD-TC-013055.step1.return.json, TD-TC-013055.step2.void-return.json, TD-TC-013055.step3.void-return.json<br>TC-013056 → TD-TC-013056.step1.return.json, TD-TC-013056.step2.void-return.json, TD-TC-013056.step3.totals.json<br>TC-013057 → TD-TC-013057.step1.return.json, TD-TC-013057.step2.totals.json<br>TC-013058 → TD-TC-013058.json<br>TC-013060 → TD-TC-013060.json<br>TC-013061 → TD-TC-013061.step1.return.json, TD-TC-013061.step2.void-return.json<br>TC-013062 → TD-TC-013062.step1.return.json, TD-TC-013062.step2.void-return.json<br>TC-013063 → TD-TC-013063.step1.return.json, TD-TC-013063.step2.void-return.json<br>TC-013064 → TD-TC-013064.step1.return.json, TD-TC-013064.step2.void-return.json, TD-TC-013064.step3.void-return.json<br>TC-013065 → TD-TC-013065.step1.return.json, TD-TC-013065.step2.void-return.json, TD-TC-013065.step3.totals.json<br>TC-013066 → TD-TC-013066.step1.return.json, TD-TC-013066.step2.totals.json<br>TC-013067 → TD-TC-013067.json<br>TC-013069 → TD-TC-013069.json<br>TC-013070 → TD-TC-013070.step1.return.json, TD-TC-013070.step2.void-return.json<br>TC-013071 → TD-TC-013071.step1.return.json, TD-TC-013071.step2.void-return.json<br>TC-013072 → TD-TC-013072.step1.return.json, TD-TC-013072.step2.void-return.json<br>TC-013073 → TD-TC-013073.step1.return.json, TD-TC-013073.step2.void-return.json, TD-TC-013073.step3.void-return.json<br>TC-013074 → TD-TC-013074.step1.return.json, TD-TC-013074.step2.void-return.json, TD-TC-013074.step3.totals.json<br>TC-013075 → TD-TC-013075.step1.return.json, TD-TC-013075.step2.totals.json<br>TC-013077 → TD-TC-013077.step1.return.json, TD-TC-013077.step2.void-return.json<br>TC-013078 → TD-TC-013078.json<br>TC-013079 → TD-TC-013079.step1.return.json, TD-TC-013079.step2.void-return.json<br>TC-013080 → TD-TC-013080.step1.return.json, TD-TC-013080.step2.void-return.json<br>TC-013081 → TD-TC-013081.step1.return.json, TD-TC-013081.step2.void-return.json<br>TC-013082 → TD-TC-013082.step1.return.json, TD-TC-013082.step2.void-return.json, TD-TC-013082.step3.void-return.json<br>TC-013083 → TD-TC-013083.step1.return.json, TD-TC-013083.step2.void-return.json, TD-TC-013083.step3.totals.json<br>TC-013084 → TD-TC-013084.step1.return.json, TD-TC-013084.step2.totals.json<br>TC-013086 → TD-TC-013086.json<br>TC-013087 → TD-TC-013087.step1.return.json, TD-TC-013087.step2.void-return.json<br>TC-013088 → TD-TC-013088.step1.return.json, TD-TC-013088.step2.void-return.json<br>TC-013089 → TD-TC-013089.step1.return.json, TD-TC-013089.step2.void-return.json<br>TC-013090 → TD-TC-013090.step1.return.json, TD-TC-013090.step2.void-return.json, TD-TC-013090.step3.void-return.json<br>TC-013091 → TD-TC-013091.step1.return.json, TD-TC-013091.step2.void-return.json, TD-TC-013091.step3.totals.json<br>TC-013092 → TD-TC-013092.step1.return.json, TD-TC-013092.step2.totals.json<br>TC-013094 → TD-TC-013094.json<br>TC-013095 → TD-TC-013095.step1.return.json, TD-TC-013095.step2.void-return.json<br>TC-013096 → TD-TC-013096.step1.return.json, TD-TC-013096.step2.void-return.json<br>TC-013097 → TD-TC-013097.step1.return.json, TD-TC-013097.step2.void-return.json<br>TC-013098 → TD-TC-013098.step1.return.json, TD-TC-013098.step2.void-return.json, TD-TC-013098.step3.void-return.json<br>TC-013099 → TD-TC-013099.step1.return.json, TD-TC-013099.step2.void-return.json, TD-TC-013099.step3.totals.json<br>TC-013100 → TD-TC-013100.step1.return.json, TD-TC-013100.step2.totals.json<br>TC-013102 → TD-TC-013102.json<br>TC-013103 → TD-TC-013103.step1.return.json, TD-TC-013103.step2.void-return.json<br>TC-013104 → TD-TC-013104.step1.return.json, TD-TC-013104.step2.void-return.json<br>TC-013105 → TD-TC-013105.step1.return.json, TD-TC-013105.step2.void-return.json<br>TC-013106 → TD-TC-013106.step1.return.json, TD-TC-013106.step2.void-return.json, TD-TC-013106.step3.void-return.json<br>TC-013107 → TD-TC-013107.step1.return.json, TD-TC-013107.step2.void-return.json, TD-TC-013107.step3.totals.json<br>TC-013108 → TD-TC-013108.step1.return.json, TD-TC-013108.step2.totals.json<br>TC-013110 → TD-TC-013110.json<br>TC-013111 → TD-TC-013111.step1.return.json, TD-TC-013111.step2.void-return.json<br>TC-013112 → TD-TC-013112.step1.return.json, TD-TC-013112.step2.void-return.json<br>TC-013113 → TD-TC-013113.step1.return.json, TD-TC-013113.step2.void-return.json<br>TC-013114 → TD-TC-013114.step1.return.json, TD-TC-013114.step2.void-return.json, TD-TC-013114.step3.void-return.json<br>TC-013115 → TD-TC-013115.step1.return.json, TD-TC-013115.step2.void-return.json, TD-TC-013115.step3.totals.json<br>TC-013116 → TD-TC-013116.step1.return.json, TD-TC-013116.step2.totals.json<br>TC-013118 → TD-TC-013118.json<br>TC-013119 → TD-TC-013119.step1.balance-inquiry.json, TD-TC-013119.step2.totals.json<br>TC-013120 → TD-TC-013120.json<br>TC-013122 → TD-TC-013122.json<br>TC-013123 → TD-TC-013123.step1.balance-inquiry.json, TD-TC-013123.step2.totals.json<br>TC-013124 → TD-TC-013124.json<br>TC-013126 → TD-TC-013126.json<br>TC-013127 → TD-TC-013127.step1.balance-inquiry.json, TD-TC-013127.step2.totals.json<br>TC-013129 → TD-TC-013129.json<br>TC-013130 → TD-TC-013130.step1.balance-inquiry.json, TD-TC-013130.step2.totals.json<br>TC-013132 → TD-TC-013132.json<br>TC-013133 → TD-TC-013133.step1.balance-inquiry.json, TD-TC-013133.step2.totals.json<br>TC-013135 → TD-TC-013135.json<br>TC-013136 → TD-TC-013136.step1.balance-inquiry.json, TD-TC-013136.step2.totals.json<br>TC-013138 → TD-TC-013138.json<br>TC-013139 → TD-TC-013139.step1.balance-inquiry.json, TD-TC-013139.step2.totals.json<br>TC-013141 → TD-TC-013141.json<br>TC-013142 → TD-TC-013142.step1.balance-inquiry.json, TD-TC-013142.step2.totals.json<br>TC-013173 → TD-TC-013173.step1.purchase.json, TD-TC-013173.step2.reversal.json, TD-TC-013173.step3.reversal.json<br>TC-013177 → TD-TC-013177.step1.purchase.json, TD-TC-013177.step2.reversal.json, TD-TC-013177.step3.reversal.json<br>TC-013181 → TD-TC-013181.step1.purchase.json, TD-TC-013181.step2.reversal.json, TD-TC-013181.step3.reversal.json<br>TC-013184 → TD-TC-013184.step1.purchase.json, TD-TC-013184.step2.reversal.json, TD-TC-013184.step3.reversal.json<br>TC-013187 → TD-TC-013187.step1.purchase.json, TD-TC-013187.step2.reversal.json, TD-TC-013187.step3.reversal.json<br>TC-013190 → TD-TC-013190.step1.purchase.json, TD-TC-013190.step2.reversal.json, TD-TC-013190.step3.reversal.json<br>TC-013193 → TD-TC-013193.step1.purchase.json, TD-TC-013193.step2.reversal.json, TD-TC-013193.step3.reversal.json<br>TC-013209 → TD-TC-013209.json<br>TC-013210 → TD-TC-013210.json<br>TC-013211 → TD-TC-013211.json<br>TC-013212 → TD-TC-013212.json<br>TC-013213 → TD-TC-013213.json<br>TC-013214 → TD-TC-013214.json<br>TC-013215 → TD-TC-013215.json<br>TC-013217 → TD-TC-013217.step1.purchase.json, TD-TC-013217.step2.timeout-reversal.json<br>TC-013218 → TD-TC-013218.step1.purchase.json, TD-TC-013218.step2.timeout-reversal.json, TD-TC-013218.step3.timeout-reversal.json<br>TC-013223 → TD-TC-013223.step1.purchase.json, TD-TC-013223.step2.timeout-reversal.json<br>TC-013224 → TD-TC-013224.step1.purchase.json, TD-TC-013224.step2.timeout-reversal.json, TD-TC-013224.step3.timeout-reversal.json<br>TC-013229 → TD-TC-013229.step1.purchase.json, TD-TC-013229.step2.timeout-reversal.json<br>TC-013230 → TD-TC-013230.step1.purchase.json, TD-TC-013230.step2.timeout-reversal.json, TD-TC-013230.step3.timeout-reversal.json<br>TC-013234 → TD-TC-013234.step1.purchase.json, TD-TC-013234.step2.timeout-reversal.json<br>TC-013235 → TD-TC-013235.step1.purchase.json, TD-TC-013235.step2.timeout-reversal.json, TD-TC-013235.step3.timeout-reversal.json<br>TC-013239 → TD-TC-013239.step1.purchase.json, TD-TC-013239.step2.timeout-reversal.json<br>TC-013240 → TD-TC-013240.step1.purchase.json, TD-TC-013240.step2.timeout-reversal.json, TD-TC-013240.step3.timeout-reversal.json<br>TC-013244 → TD-TC-013244.step1.auth-only.json, TD-TC-013244.step2.cancellation.json<br>TC-013246 → TD-TC-013246.step1.auth-only.json, TD-TC-013246.step2.completion.json, TD-TC-013246.step3.timeout-reversal.json<br>TC-013249 → TD-TC-013249.step1.auth-only.json, TD-TC-013249.step2.cancellation.json<br>TC-013253 → TD-TC-013253.step1.auth-only.json, TD-TC-013253.step2.cancellation.json, TD-TC-013253.step3.cancellation.json<br>TC-013256 → TD-TC-013256.step1.auth-only.json, TD-TC-013256.step2.cancellation.json<br>TC-013258 → TD-TC-013258.step1.auth-only.json, TD-TC-013258.step2.completion.json, TD-TC-013258.step3.timeout-reversal.json<br>TC-013261 → TD-TC-013261.step1.auth-only.json, TD-TC-013261.step2.cancellation.json<br>TC-013265 → TD-TC-013265.step1.auth-only.json, TD-TC-013265.step2.cancellation.json, TD-TC-013265.step3.cancellation.json<br>TC-013267 → TD-TC-013267.step1.auth-only.json, TD-TC-013267.step2.cancellation.json<br>TC-013270 → TD-TC-013270.step1.auth-only.json, TD-TC-013270.step2.cancellation.json<br>TC-013272 → TD-TC-013272.step1.auth-only.json, TD-TC-013272.step2.completion.json, TD-TC-013272.step3.timeout-reversal.json<br>TC-013275 → TD-TC-013275.step1.auth-only.json, TD-TC-013275.step2.cancellation.json<br>TC-013277 → TD-TC-013277.step1.auth-only.json, TD-TC-013277.step2.cancellation.json, TD-TC-013277.step3.cancellation.json<br>TC-013280 → TD-TC-013280.step1.auth-only.json, TD-TC-013280.step2.cancellation.json<br>TC-013282 → TD-TC-013282.step1.auth-only.json, TD-TC-013282.step2.completion.json, TD-TC-013282.step3.timeout-reversal.json<br>TC-013285 → TD-TC-013285.step1.auth-only.json, TD-TC-013285.step2.cancellation.json<br>TC-013287 → TD-TC-013287.step1.auth-only.json, TD-TC-013287.step2.cancellation.json, TD-TC-013287.step3.cancellation.json<br>TC-013290 → TD-TC-013290.step1.auth-only.json, TD-TC-013290.step2.cancellation.json<br>TC-013292 → TD-TC-013292.step1.auth-only.json, TD-TC-013292.step2.completion.json, TD-TC-013292.step3.timeout-reversal.json<br>TC-013295 → TD-TC-013295.step1.auth-only.json, TD-TC-013295.step2.cancellation.json<br>TC-013297 → TD-TC-013297.step1.auth-only.json, TD-TC-013297.step2.cancellation.json, TD-TC-013297.step3.cancellation.json<br>TC-013301 → TD-TC-013301.step1.purchase.json, TD-TC-013301.step2.timeout-reversal.json<br>TC-013302 → TD-TC-013302.step1.purchase.json, TD-TC-013302.step2.timeout-reversal.json, TD-TC-013302.step3.timeout-reversal.json<br>TC-013307 → TD-TC-013307.step1.purchase.json, TD-TC-013307.step2.timeout-reversal.json<br>TC-013308 → TD-TC-013308.step1.purchase.json, TD-TC-013308.step2.timeout-reversal.json, TD-TC-013308.step3.timeout-reversal.json<br>TC-013312 → TD-TC-013312.step1.purchase.json, TD-TC-013312.step2.timeout-reversal.json<br>TC-013313 → TD-TC-013313.step1.purchase.json, TD-TC-013313.step2.timeout-reversal.json, TD-TC-013313.step3.timeout-reversal.json<br>TC-013316 → TD-TC-013316.step1.purchase.json, TD-TC-013316.step2.timeout-reversal.json<br>TC-013317 → TD-TC-013317.step1.purchase.json, TD-TC-013317.step2.timeout-reversal.json, TD-TC-013317.step3.timeout-reversal.json<br>TC-013320 → TD-TC-013320.step1.purchase.json, TD-TC-013320.step2.timeout-reversal.json<br>TC-013321 → TD-TC-013321.step1.purchase.json, TD-TC-013321.step2.timeout-reversal.json, TD-TC-013321.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-012487.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012488** (BR2_TS1_TC25)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-012488.step1.purchase.json`, `TD-TC-012488.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012488.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4781248594276133`**<br>• **Card Discretionary Block Data** = **`270720182772990`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012488.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`4781248594276133`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 24](<../../../../30_11_11_full_run/visa_credit/test_cases/test_cases.jsonl#L24>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**50 TCs** (Main)<br>TC-012489 → TD-TC-012489.step1.purchase.json, TD-TC-012489.step2.void.json<br>TC-012490 → TD-TC-012490.step1.purchase.json, TD-TC-012490.step2.split-tender.json<br>TC-012494 → TD-TC-012494.step1.purchase.json, TD-TC-012494.step2.timeout-reversal.json<br>TC-012535 → TD-TC-012535.step1.purchase.json, TD-TC-012535.step2.void.json<br>TC-012536 → TD-TC-012536.step1.purchase.json, TD-TC-012536.step2.split-tender.json<br>TC-012540 → TD-TC-012540.step1.purchase.json, TD-TC-012540.step2.timeout-reversal.json<br>TC-012579 → TD-TC-012579.step1.purchase.json, TD-TC-012579.step2.void.json<br>TC-012580 → TD-TC-012580.step1.purchase.json, TD-TC-012580.step2.split-tender.json<br>TC-012584 → TD-TC-012584.step1.purchase.json, TD-TC-012584.step2.timeout-reversal.json<br>TC-012629 → TD-TC-012629.step1.purchase.json, TD-TC-012629.step2.void.json<br>TC-012630 → TD-TC-012630.step1.purchase.json, TD-TC-012630.step2.split-tender.json<br>TC-012634 → TD-TC-012634.step1.purchase.json, TD-TC-012634.step2.timeout-reversal.json<br>TC-012669 → TD-TC-012669.step1.purchase.json, TD-TC-012669.step2.void.json<br>TC-012670 → TD-TC-012670.step1.purchase.json, TD-TC-012670.step2.split-tender.json<br>TC-012674 → TD-TC-012674.step1.purchase.json, TD-TC-012674.step2.timeout-reversal.json<br>TC-012710 → TD-TC-012710.step1.purchase.json, TD-TC-012710.step2.void.json<br>TC-012711 → TD-TC-012711.step1.purchase.json, TD-TC-012711.step2.split-tender.json<br>TC-012715 → TD-TC-012715.step1.purchase.json, TD-TC-012715.step2.timeout-reversal.json<br>TC-012751 → TD-TC-012751.step1.purchase.json, TD-TC-012751.step2.void.json<br>TC-012752 → TD-TC-012752.step1.purchase.json, TD-TC-012752.step2.split-tender.json<br>TC-012756 → TD-TC-012756.step1.purchase.json, TD-TC-012756.step2.timeout-reversal.json<br>TC-012796 → TD-TC-012796.step1.purchase.json, TD-TC-012796.step2.void.json<br>TC-012797 → TD-TC-012797.step1.purchase.json, TD-TC-012797.step2.split-tender.json<br>TC-012801 → TD-TC-012801.step1.purchase.json, TD-TC-012801.step2.timeout-reversal.json<br>TC-012853 → TD-TC-012853.step1.auth-only.json, TD-TC-012853.step2.cancellation.json<br>TC-012854 → TD-TC-012854.step1.auth-only.json, TD-TC-012854.step2.split-tender.json<br>TC-012876 → TD-TC-012876.step1.auth-only.json, TD-TC-012876.step2.cancellation.json<br>TC-012877 → TD-TC-012877.step1.auth-only.json, TD-TC-012877.step2.split-tender.json<br>TC-012901 → TD-TC-012901.step1.auth-only.json, TD-TC-012901.step2.cancellation.json<br>TC-012902 → TD-TC-012902.step1.auth-only.json, TD-TC-012902.step2.split-tender.json<br>TC-012921 → TD-TC-012921.step1.auth-only.json, TD-TC-012921.step2.cancellation.json<br>TC-012922 → TD-TC-012922.step1.auth-only.json, TD-TC-012922.step2.split-tender.json<br>TC-012941 → TD-TC-012941.step1.auth-only.json, TD-TC-012941.step2.cancellation.json<br>TC-012942 → TD-TC-012942.step1.auth-only.json, TD-TC-012942.step2.split-tender.json<br>TC-012961 → TD-TC-012961.step1.auth-only.json, TD-TC-012961.step2.cancellation.json<br>TC-012962 → TD-TC-012962.step1.auth-only.json, TD-TC-012962.step2.split-tender.json<br>TC-012981 → TD-TC-012981.step1.auth-only.json, TD-TC-012981.step2.cancellation.json<br>TC-012982 → TD-TC-012982.step1.auth-only.json, TD-TC-012982.step2.split-tender.json<br>TC-013001 → TD-TC-013001.step1.auth-only.json, TD-TC-013001.step2.cancellation.json<br>TC-013002 → TD-TC-013002.step1.auth-only.json, TD-TC-013002.step2.split-tender.json<br>TC-013249 → TD-TC-013249.step1.auth-only.json, TD-TC-013249.step2.cancellation.json<br>TC-013250 → TD-TC-013250.step1.auth-only.json, TD-TC-013250.step2.split-tender.json<br>TC-013261 → TD-TC-013261.step1.auth-only.json, TD-TC-013261.step2.cancellation.json<br>TC-013262 → TD-TC-013262.step1.auth-only.json, TD-TC-013262.step2.split-tender.json<br>TC-013275 → TD-TC-013275.step1.auth-only.json, TD-TC-013275.step2.cancellation.json<br>TC-013276 → TD-TC-013276.step1.auth-only.json, TD-TC-013276.step2.split-tender.json<br>TC-013285 → TD-TC-013285.step1.auth-only.json, TD-TC-013285.step2.cancellation.json<br>TC-013286 → TD-TC-013286.step1.auth-only.json, TD-TC-013286.step2.split-tender.json<br>TC-013295 → TD-TC-013295.step1.auth-only.json, TD-TC-013295.step2.cancellation.json<br>TC-013296 → TD-TC-013296.step1.auth-only.json, TD-TC-013296.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012489** (BR2_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-012489.step1.purchase.json`, `TD-TC-012489.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-012489.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`083`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`311120119874489`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124891`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-012489.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`4729054883658659`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`124891`**<br>• **Approval Number** = **`EH0MNK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 25](<../../../../30_11_11_full_run/visa_credit/test_cases/test_cases.jsonl#L25>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**43 TCs** (Main)<br>TC-012466 → TD-TC-012466.json<br>TC-012472 → TD-TC-012472.json<br>TC-012473 → TD-TC-012473.json<br>TC-012477 → TD-TC-012477.json<br>TC-012511 → TD-TC-012511.json<br>TC-012517 → TD-TC-012517.json<br>TC-012518 → TD-TC-012518.json<br>TC-012522 → TD-TC-012522.json<br>TC-012555 → TD-TC-012555.json<br>TC-012562 → TD-TC-012562.json<br>TC-012566 → TD-TC-012566.json<br>TC-012597 → TD-TC-012597.json<br>TC-012606 → TD-TC-012606.json<br>TC-012613 → TD-TC-012613.json<br>TC-012617 → TD-TC-012617.json<br>TC-012645 → TD-TC-012645.json<br>TC-012652 → TD-TC-012652.json<br>TC-012656 → TD-TC-012656.json<br>TC-012687 → TD-TC-012687.json<br>TC-012694 → TD-TC-012694.json<br>TC-012698 → TD-TC-012698.json<br>TC-012727 → TD-TC-012727.json<br>TC-012734 → TD-TC-012734.json<br>TC-012738 → TD-TC-012738.json<br>TC-012773 → TD-TC-012773.json<br>TC-012780 → TD-TC-012780.json<br>TC-012784 → TD-TC-012784.json<br>TC-013024 → TD-TC-013024.json<br>TC-013025 → TD-TC-013025.json<br>TC-013026 → TD-TC-013026.json<br>TC-013027 → TD-TC-013027.json<br>TC-013028 → TD-TC-013028.json<br>TC-013029 → TD-TC-013029.json<br>TC-013300 → TD-TC-013300.json<br>TC-013306 → TD-TC-013306.json<br>TC-013337 → TD-TC-013337.json<br>TC-013338 → TD-TC-013338.json<br>TC-013340 → TD-TC-013340.json<br>TC-013342 → TD-TC-013342.json<br>TC-013343 → TD-TC-013343.json<br>TC-013344 → TD-TC-013344.json<br>TC-013346 → TD-TC-013346.json<br>TC-013348 → TD-TC-013348.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012466** (BR2_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-012466.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4870813597449052`**<br>• **Card Discretionary Block Data** = **`311220132172596`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`124661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/visa_credit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013347 → TD-TC-013347.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013347** (BR2_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-013347.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`4200959848357098`**<br>• **Card Discretionary Block Data** = **`280120198262813`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 843](<../../../../30_11_11_full_run/visa_credit/test_cases/test_cases.jsonl#L843>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A6 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `8f82ee17`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 111Y (sub-table 11 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `5a29fa2b`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 111Y (sub-table 11 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `85c3670e`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 111Y (sub-table 11 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `c4105137`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 111Y (sub-table 11 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-012508/012552/012594: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 111Y (sub-table 11 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-013343`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C2 (30-11): opened TD-TC-013343.json: magnetic-stripe CAT Authorization Only (negative 'Prompt Code omitted', Table 005 = 021) sends only an MMYY expiry 0228; precedent D-13 (expiry-only card data on chip/stripe tests) is NEEDS_SME.<br><br>**Action:** track data for a magstripe read<br><br>**Recorded review:** `1e01b3ec`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013343** (BR2_TS175_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-013343.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0228` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-013343.json: magnetic-stripe CAT Authorization Only (negative 'Prompt Code omitted', Table 005 = 021) sends only an MMYY expiry 0228; precedent D-13 (expiry-only card data on chip/stripe tests) is NEEDS_SME. ⚠️<br><br>**Step 4: Action.** track data for a magstripe read

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-013013`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened TD-TC-013013 step1 (Mail/Phone Auth Only, Txn B) and step2 (Txn 6); the test case's own SME_QUESTION says the spec does not state this completion or its transaction code (precedent S-xx).<br><br>**Action:** completion code of a Mail/Phone Auth Only<br><br>**Recorded review:** `7ed82d4f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013013** (BR2_TS19_TC4)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013013.step1.moto-auth-only.json`, `TD-TC-013013.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `6020` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-013013 step1 (Mail/Phone Auth Only, Txn B) and step2 (Txn 6); the test case's own SME_QUESTION says the spec does not state this completion or its transaction code (precedent S-xx). ⚠️<br><br>**Step 4: Action.** completion code of a Mail/Phone Auth Only

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-012487`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-012487 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `eb14d61b`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012487** (BR2_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-012487.step1.purchase.json`, `TD-TC-012487.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `INFER, value null, acceptable 0/2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-012487 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-012860`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C8 (30-11): opened TD-TC-012860 step1 (EMV Auth Only with Segment 130) and step2 completion (no Segment 130, CDBD 2707); no rule opened decides whether the completion needs chip data (precedent S-xx).<br><br>**Action:** chip data on completion?<br><br>**Recorded review:** `498ec98c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-012860 step1 (EMV Auth Only with Segment 130) and step2 completion (no Segment 130, CDBD 2707); no rule opened decides whether the completion needs chip data (precedent S-xx). ⚠️<br><br>**Step 4: Action.** chip data on completion?

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-012727`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-012727.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 0730; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `d8101120`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012727** (BR2_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012727.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0730` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-012727.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 0730; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-012860`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): opened TD-TC-012860 steps 1-3 (auth only, completion, totals with CC only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx).<br><br>**Action:** AO bucket rule after completion<br><br>**Recorded review:** `80b630d7`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012860** (BR2_TS11_TC21)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-012860.step1.auth-only.json`, `TD-TC-012860.step2.completion.json`, `TD-TC-012860.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only CC bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-012860 steps 1-3 (auth only, completion, totals with CC only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx). ⚠️<br><br>**Step 4: Action.** AO bucket rule after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-013057`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C11 (30-11): opened TD-TC-013057 steps 1-2: Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx).<br><br>**Action:** sign of negative net totals<br><br>**Recorded review:** `52fb0509`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013057** (BR2_TS21_TC7)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-013057.step1.return.json`, `TD-TC-013057.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000 after Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-013057 steps 1-2: Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx). ⚠️<br><br>**Step 4: Action.** sign of negative net totals

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**48 TCs** (Main)<br>TC-012482 → TD-TC-012482.step1.purchase.json, TD-TC-012482.step2.reversal.json<br>TC-012484 → TD-TC-012484.step1.purchase.json, TD-TC-012484.step2.timeout-reversal.json<br>TC-012527 → TD-TC-012527.step1.purchase.json, TD-TC-012527.step2.reversal.json<br>TC-012529 → TD-TC-012529.step1.purchase.json, TD-TC-012529.step2.timeout-reversal.json<br>TC-012571 → TD-TC-012571.step1.purchase.json, TD-TC-012571.step2.reversal.json<br>TC-012573 → TD-TC-012573.step1.purchase.json, TD-TC-012573.step2.timeout-reversal.json<br>TC-012622 → TD-TC-012622.step1.purchase.json, TD-TC-012622.step2.reversal.json<br>TC-012624 → TD-TC-012624.step1.purchase.json, TD-TC-012624.step2.timeout-reversal.json<br>TC-012661 → TD-TC-012661.step1.purchase.json, TD-TC-012661.step2.reversal.json<br>TC-012663 → TD-TC-012663.step1.purchase.json, TD-TC-012663.step2.timeout-reversal.json<br>TC-012703 → TD-TC-012703.step1.purchase.json, TD-TC-012703.step2.reversal.json<br>TC-012705 → TD-TC-012705.step1.purchase.json, TD-TC-012705.step2.timeout-reversal.json<br>TC-012743 → TD-TC-012743.step1.purchase.json, TD-TC-012743.step2.reversal.json<br>TC-012745 → TD-TC-012745.step1.purchase.json, TD-TC-012745.step2.timeout-reversal.json<br>TC-012789 → TD-TC-012789.step1.purchase.json, TD-TC-012789.step2.reversal.json<br>TC-012791 → TD-TC-012791.step1.purchase.json, TD-TC-012791.step2.timeout-reversal.json<br>TC-012815 → TD-TC-012815.step1.moto-purchase.json, TD-TC-012815.step2.moto-reversal.json<br>TC-012817 → TD-TC-012817.step1.moto-purchase.json, TD-TC-012817.step2.timeout-reversal.json<br>TC-012829 → TD-TC-012829.step1.moto-purchase.json, TD-TC-012829.step2.moto-reversal.json<br>TC-012831 → TD-TC-012831.step1.moto-purchase.json, TD-TC-012831.step2.timeout-reversal.json<br>TC-012844 → TD-TC-012844.step1.auth-only.json, TD-TC-012844.step2.cancellation.json<br>TC-012846 → TD-TC-012846.step1.auth-only.json, TD-TC-012846.step2.completion.json<br>TC-012867 → TD-TC-012867.step1.auth-only.json, TD-TC-012867.step2.cancellation.json<br>TC-012869 → TD-TC-012869.step1.auth-only.json, TD-TC-012869.step2.completion.json<br>TC-012892 → TD-TC-012892.step1.auth-only.json, TD-TC-012892.step2.cancellation.json<br>TC-012894 → TD-TC-012894.step1.auth-only.json, TD-TC-012894.step2.completion.json<br>TC-012912 → TD-TC-012912.step1.auth-only.json, TD-TC-012912.step2.cancellation.json<br>TC-012914 → TD-TC-012914.step1.auth-only.json, TD-TC-012914.step2.completion.json<br>TC-012932 → TD-TC-012932.step1.auth-only.json, TD-TC-012932.step2.cancellation.json<br>TC-012934 → TD-TC-012934.step1.auth-only.json, TD-TC-012934.step2.completion.json<br>TC-012952 → TD-TC-012952.step1.auth-only.json, TD-TC-012952.step2.cancellation.json<br>TC-012954 → TD-TC-012954.step1.auth-only.json, TD-TC-012954.step2.completion.json<br>TC-012972 → TD-TC-012972.step1.auth-only.json, TD-TC-012972.step2.cancellation.json<br>TC-012974 → TD-TC-012974.step1.auth-only.json, TD-TC-012974.step2.completion.json<br>TC-012992 → TD-TC-012992.step1.auth-only.json, TD-TC-012992.step2.cancellation.json<br>TC-012994 → TD-TC-012994.step1.auth-only.json, TD-TC-012994.step2.completion.json<br>TC-013012 → TD-TC-013012.step1.moto-auth-only.json, TD-TC-013012.step2.cancellation.json<br>TC-013014 → TD-TC-013014.step1.moto-auth-only.json, TD-TC-013014.step2.completion.json<br>TC-013038 → TD-TC-013038.step1.moto-auth-only.json, TD-TC-013038.step2.cancellation.json<br>TC-013040 → TD-TC-013040.step1.moto-auth-only.json, TD-TC-013040.step2.completion.json<br>TC-013053 → TD-TC-013053.step1.return.json, TD-TC-013053.step2.void-return.json<br>TC-013062 → TD-TC-013062.step1.return.json, TD-TC-013062.step2.void-return.json<br>TC-013071 → TD-TC-013071.step1.return.json, TD-TC-013071.step2.void-return.json<br>TC-013080 → TD-TC-013080.step1.return.json, TD-TC-013080.step2.void-return.json<br>TC-013088 → TD-TC-013088.step1.return.json, TD-TC-013088.step2.void-return.json<br>TC-013096 → TD-TC-013096.step1.return.json, TD-TC-013096.step2.void-return.json<br>TC-013104 → TD-TC-013104.step1.return.json, TD-TC-013104.step2.void-return.json<br>TC-013112 → TD-TC-013112.step1.return.json, TD-TC-013112.step2.void-return.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012482** (BR2_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-012482.step1.purchase.json`, `TD-TC-012482.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-012482.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-012489 → TD-TC-012489.step1.purchase.json, TD-TC-012489.step2.void.json<br>TC-012490 → TD-TC-012490.step1.purchase.json, TD-TC-012490.step2.split-tender.json<br>TC-012535 → TD-TC-012535.step1.purchase.json, TD-TC-012535.step2.void.json<br>TC-012536 → TD-TC-012536.step1.purchase.json, TD-TC-012536.step2.split-tender.json<br>TC-012579 → TD-TC-012579.step1.purchase.json, TD-TC-012579.step2.void.json<br>TC-012580 → TD-TC-012580.step1.purchase.json, TD-TC-012580.step2.split-tender.json<br>TC-012629 → TD-TC-012629.step1.purchase.json, TD-TC-012629.step2.void.json<br>TC-012630 → TD-TC-012630.step1.purchase.json, TD-TC-012630.step2.split-tender.json<br>TC-012669 → TD-TC-012669.step1.purchase.json, TD-TC-012669.step2.void.json<br>TC-012670 → TD-TC-012670.step1.purchase.json, TD-TC-012670.step2.split-tender.json<br>TC-012710 → TD-TC-012710.step1.purchase.json, TD-TC-012710.step2.void.json<br>TC-012711 → TD-TC-012711.step1.purchase.json, TD-TC-012711.step2.split-tender.json<br>TC-012751 → TD-TC-012751.step1.purchase.json, TD-TC-012751.step2.void.json<br>TC-012752 → TD-TC-012752.step1.purchase.json, TD-TC-012752.step2.split-tender.json<br>TC-012796 → TD-TC-012796.step1.purchase.json, TD-TC-012796.step2.void.json<br>TC-012797 → TD-TC-012797.step1.purchase.json, TD-TC-012797.step2.split-tender.json<br>TC-012853 → TD-TC-012853.step1.auth-only.json, TD-TC-012853.step2.cancellation.json<br>TC-012854 → TD-TC-012854.step1.auth-only.json, TD-TC-012854.step2.split-tender.json<br>TC-012876 → TD-TC-012876.step1.auth-only.json, TD-TC-012876.step2.cancellation.json<br>TC-012877 → TD-TC-012877.step1.auth-only.json, TD-TC-012877.step2.split-tender.json<br>TC-012901 → TD-TC-012901.step1.auth-only.json, TD-TC-012901.step2.cancellation.json<br>TC-012902 → TD-TC-012902.step1.auth-only.json, TD-TC-012902.step2.split-tender.json<br>TC-012921 → TD-TC-012921.step1.auth-only.json, TD-TC-012921.step2.cancellation.json<br>TC-012922 → TD-TC-012922.step1.auth-only.json, TD-TC-012922.step2.split-tender.json<br>TC-012941 → TD-TC-012941.step1.auth-only.json, TD-TC-012941.step2.cancellation.json<br>TC-012942 → TD-TC-012942.step1.auth-only.json, TD-TC-012942.step2.split-tender.json<br>TC-012961 → TD-TC-012961.step1.auth-only.json, TD-TC-012961.step2.cancellation.json<br>TC-012962 → TD-TC-012962.step1.auth-only.json, TD-TC-012962.step2.split-tender.json<br>TC-012981 → TD-TC-012981.step1.auth-only.json, TD-TC-012981.step2.cancellation.json<br>TC-012982 → TD-TC-012982.step1.auth-only.json, TD-TC-012982.step2.split-tender.json<br>TC-013001 → TD-TC-013001.step1.auth-only.json, TD-TC-013001.step2.cancellation.json<br>TC-013002 → TD-TC-013002.step1.auth-only.json, TD-TC-013002.step2.split-tender.json<br>TC-013249 → TD-TC-013249.step1.auth-only.json, TD-TC-013249.step2.cancellation.json<br>TC-013250 → TD-TC-013250.step1.auth-only.json, TD-TC-013250.step2.split-tender.json<br>TC-013261 → TD-TC-013261.step1.auth-only.json, TD-TC-013261.step2.cancellation.json<br>TC-013262 → TD-TC-013262.step1.auth-only.json, TD-TC-013262.step2.split-tender.json<br>TC-013275 → TD-TC-013275.step1.auth-only.json, TD-TC-013275.step2.cancellation.json<br>TC-013276 → TD-TC-013276.step1.auth-only.json, TD-TC-013276.step2.split-tender.json<br>TC-013285 → TD-TC-013285.step1.auth-only.json, TD-TC-013285.step2.cancellation.json<br>TC-013286 → TD-TC-013286.step1.auth-only.json, TD-TC-013286.step2.split-tender.json<br>TC-013295 → TD-TC-013295.step1.auth-only.json, TD-TC-013295.step2.cancellation.json<br>TC-013296 → TD-TC-013296.step1.auth-only.json, TD-TC-013296.step2.split-tender.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Step 1 needs a partial-approval test card (Other points to confirm).**<br><br>Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012489** (BR2_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-012489.step1.purchase.json`, `TD-TC-012489.step2.void.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test case step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F` ⚠️<br><br>**Step 3: Conclusion.** Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00. ⚠️<br><br>**Step 4: Action.** Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-012481`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-012481 steps 1-2: card type 020 Visa Credit, PAN 4097646178495327 starts with 4 and passes the Luhn check; the validator applies the MasterCard 51-55/2221-2720 range, which does not apply to a Visa card.<br><br>**Conclusion:** Visa PAN with valid check digit<br><br>**Recorded review:** `4ea3d662`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012481** (BR2_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-012481.step1.purchase.json`, `TD-TC-012481.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Account Number`<br><br>**Step 2: What the test data sends / setup.** `4097646178495327` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-012481 steps 1-2: card type 020 Visa Credit, PAN 4097646178495327 starts with 4 and passes the Luhn check; the validator applies the MasterCard 51-55/2221-2720 range, which does not apply to a Visa card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Visa PAN with valid check digit

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-012465`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-012465.json: card type 020 Visa Credit, PAN 4870813597449052 starts with 4 and passes the Luhn check; the MasterCard range the validator applies does not fit a Visa card.<br><br>**Conclusion:** Visa PAN with valid check digit<br><br>**Recorded review:** `f17e7107`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012465** (BR2_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-012465.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Account Number`<br><br>**Step 2: What the test data sends / setup.** `4870813597449052` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-012465.json: card type 020 Visa Credit, PAN 4870813597449052 starts with 4 and passes the Luhn check; the MasterCard range the validator applies does not fit a Visa card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Visa PAN with valid check digit

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-013339`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-013339.json and record: the objective is 'required segment 100 Standard Message Data Segment omitted' and no Segment 100 is sent, so there is no 'different terminal' (precedent C-07).<br><br>**Conclusion:** n/a - no 'different terminal'<br><br>**Recorded review:** `a60b709a`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013339** (BR2_TS29_TC1)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-013339.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-013339.json and record: the objective is 'required segment 100 Standard Message Data Segment omitted' and no Segment 100 is sent, so there is no 'different terminal' (precedent C-07).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - no 'different terminal'

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-012507`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main E2 (30-11): opened TD-TC-012507.json: card type 020 Visa Credit, declared stand-in PAN 4489588974125235 starts with 4 and passes the Luhn check, so it is format-valid; the MasterCard range the validator applies does not fit a Visa card.<br><br>**Conclusion:** Visa PAN with valid check digit<br><br>**Recorded review:** `8391442e`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012507** (BR2_TS1_TC44)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-012507.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Account Number`<br><br>**Step 2: What the test data sends / setup.** `4489588974125235` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E2 (30-11): opened TD-TC-012507.json: card type 020 Visa Credit, declared stand-in PAN 4489588974125235 starts with 4 and passes the Luhn check, so it is format-valid; the MasterCard range the validator applies does not fit a Visa card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Visa PAN with valid check digit

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-012598`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main E4 (30-11): opened TD-TC-012598.json: card type 020 Visa Credit, declared stand-in PAN 4313430775532446 starts with 4 and passes the Luhn check; the MasterCard range the validator applies does not fit a Visa card.<br><br>**Conclusion:** Visa PAN with valid check digit<br><br>**Recorded review:** `353c7c59`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/visa_credit/Visa_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-012598** (BR2_TS3_TC39)<br>**Name:** *"BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (DAF (Digital Authentication Framework) Indicator) → issuer_decides"*<br>**Goal:** Issuer outcome: Purchase/Capture sending Merchant Supplementary Data, issuer returns DAF Indicator 01 (DAF (Digital Authentication Framework) Indicator)<br>**File:** `TD-TC-012598.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Account Number`<br><br>**Step 2: What the test data sends / setup.** `4313430775532446` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main E4 (30-11): opened TD-TC-012598.json: card type 020 Visa Credit, declared stand-in PAN 4313430775532446 starts with 4 and passes the Luhn check; the MasterCard range the validator applies does not fit a Visa card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Visa PAN with valid check digit

</td>
</tr>
</tbody>
</table>
