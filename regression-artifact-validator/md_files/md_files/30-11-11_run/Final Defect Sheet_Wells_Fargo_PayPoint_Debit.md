# Run Set 30-11-2026: Defect Sheet (Wells Fargo PayPoint Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl>) (253 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data>) (453 files)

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

**Main:** `atl105-full-generated-3eb6e0b32e`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wells_fargo_paypoint_debit:main:20261201-160615-0a17a0` (status `finalized`)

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

**Main:** [Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md>) · easy-read: [Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md>)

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

12-14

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (4 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

8-11

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

12-14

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

Generated from the finalized batch(es) `wells_fargo_paypoint_debit@20261201-160615-0a17a0`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**12 TCs** (Main)<br>TC-030110 → TD-TC-030110.step1.auth-only.json, TD-TC-030110.step2.completion.json, TD-TC-030110.step3.totals.json<br>TC-030111 → TD-TC-030111.step1.auth-only.json, TD-TC-030111.step2.totals.json<br>TC-030149 → TD-TC-030149.step1.auth-only.json, TD-TC-030149.step2.completion.json, TD-TC-030149.step3.totals.json<br>TC-030150 → TD-TC-030150.step1.auth-only.json, TD-TC-030150.step2.totals.json<br>TC-030184 → TD-TC-030184.step1.auth-only.json, TD-TC-030184.step2.completion.json, TD-TC-030184.step3.totals.json<br>TC-030185 → TD-TC-030185.step1.auth-only.json, TD-TC-030185.step2.totals.json<br>TC-030219 → TD-TC-030219.step1.auth-only.json, TD-TC-030219.step2.completion.json, TD-TC-030219.step3.totals.json<br>TC-030220 → TD-TC-030220.step1.auth-only.json, TD-TC-030220.step2.totals.json<br>TC-030232 → TD-TC-030232.step1.return.json, TD-TC-030232.step2.void-return.json, TD-TC-030232.step3.totals.json<br>TC-030241 → TD-TC-030241.step1.return.json, TD-TC-030241.step2.void-return.json, TD-TC-030241.step3.totals.json<br>TC-030250 → TD-TC-030250.step1.return.json, TD-TC-030250.step2.void-return.json, TD-TC-030250.step3.totals.json<br>TC-030259 → TD-TC-030259.step1.return.json, TD-TC-030259.step2.void-return.json, TD-TC-030259.step3.totals.json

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
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030110** (BR44_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-030110.step1.auth-only.json`, `TD-TC-030110.step2.completion.json`, `TD-TC-030110.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030110.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5532636109449139`**<br>• **Card Discretionary Block Data** = **`29081014036502462410`**<br>• **Encrypted PIN Block Data** = **`0A55726657967263524DAD12AD1404483C99`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`301101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030110.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5532636109449139`**<br>• **Card Discretionary Block Data** = **`2908`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`301101`**<br>• **Approval Number** = **`HURNQG`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-030110.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`FQ3E728J`**<br>• **Software Version** = **`0QGNT3R4`**<br>• **Firmware Version** = **`R8LSES1J`**<br>• **Sequence Number** = **`301102`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`DB  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-030110.step3.totals.json line 5](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data/TD-TC-030110.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**73 TCs** (Main)<br>TC-030010 → TD-TC-030010.step1.purchase.json, TD-TC-030010.step2.reversal.json<br>TC-030011 → TD-TC-030011.step1.purchase.json, TD-TC-030011.step2.timeout-reversal.json<br>TC-030012 → TD-TC-030012.step1.purchase.json, TD-TC-030012.step2.timeout-reversal.json<br>TC-030013 → TD-TC-030013.step1.purchase.json, TD-TC-030013.step2.timeout-reversal.json<br>TC-030017 → TD-TC-030017.step1.purchase.json, TD-TC-030017.step2.timeout-reversal.json, TD-TC-030017.step3.timeout-reversal.json<br>TC-030018 → TD-TC-030018.step1.purchase.json, TD-TC-030018.step2.timeout-reversal.json<br>TC-030027 → TD-TC-030027.step1.purchase.json, TD-TC-030027.step2.reversal.json<br>TC-030028 → TD-TC-030028.step1.purchase.json, TD-TC-030028.step2.reversal.json<br>TC-030029 → TD-TC-030029.step1.purchase.json, TD-TC-030029.step2.timeout-reversal.json<br>TC-030030 → TD-TC-030030.step1.purchase.json, TD-TC-030030.step2.timeout-reversal.json<br>TC-030031 → TD-TC-030031.step1.purchase.json, TD-TC-030031.step2.timeout-reversal.json<br>TC-030035 → TD-TC-030035.step1.purchase.json, TD-TC-030035.step2.timeout-reversal.json, TD-TC-030035.step3.timeout-reversal.json<br>TC-030036 → TD-TC-030036.step1.purchase.json, TD-TC-030036.step2.timeout-reversal.json<br>TC-030045 → TD-TC-030045.step1.purchase.json, TD-TC-030045.step2.reversal.json<br>TC-030046 → TD-TC-030046.step1.purchase.json, TD-TC-030046.step2.reversal.json<br>TC-030047 → TD-TC-030047.step1.purchase.json, TD-TC-030047.step2.timeout-reversal.json<br>TC-030048 → TD-TC-030048.step1.purchase.json, TD-TC-030048.step2.timeout-reversal.json<br>TC-030049 → TD-TC-030049.step1.purchase.json, TD-TC-030049.step2.timeout-reversal.json<br>TC-030053 → TD-TC-030053.step1.purchase.json, TD-TC-030053.step2.timeout-reversal.json, TD-TC-030053.step3.timeout-reversal.json<br>TC-030054 → TD-TC-030054.step1.purchase.json, TD-TC-030054.step2.timeout-reversal.json<br>TC-030063 → TD-TC-030063.step1.purchase.json, TD-TC-030063.step2.reversal.json<br>TC-030064 → TD-TC-030064.step1.purchase.json, TD-TC-030064.step2.reversal.json<br>TC-030065 → TD-TC-030065.step1.purchase.json, TD-TC-030065.step2.timeout-reversal.json<br>TC-030066 → TD-TC-030066.step1.purchase.json, TD-TC-030066.step2.timeout-reversal.json<br>TC-030067 → TD-TC-030067.step1.purchase.json, TD-TC-030067.step2.timeout-reversal.json<br>TC-030071 → TD-TC-030071.step1.purchase.json, TD-TC-030071.step2.timeout-reversal.json, TD-TC-030071.step3.timeout-reversal.json<br>TC-030072 → TD-TC-030072.step1.purchase.json, TD-TC-030072.step2.timeout-reversal.json<br>TC-030096 → TD-TC-030096.step1.auth-only.json, TD-TC-030096.step2.cancellation.json<br>TC-030097 → TD-TC-030097.step1.auth-only.json, TD-TC-030097.step2.cancellation.json<br>TC-030098 → TD-TC-030098.step1.auth-only.json, TD-TC-030098.step2.completion.json<br>TC-030099 → TD-TC-030099.step1.auth-only.json, TD-TC-030099.step2.completion.json<br>TC-030108 → TD-TC-030108.step1.auth-only.json, TD-TC-030108.step2.cancellation.json, TD-TC-030108.step3.cancellation.json<br>TC-030112 → TD-TC-030112.step1.auth-only.json, TD-TC-030112.step2.completion.json<br>TC-030119 → TD-TC-030119.json<br>TC-030135 → TD-TC-030135.step1.auth-only.json, TD-TC-030135.step2.cancellation.json<br>TC-030136 → TD-TC-030136.step1.auth-only.json, TD-TC-030136.step2.cancellation.json<br>TC-030137 → TD-TC-030137.step1.auth-only.json, TD-TC-030137.step2.completion.json<br>TC-030138 → TD-TC-030138.step1.auth-only.json, TD-TC-030138.step2.completion.json<br>TC-030147 → TD-TC-030147.step1.auth-only.json, TD-TC-030147.step2.cancellation.json, TD-TC-030147.step3.cancellation.json<br>TC-030151 → TD-TC-030151.step1.auth-only.json, TD-TC-030151.step2.completion.json<br>TC-030170 → TD-TC-030170.step1.auth-only.json, TD-TC-030170.step2.cancellation.json<br>TC-030171 → TD-TC-030171.step1.auth-only.json, TD-TC-030171.step2.cancellation.json<br>TC-030172 → TD-TC-030172.step1.auth-only.json, TD-TC-030172.step2.completion.json<br>TC-030173 → TD-TC-030173.step1.auth-only.json, TD-TC-030173.step2.completion.json<br>TC-030182 → TD-TC-030182.step1.auth-only.json, TD-TC-030182.step2.cancellation.json, TD-TC-030182.step3.cancellation.json<br>TC-030186 → TD-TC-030186.step1.auth-only.json, TD-TC-030186.step2.completion.json<br>TC-030205 → TD-TC-030205.step1.auth-only.json, TD-TC-030205.step2.cancellation.json<br>TC-030206 → TD-TC-030206.step1.auth-only.json, TD-TC-030206.step2.cancellation.json<br>TC-030207 → TD-TC-030207.step1.auth-only.json, TD-TC-030207.step2.completion.json<br>TC-030208 → TD-TC-030208.step1.auth-only.json, TD-TC-030208.step2.completion.json<br>TC-030217 → TD-TC-030217.step1.auth-only.json, TD-TC-030217.step2.cancellation.json, TD-TC-030217.step3.cancellation.json<br>TC-030221 → TD-TC-030221.step1.auth-only.json, TD-TC-030221.step2.completion.json<br>TC-030228 → TD-TC-030228.step1.return.json, TD-TC-030228.step2.void-return.json<br>TC-030229 → TD-TC-030229.step1.return.json, TD-TC-030229.step2.void-return.json<br>TC-030231 → TD-TC-030231.step1.return.json, TD-TC-030231.step2.void-return.json, TD-TC-030231.step3.void-return.json<br>TC-030237 → TD-TC-030237.step1.return.json, TD-TC-030237.step2.void-return.json<br>TC-030238 → TD-TC-030238.step1.return.json, TD-TC-030238.step2.void-return.json<br>TC-030240 → TD-TC-030240.step1.return.json, TD-TC-030240.step2.void-return.json, TD-TC-030240.step3.void-return.json<br>TC-030246 → TD-TC-030246.step1.return.json, TD-TC-030246.step2.void-return.json<br>TC-030247 → TD-TC-030247.step1.return.json, TD-TC-030247.step2.void-return.json<br>TC-030249 → TD-TC-030249.step1.return.json, TD-TC-030249.step2.void-return.json, TD-TC-030249.step3.void-return.json<br>TC-030255 → TD-TC-030255.step1.return.json, TD-TC-030255.step2.void-return.json<br>TC-030256 → TD-TC-030256.step1.return.json, TD-TC-030256.step2.void-return.json<br>TC-030258 → TD-TC-030258.step1.return.json, TD-TC-030258.step2.void-return.json, TD-TC-030258.step3.void-return.json<br>TC-030288 → TD-TC-030288.step1.purchase.json, TD-TC-030288.step2.reversal.json, TD-TC-030288.step3.reversal.json<br>TC-030290 → TD-TC-030290.step1.purchase.json, TD-TC-030290.step2.reversal.json, TD-TC-030290.step3.reversal.json<br>TC-030292 → TD-TC-030292.step1.purchase.json, TD-TC-030292.step2.reversal.json, TD-TC-030292.step3.reversal.json<br>TC-030294 → TD-TC-030294.step1.purchase.json, TD-TC-030294.step2.reversal.json, TD-TC-030294.step3.reversal.json<br>TC-030313 → TD-TC-030313.json<br>TC-030314 → TD-TC-030314.json<br>TC-030315 → TD-TC-030315.json<br>TC-030317 → TD-TC-030317.json<br>TC-030319 → TD-TC-030319.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-030009.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030010** (BR44_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030010.step1.purchase.json`, `TD-TC-030010.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030010.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5560951435520015`**<br>• **Card Discretionary Block Data** = **`31071017017072076810`**<br>• **Encrypted PIN Block Data** = **`CCFD281ADE723DD92420645A9C50B415D694`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030010.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5560951435520015`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300101`**<br>• **Approval Number** = **`25L721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030010.step1.purchase.json line 10](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data/TD-TC-030010.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-030314 → TD-TC-030314.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030314** (BR44_TS13_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined"*<br>**Goal:** Required field Product Code sent empty<br>**File:** `TD-TC-030314.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `120`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `011`<br>• **Account Number** = **`5560837470340684`**<br>• **Card Discretionary Block Data** = **`28031013495999472710`**<br>• **Encrypted PIN Block Data** = **`90EA99DB5E5C84A6A95BCD58E4DEB535C697`**<br>• **Sequence Number** = **`303141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-030314.json line 27](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data/TD-TC-030314.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-030008 → TD-TC-030008.json<br>TC-030014 → TD-TC-030014.json<br>TC-030015 → TD-TC-030015.step1.purchase.json, TD-TC-030015.step2.reversal.json<br>TC-030016 → TD-TC-030016.step1.purchase.json, TD-TC-030016.step2.timeout-reversal.json<br>TC-030019 → TD-TC-030019.step1.purchase.json, TD-TC-030019.step2.timeout-reversal.json<br>TC-030020 → TD-TC-030020.step1.purchase.json, TD-TC-030020.step2.timeout-reversal.json<br>TC-030021 → TD-TC-030021.step1.purchase.json, TD-TC-030021.step2.timeout-reversal.json, TD-TC-030021.step3.timeout-reversal.json, TD-TC-030021.step4.timeout-reversal.json<br>TC-030022 → TD-TC-030022.step1.purchase.json, TD-TC-030022.step2.reversal.json, TD-TC-030022.step3.totals.json<br>TC-030023 → TD-TC-030023.step1.purchase.json, TD-TC-030023.step2.totals.json<br>TC-030026 → TD-TC-030026.json<br>TC-030032 → TD-TC-030032.json<br>TC-030033 → TD-TC-030033.step1.purchase.json, TD-TC-030033.step2.reversal.json<br>TC-030034 → TD-TC-030034.step1.purchase.json, TD-TC-030034.step2.timeout-reversal.json<br>TC-030037 → TD-TC-030037.step1.purchase.json, TD-TC-030037.step2.timeout-reversal.json<br>TC-030038 → TD-TC-030038.step1.purchase.json, TD-TC-030038.step2.timeout-reversal.json<br>TC-030039 → TD-TC-030039.step1.purchase.json, TD-TC-030039.step2.timeout-reversal.json, TD-TC-030039.step3.timeout-reversal.json, TD-TC-030039.step4.timeout-reversal.json<br>TC-030040 → TD-TC-030040.step1.purchase.json, TD-TC-030040.step2.reversal.json, TD-TC-030040.step3.totals.json<br>TC-030041 → TD-TC-030041.step1.purchase.json, TD-TC-030041.step2.totals.json<br>TC-030044 → TD-TC-030044.json<br>TC-030050 → TD-TC-030050.json<br>TC-030051 → TD-TC-030051.step1.purchase.json, TD-TC-030051.step2.reversal.json<br>TC-030052 → TD-TC-030052.step1.purchase.json, TD-TC-030052.step2.timeout-reversal.json<br>TC-030055 → TD-TC-030055.step1.purchase.json, TD-TC-030055.step2.timeout-reversal.json<br>TC-030056 → TD-TC-030056.step1.purchase.json, TD-TC-030056.step2.timeout-reversal.json<br>TC-030057 → TD-TC-030057.step1.purchase.json, TD-TC-030057.step2.timeout-reversal.json, TD-TC-030057.step3.timeout-reversal.json, TD-TC-030057.step4.timeout-reversal.json<br>TC-030058 → TD-TC-030058.step1.purchase.json, TD-TC-030058.step2.reversal.json, TD-TC-030058.step3.totals.json<br>TC-030059 → TD-TC-030059.step1.purchase.json, TD-TC-030059.step2.totals.json<br>TC-030062 → TD-TC-030062.json<br>TC-030068 → TD-TC-030068.json<br>TC-030069 → TD-TC-030069.step1.purchase.json, TD-TC-030069.step2.reversal.json<br>TC-030070 → TD-TC-030070.step1.purchase.json, TD-TC-030070.step2.timeout-reversal.json<br>TC-030073 → TD-TC-030073.step1.purchase.json, TD-TC-030073.step2.timeout-reversal.json<br>TC-030074 → TD-TC-030074.step1.purchase.json, TD-TC-030074.step2.timeout-reversal.json<br>TC-030075 → TD-TC-030075.step1.purchase.json, TD-TC-030075.step2.timeout-reversal.json, TD-TC-030075.step3.timeout-reversal.json, TD-TC-030075.step4.timeout-reversal.json<br>TC-030076 → TD-TC-030076.step1.purchase.json, TD-TC-030076.step2.reversal.json, TD-TC-030076.step3.totals.json<br>TC-030077 → TD-TC-030077.step1.purchase.json, TD-TC-030077.step2.totals.json<br>TC-030080 → TD-TC-030080.step1.auth-only.json, TD-TC-030080.step2.cancellation.json<br>TC-030081 → TD-TC-030081.step1.auth-only.json, TD-TC-030081.step2.completion.json<br>TC-030082 → TD-TC-030082.json<br>TC-030084 → TD-TC-030084.json<br>TC-030085 → TD-TC-030085.json<br>TC-030086 → TD-TC-030086.json<br>TC-030087 → TD-TC-030087.json<br>TC-030088 → TD-TC-030088.json<br>TC-030090 → TD-TC-030090.json<br>TC-030091 → TD-TC-030091.json<br>TC-030092 → TD-TC-030092.json<br>TC-030093 → TD-TC-030093.json<br>TC-030100 → TD-TC-030100.json<br>TC-030102 → TD-TC-030102.step1.auth-only.json, TD-TC-030102.step2.cancellation.json<br>TC-030103 → TD-TC-030103.step1.auth-only.json, TD-TC-030103.step2.completion.json<br>TC-030104 → TD-TC-030104.step1.auth-only.json, TD-TC-030104.step2.completion.json, TD-TC-030104.step3.reversal.json<br>TC-030105 → TD-TC-030105.step1.auth-only.json, TD-TC-030105.step2.completion.json, TD-TC-030105.step3.timeout-reversal.json<br>TC-030106 → TD-TC-030106.step1.auth-only.json, TD-TC-030106.step2.completion.json<br>TC-030107 → TD-TC-030107.step1.auth-only.json, TD-TC-030107.step2.completion.json<br>TC-030109 → TD-TC-030109.step1.auth-only.json, TD-TC-030109.step2.cancellation.json, TD-TC-030109.step3.totals.json<br>TC-030110 → TD-TC-030110.step1.auth-only.json, TD-TC-030110.step2.completion.json, TD-TC-030110.step3.totals.json<br>TC-030111 → TD-TC-030111.step1.auth-only.json, TD-TC-030111.step2.totals.json<br>TC-030113 → TD-TC-030113.json<br>TC-030114 → TD-TC-030114.json<br>TC-030117 → TD-TC-030117.json<br>TC-030118 → TD-TC-030118.json<br>TC-030120 → TD-TC-030120.json<br>TC-030121 → TD-TC-030121.json<br>TC-030123 → TD-TC-030123.json<br>TC-030124 → TD-TC-030124.json<br>TC-030125 → TD-TC-030125.json<br>TC-030126 → TD-TC-030126.json<br>TC-030127 → TD-TC-030127.json<br>TC-030129 → TD-TC-030129.json<br>TC-030130 → TD-TC-030130.json<br>TC-030131 → TD-TC-030131.json<br>TC-030132 → TD-TC-030132.json<br>TC-030139 → TD-TC-030139.json<br>TC-030141 → TD-TC-030141.step1.auth-only.json, TD-TC-030141.step2.cancellation.json<br>TC-030142 → TD-TC-030142.step1.auth-only.json, TD-TC-030142.step2.completion.json<br>TC-030143 → TD-TC-030143.step1.auth-only.json, TD-TC-030143.step2.completion.json, TD-TC-030143.step3.reversal.json<br>TC-030144 → TD-TC-030144.step1.auth-only.json, TD-TC-030144.step2.completion.json, TD-TC-030144.step3.timeout-reversal.json<br>TC-030145 → TD-TC-030145.step1.auth-only.json, TD-TC-030145.step2.completion.json<br>TC-030146 → TD-TC-030146.step1.auth-only.json, TD-TC-030146.step2.completion.json<br>TC-030148 → TD-TC-030148.step1.auth-only.json, TD-TC-030148.step2.cancellation.json, TD-TC-030148.step3.totals.json<br>TC-030149 → TD-TC-030149.step1.auth-only.json, TD-TC-030149.step2.completion.json, TD-TC-030149.step3.totals.json<br>TC-030150 → TD-TC-030150.step1.auth-only.json, TD-TC-030150.step2.totals.json<br>TC-030152 → TD-TC-030152.json<br>TC-030153 → TD-TC-030153.json<br>TC-030156 → TD-TC-030156.json<br>TC-030158 → TD-TC-030158.json<br>TC-030159 → TD-TC-030159.json<br>TC-030160 → TD-TC-030160.json<br>TC-030161 → TD-TC-030161.json<br>TC-030162 → TD-TC-030162.json<br>TC-030164 → TD-TC-030164.json<br>TC-030165 → TD-TC-030165.json<br>TC-030166 → TD-TC-030166.json<br>TC-030167 → TD-TC-030167.json<br>TC-030174 → TD-TC-030174.json<br>TC-030176 → TD-TC-030176.step1.auth-only.json, TD-TC-030176.step2.cancellation.json<br>TC-030177 → TD-TC-030177.step1.auth-only.json, TD-TC-030177.step2.completion.json<br>TC-030178 → TD-TC-030178.step1.auth-only.json, TD-TC-030178.step2.completion.json, TD-TC-030178.step3.reversal.json<br>TC-030179 → TD-TC-030179.step1.auth-only.json, TD-TC-030179.step2.completion.json, TD-TC-030179.step3.timeout-reversal.json<br>TC-030180 → TD-TC-030180.step1.auth-only.json, TD-TC-030180.step2.completion.json<br>TC-030181 → TD-TC-030181.step1.auth-only.json, TD-TC-030181.step2.completion.json<br>TC-030183 → TD-TC-030183.step1.auth-only.json, TD-TC-030183.step2.cancellation.json, TD-TC-030183.step3.totals.json<br>TC-030184 → TD-TC-030184.step1.auth-only.json, TD-TC-030184.step2.completion.json, TD-TC-030184.step3.totals.json<br>TC-030185 → TD-TC-030185.step1.auth-only.json, TD-TC-030185.step2.totals.json<br>TC-030187 → TD-TC-030187.json<br>TC-030188 → TD-TC-030188.json<br>TC-030191 → TD-TC-030191.json<br>TC-030193 → TD-TC-030193.json<br>TC-030194 → TD-TC-030194.json<br>TC-030195 → TD-TC-030195.json<br>TC-030196 → TD-TC-030196.json<br>TC-030197 → TD-TC-030197.json<br>TC-030199 → TD-TC-030199.json<br>TC-030200 → TD-TC-030200.json<br>TC-030201 → TD-TC-030201.json<br>TC-030202 → TD-TC-030202.json<br>TC-030209 → TD-TC-030209.json<br>TC-030211 → TD-TC-030211.step1.auth-only.json, TD-TC-030211.step2.cancellation.json<br>TC-030212 → TD-TC-030212.step1.auth-only.json, TD-TC-030212.step2.completion.json<br>TC-030213 → TD-TC-030213.step1.auth-only.json, TD-TC-030213.step2.completion.json, TD-TC-030213.step3.reversal.json<br>TC-030214 → TD-TC-030214.step1.auth-only.json, TD-TC-030214.step2.completion.json, TD-TC-030214.step3.timeout-reversal.json<br>TC-030215 → TD-TC-030215.step1.auth-only.json, TD-TC-030215.step2.completion.json<br>TC-030216 → TD-TC-030216.step1.auth-only.json, TD-TC-030216.step2.completion.json<br>TC-030218 → TD-TC-030218.step1.auth-only.json, TD-TC-030218.step2.cancellation.json, TD-TC-030218.step3.totals.json<br>TC-030219 → TD-TC-030219.step1.auth-only.json, TD-TC-030219.step2.completion.json, TD-TC-030219.step3.totals.json<br>TC-030220 → TD-TC-030220.step1.auth-only.json, TD-TC-030220.step2.totals.json<br>TC-030222 → TD-TC-030222.json<br>TC-030223 → TD-TC-030223.json<br>TC-030226 → TD-TC-030226.step1.return.json, TD-TC-030226.step2.void-return.json<br>TC-030227 → TD-TC-030227.json<br>TC-030230 → TD-TC-030230.step1.return.json, TD-TC-030230.step2.void-return.json<br>TC-030232 → TD-TC-030232.step1.return.json, TD-TC-030232.step2.void-return.json, TD-TC-030232.step3.totals.json<br>TC-030233 → TD-TC-030233.step1.return.json, TD-TC-030233.step2.totals.json<br>TC-030236 → TD-TC-030236.json<br>TC-030239 → TD-TC-030239.step1.return.json, TD-TC-030239.step2.void-return.json<br>TC-030241 → TD-TC-030241.step1.return.json, TD-TC-030241.step2.void-return.json, TD-TC-030241.step3.totals.json<br>TC-030242 → TD-TC-030242.step1.return.json, TD-TC-030242.step2.totals.json<br>TC-030245 → TD-TC-030245.json<br>TC-030248 → TD-TC-030248.step1.return.json, TD-TC-030248.step2.void-return.json<br>TC-030250 → TD-TC-030250.step1.return.json, TD-TC-030250.step2.void-return.json, TD-TC-030250.step3.totals.json<br>TC-030251 → TD-TC-030251.step1.return.json, TD-TC-030251.step2.totals.json<br>TC-030254 → TD-TC-030254.json<br>TC-030257 → TD-TC-030257.step1.return.json, TD-TC-030257.step2.void-return.json<br>TC-030259 → TD-TC-030259.step1.return.json, TD-TC-030259.step2.void-return.json, TD-TC-030259.step3.totals.json<br>TC-030260 → TD-TC-030260.step1.return.json, TD-TC-030260.step2.totals.json<br>TC-030263 → TD-TC-030263.json<br>TC-030264 → TD-TC-030264.step1.balance-inquiry.json, TD-TC-030264.step2.totals.json<br>TC-030267 → TD-TC-030267.json<br>TC-030268 → TD-TC-030268.step1.balance-inquiry.json, TD-TC-030268.step2.totals.json<br>TC-030271 → TD-TC-030271.json<br>TC-030272 → TD-TC-030272.step1.balance-inquiry.json, TD-TC-030272.step2.totals.json<br>TC-030275 → TD-TC-030275.json<br>TC-030276 → TD-TC-030276.step1.balance-inquiry.json, TD-TC-030276.step2.totals.json<br>TC-030279 → TD-TC-030279.json<br>TC-030280 → TD-TC-030280.json<br>TC-030281 → TD-TC-030281.json<br>TC-030282 → TD-TC-030282.json<br>TC-030283 → TD-TC-030283.json<br>TC-030284 → TD-TC-030284.json<br>TC-030285 → TD-TC-030285.json<br>TC-030286 → TD-TC-030286.json<br>TC-030287 → TD-TC-030287.json<br>TC-030289 → TD-TC-030289.json<br>TC-030291 → TD-TC-030291.json<br>TC-030293 → TD-TC-030293.json<br>TC-030295 → TD-TC-030295.json<br>TC-030297 → TD-TC-030297.json<br>TC-030299 → TD-TC-030299.json<br>TC-030301 → TD-TC-030301.json<br>TC-030303 → TD-TC-030303.json<br>TC-030304 → TD-TC-030304.json<br>TC-030305 → TD-TC-030305.json<br>TC-030306 → TD-TC-030306.json<br>TC-030307 → TD-TC-030307.json<br>TC-030308 → TD-TC-030308.json<br>TC-030309 → TD-TC-030309.json<br>TC-030310 → TD-TC-030310.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0011' has Card Type '011', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-030007.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030008** (BR44_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030008.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011` ⚠️<br>• **Account Number** = **`5532566734855923`**<br>• **Card Discretionary Block Data** = **`27121011772653632510`**<br>• **Encrypted PIN Block Data** = **`C9EE2C49FA94BE90D8F2DB6562CCE0417D38`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0011' has Card Type '011', not 020 (Credit). ⚠️<br>• **Actual** = `0011` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030008.json line 10](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data/TD-TC-030008.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-030023 → TD-TC-030023.step1.purchase.json, TD-TC-030023.step2.totals.json<br>TC-030041 → TD-TC-030041.step1.purchase.json, TD-TC-030041.step2.totals.json<br>TC-030059 → TD-TC-030059.step1.purchase.json, TD-TC-030059.step2.totals.json<br>TC-030077 → TD-TC-030077.step1.purchase.json, TD-TC-030077.step2.totals.json<br>TC-030110 → TD-TC-030110.step1.auth-only.json, TD-TC-030110.step2.completion.json, TD-TC-030110.step3.totals.json<br>TC-030111 → TD-TC-030111.step1.auth-only.json, TD-TC-030111.step2.totals.json<br>TC-030149 → TD-TC-030149.step1.auth-only.json, TD-TC-030149.step2.completion.json, TD-TC-030149.step3.totals.json<br>TC-030150 → TD-TC-030150.step1.auth-only.json, TD-TC-030150.step2.totals.json<br>TC-030184 → TD-TC-030184.step1.auth-only.json, TD-TC-030184.step2.completion.json, TD-TC-030184.step3.totals.json<br>TC-030185 → TD-TC-030185.step1.auth-only.json, TD-TC-030185.step2.totals.json<br>TC-030219 → TD-TC-030219.step1.auth-only.json, TD-TC-030219.step2.completion.json, TD-TC-030219.step3.totals.json<br>TC-030220 → TD-TC-030220.step1.auth-only.json, TD-TC-030220.step2.totals.json<br>TC-030232 → TD-TC-030232.step1.return.json, TD-TC-030232.step2.void-return.json, TD-TC-030232.step3.totals.json<br>TC-030233 → TD-TC-030233.step1.return.json, TD-TC-030233.step2.totals.json<br>TC-030241 → TD-TC-030241.step1.return.json, TD-TC-030241.step2.void-return.json, TD-TC-030241.step3.totals.json<br>TC-030242 → TD-TC-030242.step1.return.json, TD-TC-030242.step2.totals.json<br>TC-030250 → TD-TC-030250.step1.return.json, TD-TC-030250.step2.void-return.json, TD-TC-030250.step3.totals.json<br>TC-030251 → TD-TC-030251.step1.return.json, TD-TC-030251.step2.totals.json<br>TC-030259 → TD-TC-030259.step1.return.json, TD-TC-030259.step2.void-return.json, TD-TC-030259.step3.totals.json<br>TC-030260 → TD-TC-030260.step1.return.json, TD-TC-030260.step2.totals.json<br>TC-030264 → TD-TC-030264.step1.balance-inquiry.json, TD-TC-030264.step2.totals.json<br>TC-030268 → TD-TC-030268.step1.balance-inquiry.json, TD-TC-030268.step2.totals.json<br>TC-030272 → TD-TC-030272.step1.balance-inquiry.json, TD-TC-030272.step2.totals.json<br>TC-030276 → TD-TC-030276.step1.balance-inquiry.json, TD-TC-030276.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030023** (BR44_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-030023.step1.purchase.json`, `TD-TC-030023.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030023.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5560845453811431`**<br>• **Card Discretionary Block Data** = **`31041013390368879810`**<br>• **Encrypted PIN Block Data** = **`CD1FADBE3006683CF3842C0E9185BB578518`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030023.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`CJ1EOD3F`**<br>• **Software Version** = **`503S7174`**<br>• **Firmware Version** = **`1X2AHCH4`**<br>• **Sequence Number** = **`300232`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`DB  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'DB  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `DB  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-030023.step2.totals.json line 20](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_data/TD-TC-030023.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**95 TCs** (Main)<br>TC-030015 → TD-TC-030015.step1.purchase.json, TD-TC-030015.step2.reversal.json<br>TC-030016 → TD-TC-030016.step1.purchase.json, TD-TC-030016.step2.timeout-reversal.json<br>TC-030017 → TD-TC-030017.step1.purchase.json, TD-TC-030017.step2.timeout-reversal.json, TD-TC-030017.step3.timeout-reversal.json<br>TC-030019 → TD-TC-030019.step1.purchase.json, TD-TC-030019.step2.timeout-reversal.json<br>TC-030020 → TD-TC-030020.step1.purchase.json, TD-TC-030020.step2.timeout-reversal.json<br>TC-030021 → TD-TC-030021.step1.purchase.json, TD-TC-030021.step2.timeout-reversal.json, TD-TC-030021.step3.timeout-reversal.json, TD-TC-030021.step4.timeout-reversal.json<br>TC-030022 → TD-TC-030022.step1.purchase.json, TD-TC-030022.step2.reversal.json, TD-TC-030022.step3.totals.json<br>TC-030033 → TD-TC-030033.step1.purchase.json, TD-TC-030033.step2.reversal.json<br>TC-030034 → TD-TC-030034.step1.purchase.json, TD-TC-030034.step2.timeout-reversal.json<br>TC-030035 → TD-TC-030035.step1.purchase.json, TD-TC-030035.step2.timeout-reversal.json, TD-TC-030035.step3.timeout-reversal.json<br>TC-030037 → TD-TC-030037.step1.purchase.json, TD-TC-030037.step2.timeout-reversal.json<br>TC-030038 → TD-TC-030038.step1.purchase.json, TD-TC-030038.step2.timeout-reversal.json<br>TC-030039 → TD-TC-030039.step1.purchase.json, TD-TC-030039.step2.timeout-reversal.json, TD-TC-030039.step3.timeout-reversal.json, TD-TC-030039.step4.timeout-reversal.json<br>TC-030040 → TD-TC-030040.step1.purchase.json, TD-TC-030040.step2.reversal.json, TD-TC-030040.step3.totals.json<br>TC-030051 → TD-TC-030051.step1.purchase.json, TD-TC-030051.step2.reversal.json<br>TC-030052 → TD-TC-030052.step1.purchase.json, TD-TC-030052.step2.timeout-reversal.json<br>TC-030053 → TD-TC-030053.step1.purchase.json, TD-TC-030053.step2.timeout-reversal.json, TD-TC-030053.step3.timeout-reversal.json<br>TC-030055 → TD-TC-030055.step1.purchase.json, TD-TC-030055.step2.timeout-reversal.json<br>TC-030056 → TD-TC-030056.step1.purchase.json, TD-TC-030056.step2.timeout-reversal.json<br>TC-030057 → TD-TC-030057.step1.purchase.json, TD-TC-030057.step2.timeout-reversal.json, TD-TC-030057.step3.timeout-reversal.json, TD-TC-030057.step4.timeout-reversal.json<br>TC-030058 → TD-TC-030058.step1.purchase.json, TD-TC-030058.step2.reversal.json, TD-TC-030058.step3.totals.json<br>TC-030069 → TD-TC-030069.step1.purchase.json, TD-TC-030069.step2.reversal.json<br>TC-030070 → TD-TC-030070.step1.purchase.json, TD-TC-030070.step2.timeout-reversal.json<br>TC-030071 → TD-TC-030071.step1.purchase.json, TD-TC-030071.step2.timeout-reversal.json, TD-TC-030071.step3.timeout-reversal.json<br>TC-030073 → TD-TC-030073.step1.purchase.json, TD-TC-030073.step2.timeout-reversal.json<br>TC-030074 → TD-TC-030074.step1.purchase.json, TD-TC-030074.step2.timeout-reversal.json<br>TC-030075 → TD-TC-030075.step1.purchase.json, TD-TC-030075.step2.timeout-reversal.json, TD-TC-030075.step3.timeout-reversal.json, TD-TC-030075.step4.timeout-reversal.json<br>TC-030076 → TD-TC-030076.step1.purchase.json, TD-TC-030076.step2.reversal.json, TD-TC-030076.step3.totals.json<br>TC-030080 → TD-TC-030080.step1.auth-only.json, TD-TC-030080.step2.cancellation.json<br>TC-030102 → TD-TC-030102.step1.auth-only.json, TD-TC-030102.step2.cancellation.json<br>TC-030104 → TD-TC-030104.step1.auth-only.json, TD-TC-030104.step2.completion.json, TD-TC-030104.step3.reversal.json<br>TC-030105 → TD-TC-030105.step1.auth-only.json, TD-TC-030105.step2.completion.json, TD-TC-030105.step3.timeout-reversal.json<br>TC-030108 → TD-TC-030108.step1.auth-only.json, TD-TC-030108.step2.cancellation.json, TD-TC-030108.step3.cancellation.json<br>TC-030109 → TD-TC-030109.step1.auth-only.json, TD-TC-030109.step2.cancellation.json, TD-TC-030109.step3.totals.json<br>TC-030120 → TD-TC-030120.json<br>TC-030141 → TD-TC-030141.step1.auth-only.json, TD-TC-030141.step2.cancellation.json<br>TC-030143 → TD-TC-030143.step1.auth-only.json, TD-TC-030143.step2.completion.json, TD-TC-030143.step3.reversal.json<br>TC-030144 → TD-TC-030144.step1.auth-only.json, TD-TC-030144.step2.completion.json, TD-TC-030144.step3.timeout-reversal.json<br>TC-030147 → TD-TC-030147.step1.auth-only.json, TD-TC-030147.step2.cancellation.json, TD-TC-030147.step3.cancellation.json<br>TC-030148 → TD-TC-030148.step1.auth-only.json, TD-TC-030148.step2.cancellation.json, TD-TC-030148.step3.totals.json<br>TC-030176 → TD-TC-030176.step1.auth-only.json, TD-TC-030176.step2.cancellation.json<br>TC-030178 → TD-TC-030178.step1.auth-only.json, TD-TC-030178.step2.completion.json, TD-TC-030178.step3.reversal.json<br>TC-030179 → TD-TC-030179.step1.auth-only.json, TD-TC-030179.step2.completion.json, TD-TC-030179.step3.timeout-reversal.json<br>TC-030182 → TD-TC-030182.step1.auth-only.json, TD-TC-030182.step2.cancellation.json, TD-TC-030182.step3.cancellation.json<br>TC-030183 → TD-TC-030183.step1.auth-only.json, TD-TC-030183.step2.cancellation.json, TD-TC-030183.step3.totals.json<br>TC-030211 → TD-TC-030211.step1.auth-only.json, TD-TC-030211.step2.cancellation.json<br>TC-030213 → TD-TC-030213.step1.auth-only.json, TD-TC-030213.step2.completion.json, TD-TC-030213.step3.reversal.json<br>TC-030214 → TD-TC-030214.step1.auth-only.json, TD-TC-030214.step2.completion.json, TD-TC-030214.step3.timeout-reversal.json<br>TC-030217 → TD-TC-030217.step1.auth-only.json, TD-TC-030217.step2.cancellation.json, TD-TC-030217.step3.cancellation.json<br>TC-030218 → TD-TC-030218.step1.auth-only.json, TD-TC-030218.step2.cancellation.json, TD-TC-030218.step3.totals.json<br>TC-030226 → TD-TC-030226.step1.return.json, TD-TC-030226.step2.void-return.json<br>TC-030227 → TD-TC-030227.json<br>TC-030228 → TD-TC-030228.step1.return.json, TD-TC-030228.step2.void-return.json<br>TC-030229 → TD-TC-030229.step1.return.json, TD-TC-030229.step2.void-return.json<br>TC-030230 → TD-TC-030230.step1.return.json, TD-TC-030230.step2.void-return.json<br>TC-030231 → TD-TC-030231.step1.return.json, TD-TC-030231.step2.void-return.json, TD-TC-030231.step3.void-return.json<br>TC-030232 → TD-TC-030232.step1.return.json, TD-TC-030232.step2.void-return.json, TD-TC-030232.step3.totals.json<br>TC-030233 → TD-TC-030233.step1.return.json, TD-TC-030233.step2.totals.json<br>TC-030236 → TD-TC-030236.json<br>TC-030237 → TD-TC-030237.step1.return.json, TD-TC-030237.step2.void-return.json<br>TC-030238 → TD-TC-030238.step1.return.json, TD-TC-030238.step2.void-return.json<br>TC-030239 → TD-TC-030239.step1.return.json, TD-TC-030239.step2.void-return.json<br>TC-030240 → TD-TC-030240.step1.return.json, TD-TC-030240.step2.void-return.json, TD-TC-030240.step3.void-return.json<br>TC-030241 → TD-TC-030241.step1.return.json, TD-TC-030241.step2.void-return.json, TD-TC-030241.step3.totals.json<br>TC-030242 → TD-TC-030242.step1.return.json, TD-TC-030242.step2.totals.json<br>TC-030245 → TD-TC-030245.json<br>TC-030246 → TD-TC-030246.step1.return.json, TD-TC-030246.step2.void-return.json<br>TC-030247 → TD-TC-030247.step1.return.json, TD-TC-030247.step2.void-return.json<br>TC-030248 → TD-TC-030248.step1.return.json, TD-TC-030248.step2.void-return.json<br>TC-030249 → TD-TC-030249.step1.return.json, TD-TC-030249.step2.void-return.json, TD-TC-030249.step3.void-return.json<br>TC-030250 → TD-TC-030250.step1.return.json, TD-TC-030250.step2.void-return.json, TD-TC-030250.step3.totals.json<br>TC-030251 → TD-TC-030251.step1.return.json, TD-TC-030251.step2.totals.json<br>TC-030254 → TD-TC-030254.json<br>TC-030255 → TD-TC-030255.step1.return.json, TD-TC-030255.step2.void-return.json<br>TC-030256 → TD-TC-030256.step1.return.json, TD-TC-030256.step2.void-return.json<br>TC-030257 → TD-TC-030257.step1.return.json, TD-TC-030257.step2.void-return.json<br>TC-030258 → TD-TC-030258.step1.return.json, TD-TC-030258.step2.void-return.json, TD-TC-030258.step3.void-return.json<br>TC-030259 → TD-TC-030259.step1.return.json, TD-TC-030259.step2.void-return.json, TD-TC-030259.step3.totals.json<br>TC-030260 → TD-TC-030260.step1.return.json, TD-TC-030260.step2.totals.json<br>TC-030263 → TD-TC-030263.json<br>TC-030264 → TD-TC-030264.step1.balance-inquiry.json, TD-TC-030264.step2.totals.json<br>TC-030267 → TD-TC-030267.json<br>TC-030268 → TD-TC-030268.step1.balance-inquiry.json, TD-TC-030268.step2.totals.json<br>TC-030271 → TD-TC-030271.json<br>TC-030272 → TD-TC-030272.step1.balance-inquiry.json, TD-TC-030272.step2.totals.json<br>TC-030275 → TD-TC-030275.json<br>TC-030276 → TD-TC-030276.step1.balance-inquiry.json, TD-TC-030276.step2.totals.json<br>TC-030288 → TD-TC-030288.step1.purchase.json, TD-TC-030288.step2.reversal.json, TD-TC-030288.step3.reversal.json<br>TC-030290 → TD-TC-030290.step1.purchase.json, TD-TC-030290.step2.reversal.json, TD-TC-030290.step3.reversal.json<br>TC-030292 → TD-TC-030292.step1.purchase.json, TD-TC-030292.step2.reversal.json, TD-TC-030292.step3.reversal.json<br>TC-030294 → TD-TC-030294.step1.purchase.json, TD-TC-030294.step2.reversal.json, TD-TC-030294.step3.reversal.json<br>TC-030303 → TD-TC-030303.json<br>TC-030304 → TD-TC-030304.json<br>TC-030305 → TD-TC-030305.json<br>TC-030306 → TD-TC-030306.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030007.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030015** (BR44_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-030015.step1.purchase.json`, `TD-TC-030015.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030015.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `011`<br>• **Account Number** = **`5561658001783476`**<br>• **Card Discretionary Block Data** = **`30091010131944204110`**<br>• **Encrypted PIN Block Data** = **`CFBEDCA05CB5D28F0AA707A1E4441E4AD849`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-030015.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `011`<br>• **Account Number** = **`5561658001783476`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300151`**<br>• **Approval Number** = **`323UQF`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 9](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L9>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-030082 → TD-TC-030082.json<br>TC-030090 → TD-TC-030090.json<br>TC-030100 → TD-TC-030100.json<br>TC-030121 → TD-TC-030121.json<br>TC-030129 → TD-TC-030129.json<br>TC-030139 → TD-TC-030139.json<br>TC-030156 → TD-TC-030156.json<br>TC-030164 → TD-TC-030164.json<br>TC-030174 → TD-TC-030174.json<br>TC-030191 → TD-TC-030191.json<br>TC-030199 → TD-TC-030199.json<br>TC-030209 → TD-TC-030209.json<br>TC-030313 → TD-TC-030313.json<br>TC-030314 → TD-TC-030314.json<br>TC-030315 → TD-TC-030315.json<br>TC-030317 → TD-TC-030317.json<br>TC-030319 → TD-TC-030319.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030082** (BR44_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved"*<br>**Goal:** Happy path: Authorization Only approved<br>**File:** `TD-TC-030082.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `011`<br>• **Account Number** = **`5533528412771748`**<br>• **Card Discretionary Block Data** = **`29101015137744096610`**<br>• **Encrypted PIN Block Data** = **`DC6E357637F217B93335E2ECCF362A2541BE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`300821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[8]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 68](<../../../../30_11_11_full_run/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl#L68>)) → `spec_basis[8]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Main**<br>`TC-030010`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TC-030010; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value).<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `64d0fd87`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030010** (BR44_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030010.step1.purchase.json`, `TD-TC-030010.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-030010; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value). ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**Main**<br>`TC-030007`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C6 (30-11): opened TC-030007; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `9d012493`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030007** (BR44_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-030007.step1.purchase.json`, `TD-TC-030007.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-030007; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-030110`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C7 (30-11): opened TC-030110; whether an AO bucket remains after the Auth Only is completed is not decided by a rule (precedent: S-xx NEEDS_SME).<br><br>**Action:** AO bucket after completion - to confirm<br><br>**Recorded review:** `b2f4005a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030110** (BR44_TS5_TC26)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-030110.step1.auth-only.json`, `TD-TC-030110.step2.completion.json`, `TD-TC-030110.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only DB bucket sent` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-030110; whether an AO bucket remains after the Auth Only is completed is not decided by a rule (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** AO bucket after completion - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-030233`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C8 (30-11): opened TC-030233; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME).<br><br>**Action:** negative net amount - representation not stated<br><br>**Recorded review:** `a7bd7bc4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030233** (BR44_TS9_TC8)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-030233.step1.return.json`, `TD-TC-030233.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount, Grand Total`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-030233; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** negative net amount - representation not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-030009`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TC-030009; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' from Appendix E-2b (code E-2b 011), the request carries an Encrypted PIN Block, so a PIN debit Debit card type is valid and 020 Credit is not required.<br><br>**Conclusion:** 020 (validator)<br><br>**Recorded review:** `9c35908c`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030009** (BR44_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030009.step1.purchase.json`, `TD-TC-030009.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-030009; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' from Appendix E-2b (code E-2b 011), the request carries an Encrypted PIN Block, so a PIN debit Debit card type is valid and 020 Credit is not required.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-030119`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C3 (30-11): opened TC-030119; the validator cites the credit list (Section 10.1.2), but this is a Debit card (011) and the debit list on ATL105 2026-3 PDF p.95 (printed 10-18) does not include Mail/Phone Reversal, so the negative premise has a basis.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `79d75f44`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030119** (BR44_TS5_TC33)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Wells Fargo PayPoint Debit card (transaction not supported) → declined<br>**File:** `TD-TC-030119.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-030119; the validator cites the credit list (Section 10.1.2), but this is a Debit card (011) and the debit list on ATL105 2026-3 PDF p.95 (printed 10-18) does not include Mail/Phone Reversal, so the negative premise has a basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-030007`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TC-030007; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' (Appendix E-2b) on a PIN debit request with Encrypted PIN Block; a valid card type, the validator's 020 expectation is wrong.<br><br>**Conclusion:** 020 (validator)<br><br>**Recorded review:** `27cdf04b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_debit/Wells_Fargo_PayPoint_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030007** (BR44_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-030007.step1.purchase.json`, `TD-TC-030007.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0011` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-030007; Prompt Code 0011 = Transaction Type 0 + Card Type 011 'Debit' (Appendix E-2b) on a PIN debit request with Encrypted PIN Block; a valid card type, the validator's 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
</tbody>
</table>
