# Run Set 30-11-2026: Defect Sheet (Voyager Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/voyager_fleet/test_cases/test_cases.jsonl>) (472 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/voyager_fleet/test_data>) (740 files)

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

**Main:** `atl105-full-generated-f62952a1c7`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `voyager_fleet:main:20261201-160441-d69bcc` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 470

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Voyager_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Voyager_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md>)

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

1-10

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

11-14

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

15-26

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

27-28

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

§ Main: all 14 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-14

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

15-26

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

27-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `voyager_fleet@20261201-160441-d69bcc`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**44 TCs** (Main)<br>TC-050129 → TD-TC-050129.step1.purchase.json, TD-TC-050129.step2.reversal.json<br>TC-050130 → TD-TC-050130.step1.purchase.json, TD-TC-050130.step2.reversal.json<br>TC-050131 → TD-TC-050131.step1.purchase.json, TD-TC-050131.step2.timeout-reversal.json<br>TC-050132 → TD-TC-050132.step1.purchase.json, TD-TC-050132.step2.timeout-reversal.json<br>TC-050134 → TD-TC-050134.step1.purchase.json, TD-TC-050134.step2.reversal.json<br>TC-050135 → TD-TC-050135.step1.purchase.json, TD-TC-050135.step2.timeout-reversal.json<br>TC-050136 → TD-TC-050136.step1.purchase.json, TD-TC-050136.step2.timeout-reversal.json, TD-TC-050136.step3.timeout-reversal.json<br>TC-050137 → TD-TC-050137.step1.purchase.json, TD-TC-050137.step2.timeout-reversal.json<br>TC-050138 → TD-TC-050138.step1.purchase.json, TD-TC-050138.step2.timeout-reversal.json<br>TC-050139 → TD-TC-050139.step1.purchase.json, TD-TC-050139.step2.timeout-reversal.json<br>TC-050140 → TD-TC-050140.step1.purchase.json, TD-TC-050140.step2.timeout-reversal.json, TD-TC-050140.step3.timeout-reversal.json, TD-TC-050140.step4.timeout-reversal.json<br>TC-050141 → TD-TC-050141.step1.purchase.json, TD-TC-050141.step2.reversal.json, TD-TC-050141.step3.totals.json<br>TC-050143 → TD-TC-050143.step1.purchase.json, TD-TC-050143.step2.reversal.json<br>TC-050144 → TD-TC-050144.step1.purchase.json, TD-TC-050144.step2.reversal.json<br>TC-050145 → TD-TC-050145.step1.purchase.json, TD-TC-050145.step2.timeout-reversal.json<br>TC-050146 → TD-TC-050146.step1.purchase.json, TD-TC-050146.step2.timeout-reversal.json<br>TC-050148 → TD-TC-050148.step1.purchase.json, TD-TC-050148.step2.reversal.json<br>TC-050149 → TD-TC-050149.step1.purchase.json, TD-TC-050149.step2.timeout-reversal.json<br>TC-050150 → TD-TC-050150.step1.purchase.json, TD-TC-050150.step2.timeout-reversal.json, TD-TC-050150.step3.timeout-reversal.json<br>TC-050151 → TD-TC-050151.step1.purchase.json, TD-TC-050151.step2.timeout-reversal.json<br>TC-050152 → TD-TC-050152.step1.purchase.json, TD-TC-050152.step2.timeout-reversal.json<br>TC-050153 → TD-TC-050153.step1.purchase.json, TD-TC-050153.step2.timeout-reversal.json<br>TC-050154 → TD-TC-050154.step1.purchase.json, TD-TC-050154.step2.timeout-reversal.json, TD-TC-050154.step3.timeout-reversal.json, TD-TC-050154.step4.timeout-reversal.json<br>TC-050155 → TD-TC-050155.step1.purchase.json, TD-TC-050155.step2.reversal.json, TD-TC-050155.step3.totals.json<br>TC-050157 → TD-TC-050157.step1.purchase.json, TD-TC-050157.step2.reversal.json<br>TC-050158 → TD-TC-050158.step1.purchase.json, TD-TC-050158.step2.reversal.json<br>TC-050159 → TD-TC-050159.step1.purchase.json, TD-TC-050159.step2.timeout-reversal.json<br>TC-050160 → TD-TC-050160.step1.purchase.json, TD-TC-050160.step2.timeout-reversal.json<br>TC-050162 → TD-TC-050162.step1.purchase.json, TD-TC-050162.step2.reversal.json<br>TC-050163 → TD-TC-050163.step1.purchase.json, TD-TC-050163.step2.timeout-reversal.json<br>TC-050164 → TD-TC-050164.step1.purchase.json, TD-TC-050164.step2.timeout-reversal.json, TD-TC-050164.step3.timeout-reversal.json<br>TC-050165 → TD-TC-050165.step1.purchase.json, TD-TC-050165.step2.timeout-reversal.json<br>TC-050166 → TD-TC-050166.step1.purchase.json, TD-TC-050166.step2.timeout-reversal.json<br>TC-050167 → TD-TC-050167.step1.purchase.json, TD-TC-050167.step2.timeout-reversal.json<br>TC-050168 → TD-TC-050168.step1.purchase.json, TD-TC-050168.step2.timeout-reversal.json, TD-TC-050168.step3.timeout-reversal.json, TD-TC-050168.step4.timeout-reversal.json<br>TC-050169 → TD-TC-050169.step1.purchase.json, TD-TC-050169.step2.reversal.json, TD-TC-050169.step3.totals.json<br>TC-050345 → TD-TC-050345.step1.auth-only.json, TD-TC-050345.step2.completion.json, TD-TC-050345.step3.reversal.json<br>TC-050346 → TD-TC-050346.step1.auth-only.json, TD-TC-050346.step2.completion.json, TD-TC-050346.step3.timeout-reversal.json<br>TC-050376 → TD-TC-050376.step1.auth-only.json, TD-TC-050376.step2.completion.json, TD-TC-050376.step3.reversal.json<br>TC-050377 → TD-TC-050377.step1.auth-only.json, TD-TC-050377.step2.completion.json, TD-TC-050377.step3.timeout-reversal.json<br>TC-050406 → TD-TC-050406.step1.auth-only.json, TD-TC-050406.step2.completion.json, TD-TC-050406.step3.reversal.json<br>TC-050407 → TD-TC-050407.step1.auth-only.json, TD-TC-050407.step2.completion.json, TD-TC-050407.step3.timeout-reversal.json<br>TC-050496 → TD-TC-050496.step1.purchase.json, TD-TC-050496.step2.reversal.json, TD-TC-050496.step3.reversal.json<br>TC-050499 → TD-TC-050499.step1.purchase.json, TD-TC-050499.step2.reversal.json, TD-TC-050499.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2809 (YYMM of keyed 0928)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050129** (BR94_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050129.step1.purchase.json`, `TD-TC-050129.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050129.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564144565537019`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`501291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-050129.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5564144565537019`**<br>• **Card Discretionary Block Data** = **`0928`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`UR45EK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0928` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2809 (YYMM of keyed 0928)<br><br>**Check by hand:** step 2, [TD-TC-050129.step2.reversal.json line 15](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050129.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-050212 → TD-TC-050212.step1.auth-only.json, TD-TC-050212.step2.completion.json, TD-TC-050212.step3.totals.json<br>TC-050213 → TD-TC-050213.step1.auth-only.json, TD-TC-050213.step2.totals.json<br>TC-050256 → TD-TC-050256.step1.auth-only.json, TD-TC-050256.step2.completion.json, TD-TC-050256.step3.totals.json<br>TC-050257 → TD-TC-050257.step1.auth-only.json, TD-TC-050257.step2.totals.json<br>TC-050287 → TD-TC-050287.step1.auth-only.json, TD-TC-050287.step2.completion.json, TD-TC-050287.step3.totals.json<br>TC-050288 → TD-TC-050288.step1.auth-only.json, TD-TC-050288.step2.totals.json<br>TC-050318 → TD-TC-050318.step1.auth-only.json, TD-TC-050318.step2.completion.json, TD-TC-050318.step3.totals.json<br>TC-050319 → TD-TC-050319.step1.auth-only.json, TD-TC-050319.step2.totals.json<br>TC-050349 → TD-TC-050349.step1.auth-only.json, TD-TC-050349.step2.completion.json, TD-TC-050349.step3.totals.json<br>TC-050350 → TD-TC-050350.step1.auth-only.json, TD-TC-050350.step2.totals.json<br>TC-050380 → TD-TC-050380.step1.auth-only.json, TD-TC-050380.step2.completion.json, TD-TC-050380.step3.totals.json<br>TC-050381 → TD-TC-050381.step1.auth-only.json, TD-TC-050381.step2.totals.json<br>TC-050410 → TD-TC-050410.step1.auth-only.json, TD-TC-050410.step2.completion.json, TD-TC-050410.step3.totals.json<br>TC-050411 → TD-TC-050411.step1.auth-only.json, TD-TC-050411.step2.totals.json<br>TC-050442 → TD-TC-050442.step1.auth-only.json, TD-TC-050442.step2.completion.json, TD-TC-050442.step3.totals.json<br>TC-050443 → TD-TC-050443.step1.auth-only.json, TD-TC-050443.step2.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050212** (BR94_TS9_TC29)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-050212.step1.auth-only.json`, `TD-TC-050212.step2.completion.json`, `TD-TC-050212.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-050212.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560904162371870`**<br>• **Card Discretionary Block Data** = **`27112013975124611312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`502121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-050212.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560904162371870`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`502121`**<br>• **Approval Number** = **`FR3GP4`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-050212.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`NCTG7POB`**<br>• **Software Version** = **`5EYYY7KS`**<br>• **Firmware Version** = **`JLW6PQ7B`**<br>• **Sequence Number** = **`502122`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-050212.step3.totals.json line 5](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050212.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**133 TCs** (Main)<br>TC-050072 → TD-TC-050072.step1.purchase.json, TD-TC-050072.step2.reversal.json<br>TC-050073 → TD-TC-050073.step1.purchase.json, TD-TC-050073.step2.timeout-reversal.json<br>TC-050074 → TD-TC-050074.step1.purchase.json, TD-TC-050074.step2.timeout-reversal.json<br>TC-050078 → TD-TC-050078.step1.purchase.json, TD-TC-050078.step2.timeout-reversal.json, TD-TC-050078.step3.timeout-reversal.json<br>TC-050079 → TD-TC-050079.step1.purchase.json, TD-TC-050079.step2.timeout-reversal.json<br>TC-050086 → TD-TC-050086.step1.purchase.json, TD-TC-050086.step2.reversal.json<br>TC-050087 → TD-TC-050087.step1.purchase.json, TD-TC-050087.step2.reversal.json<br>TC-050088 → TD-TC-050088.step1.purchase.json, TD-TC-050088.step2.timeout-reversal.json<br>TC-050089 → TD-TC-050089.step1.purchase.json, TD-TC-050089.step2.timeout-reversal.json<br>TC-050093 → TD-TC-050093.step1.purchase.json, TD-TC-050093.step2.timeout-reversal.json, TD-TC-050093.step3.timeout-reversal.json<br>TC-050094 → TD-TC-050094.step1.purchase.json, TD-TC-050094.step2.timeout-reversal.json<br>TC-050101 → TD-TC-050101.step1.purchase.json, TD-TC-050101.step2.reversal.json<br>TC-050102 → TD-TC-050102.step1.purchase.json, TD-TC-050102.step2.reversal.json<br>TC-050103 → TD-TC-050103.step1.purchase.json, TD-TC-050103.step2.timeout-reversal.json<br>TC-050104 → TD-TC-050104.step1.purchase.json, TD-TC-050104.step2.timeout-reversal.json<br>TC-050108 → TD-TC-050108.step1.purchase.json, TD-TC-050108.step2.timeout-reversal.json, TD-TC-050108.step3.timeout-reversal.json<br>TC-050109 → TD-TC-050109.step1.purchase.json, TD-TC-050109.step2.timeout-reversal.json<br>TC-050115 → TD-TC-050115.step1.purchase.json, TD-TC-050115.step2.reversal.json<br>TC-050116 → TD-TC-050116.step1.purchase.json, TD-TC-050116.step2.reversal.json<br>TC-050117 → TD-TC-050117.step1.purchase.json, TD-TC-050117.step2.timeout-reversal.json<br>TC-050118 → TD-TC-050118.step1.purchase.json, TD-TC-050118.step2.timeout-reversal.json<br>TC-050122 → TD-TC-050122.step1.purchase.json, TD-TC-050122.step2.timeout-reversal.json, TD-TC-050122.step3.timeout-reversal.json<br>TC-050123 → TD-TC-050123.step1.purchase.json, TD-TC-050123.step2.timeout-reversal.json<br>TC-050129 → TD-TC-050129.step1.purchase.json, TD-TC-050129.step2.reversal.json<br>TC-050130 → TD-TC-050130.step1.purchase.json, TD-TC-050130.step2.reversal.json<br>TC-050131 → TD-TC-050131.step1.purchase.json, TD-TC-050131.step2.timeout-reversal.json<br>TC-050132 → TD-TC-050132.step1.purchase.json, TD-TC-050132.step2.timeout-reversal.json<br>TC-050136 → TD-TC-050136.step1.purchase.json, TD-TC-050136.step2.timeout-reversal.json, TD-TC-050136.step3.timeout-reversal.json<br>TC-050137 → TD-TC-050137.step1.purchase.json, TD-TC-050137.step2.timeout-reversal.json<br>TC-050143 → TD-TC-050143.step1.purchase.json, TD-TC-050143.step2.reversal.json<br>TC-050144 → TD-TC-050144.step1.purchase.json, TD-TC-050144.step2.reversal.json<br>TC-050145 → TD-TC-050145.step1.purchase.json, TD-TC-050145.step2.timeout-reversal.json<br>TC-050146 → TD-TC-050146.step1.purchase.json, TD-TC-050146.step2.timeout-reversal.json<br>TC-050150 → TD-TC-050150.step1.purchase.json, TD-TC-050150.step2.timeout-reversal.json, TD-TC-050150.step3.timeout-reversal.json<br>TC-050151 → TD-TC-050151.step1.purchase.json, TD-TC-050151.step2.timeout-reversal.json<br>TC-050157 → TD-TC-050157.step1.purchase.json, TD-TC-050157.step2.reversal.json<br>TC-050158 → TD-TC-050158.step1.purchase.json, TD-TC-050158.step2.reversal.json<br>TC-050159 → TD-TC-050159.step1.purchase.json, TD-TC-050159.step2.timeout-reversal.json<br>TC-050160 → TD-TC-050160.step1.purchase.json, TD-TC-050160.step2.timeout-reversal.json<br>TC-050164 → TD-TC-050164.step1.purchase.json, TD-TC-050164.step2.timeout-reversal.json, TD-TC-050164.step3.timeout-reversal.json<br>TC-050165 → TD-TC-050165.step1.purchase.json, TD-TC-050165.step2.timeout-reversal.json<br>TC-050171 → TD-TC-050171.step1.purchase.json, TD-TC-050171.step2.reversal.json<br>TC-050172 → TD-TC-050172.step1.purchase.json, TD-TC-050172.step2.reversal.json<br>TC-050173 → TD-TC-050173.step1.purchase.json, TD-TC-050173.step2.timeout-reversal.json<br>TC-050174 → TD-TC-050174.step1.purchase.json, TD-TC-050174.step2.timeout-reversal.json<br>TC-050178 → TD-TC-050178.step1.purchase.json, TD-TC-050178.step2.timeout-reversal.json, TD-TC-050178.step3.timeout-reversal.json<br>TC-050179 → TD-TC-050179.step1.purchase.json, TD-TC-050179.step2.timeout-reversal.json<br>TC-050200 → TD-TC-050200.step1.auth-only.json, TD-TC-050200.step2.completion.json<br>TC-050201 → TD-TC-050201.step1.auth-only.json, TD-TC-050201.step2.completion.json<br>TC-050217 → TD-TC-050217.step1.auth-only.json, TD-TC-050217.step2.completion.json<br>TC-050220 → TD-TC-050220.json<br>TC-050224 → TD-TC-050224.json<br>TC-050225 → TD-TC-050225.json<br>TC-050227 → TD-TC-050227.json<br>TC-050243 → TD-TC-050243.step1.auth-only.json, TD-TC-050243.step2.completion.json<br>TC-050244 → TD-TC-050244.step1.auth-only.json, TD-TC-050244.step2.completion.json<br>TC-050259 → TD-TC-050259.step1.auth-only.json, TD-TC-050259.step2.completion.json<br>TC-050262 → TD-TC-050262.json<br>TC-050277 → TD-TC-050277.step1.auth-only.json, TD-TC-050277.step2.completion.json<br>TC-050278 → TD-TC-050278.step1.auth-only.json, TD-TC-050278.step2.completion.json<br>TC-050290 → TD-TC-050290.step1.auth-only.json, TD-TC-050290.step2.completion.json<br>TC-050293 → TD-TC-050293.json<br>TC-050308 → TD-TC-050308.step1.auth-only.json, TD-TC-050308.step2.completion.json<br>TC-050309 → TD-TC-050309.step1.auth-only.json, TD-TC-050309.step2.completion.json<br>TC-050321 → TD-TC-050321.step1.auth-only.json, TD-TC-050321.step2.completion.json<br>TC-050324 → TD-TC-050324.json<br>TC-050339 → TD-TC-050339.step1.auth-only.json, TD-TC-050339.step2.completion.json<br>TC-050340 → TD-TC-050340.step1.auth-only.json, TD-TC-050340.step2.completion.json<br>TC-050352 → TD-TC-050352.step1.auth-only.json, TD-TC-050352.step2.completion.json<br>TC-050355 → TD-TC-050355.json<br>TC-050370 → TD-TC-050370.step1.auth-only.json, TD-TC-050370.step2.completion.json<br>TC-050371 → TD-TC-050371.step1.auth-only.json, TD-TC-050371.step2.completion.json<br>TC-050383 → TD-TC-050383.step1.auth-only.json, TD-TC-050383.step2.completion.json<br>TC-050386 → TD-TC-050386.json<br>TC-050401 → TD-TC-050401.step1.auth-only.json, TD-TC-050401.step2.completion.json<br>TC-050402 → TD-TC-050402.step1.auth-only.json, TD-TC-050402.step2.completion.json<br>TC-050412 → TD-TC-050412.step1.auth-only.json, TD-TC-050412.step2.completion.json<br>TC-050416 → TD-TC-050416.json<br>TC-050432 → TD-TC-050432.step1.auth-only.json, TD-TC-050432.step2.completion.json<br>TC-050433 → TD-TC-050433.step1.auth-only.json, TD-TC-050433.step2.completion.json<br>TC-050445 → TD-TC-050445.step1.auth-only.json, TD-TC-050445.step2.completion.json<br>TC-050448 → TD-TC-050448.json<br>TC-050453 → TD-TC-050453.json<br>TC-050457 → TD-TC-050457.json<br>TC-050460 → TD-TC-050460.json<br>TC-050463 → TD-TC-050463.json<br>TC-050466 → TD-TC-050466.json<br>TC-050469 → TD-TC-050469.json<br>TC-050472 → TD-TC-050472.json<br>TC-050475 → TD-TC-050475.json<br>TC-050484 → TD-TC-050484.step1.purchase.json, TD-TC-050484.step2.reversal.json, TD-TC-050484.step3.reversal.json<br>TC-050485 → TD-TC-050485.json<br>TC-050487 → TD-TC-050487.step1.purchase.json, TD-TC-050487.step2.reversal.json, TD-TC-050487.step3.reversal.json<br>TC-050488 → TD-TC-050488.json<br>TC-050490 → TD-TC-050490.step1.purchase.json, TD-TC-050490.step2.reversal.json, TD-TC-050490.step3.reversal.json<br>TC-050491 → TD-TC-050491.json<br>TC-050493 → TD-TC-050493.step1.purchase.json, TD-TC-050493.step2.reversal.json, TD-TC-050493.step3.reversal.json<br>TC-050494 → TD-TC-050494.json<br>TC-050496 → TD-TC-050496.step1.purchase.json, TD-TC-050496.step2.reversal.json, TD-TC-050496.step3.reversal.json<br>TC-050497 → TD-TC-050497.json<br>TC-050499 → TD-TC-050499.step1.purchase.json, TD-TC-050499.step2.reversal.json, TD-TC-050499.step3.reversal.json<br>TC-050500 → TD-TC-050500.json<br>TC-050502 → TD-TC-050502.step1.purchase.json, TD-TC-050502.step2.reversal.json, TD-TC-050502.step3.reversal.json<br>TC-050503 → TD-TC-050503.json<br>TC-050507 → TD-TC-050507.json<br>TC-050511 → TD-TC-050511.json<br>TC-050516 → TD-TC-050516.json<br>TC-050520 → TD-TC-050520.json<br>TC-050524 → TD-TC-050524.json<br>TC-050528 → TD-TC-050528.json<br>TC-050532 → TD-TC-050532.json<br>TC-050540 → TD-TC-050540.json<br>TC-050542 → TD-TC-050542.json<br>TC-050543 → TD-TC-050543.json<br>TC-050544 → TD-TC-050544.json<br>TC-050545 → TD-TC-050545.json<br>TC-050546 → TD-TC-050546.json<br>TC-050547 → TD-TC-050547.json<br>TC-050548 → TD-TC-050548.json<br>TC-050549 → TD-TC-050549.json<br>TC-050550 → TD-TC-050550.json<br>TC-050551 → TD-TC-050551.json<br>TC-050552 → TD-TC-050552.json<br>TC-050553 → TD-TC-050553.json<br>TC-050554 → TD-TC-050554.json<br>TC-050555 → TD-TC-050555.json<br>TC-050556 → TD-TC-050556.json<br>TC-050557 → TD-TC-050557.json<br>TC-050558 → TD-TC-050558.json<br>TC-050560 → TD-TC-050560.json<br>TC-050561 → TD-TC-050561.json<br>TC-050565 → TD-TC-050565.json<br>TC-050566 → TD-TC-050566.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-050071.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050072** (BR94_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-050072.step1.purchase.json`, `TD-TC-050072.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-050072.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5568956508251432`**<br>• **Card Discretionary Block Data** = **`27072018161994228512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-050072.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568956508251432`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500721`**<br>• **Approval Number** = **`JWIRIM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-050072.step1.purchase.json line 10](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050072.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-050157 → TD-TC-050157.step1.purchase.json, TD-TC-050157.step2.reversal.json<br>TC-050158 → TD-TC-050158.step1.purchase.json, TD-TC-050158.step2.reversal.json<br>TC-050159 → TD-TC-050159.step1.purchase.json, TD-TC-050159.step2.timeout-reversal.json<br>TC-050160 → TD-TC-050160.step1.purchase.json, TD-TC-050160.step2.timeout-reversal.json<br>TC-050164 → TD-TC-050164.step1.purchase.json, TD-TC-050164.step2.timeout-reversal.json, TD-TC-050164.step3.timeout-reversal.json<br>TC-050165 → TD-TC-050165.step1.purchase.json, TD-TC-050165.step2.timeout-reversal.json<br>TC-050401 → TD-TC-050401.step1.auth-only.json, TD-TC-050401.step2.completion.json<br>TC-050402 → TD-TC-050402.step1.auth-only.json, TD-TC-050402.step2.completion.json<br>TC-050412 → TD-TC-050412.step1.auth-only.json, TD-TC-050412.step2.completion.json<br>TC-050416 → TD-TC-050416.json<br>TC-050472 → TD-TC-050472.json<br>TC-050542 → TD-TC-050542.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050157** (BR94_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050157.step1.purchase.json`, `TD-TC-050157.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-050157.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567614186322865`**<br>• **Card Discretionary Block Data** = **`0729`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`501571`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-050157.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5567614186322865`**<br>• **Card Discretionary Block Data** = **`0729`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ZO5XDJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-050157.step1.purchase.json line 58](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050157.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050540 → TD-TC-050540.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 length is wrong (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 length is wrong (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA#' is 982 characters long.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 982<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.243** (printed 12-29), Section 12.10 Variable Information Data Segment: "Identifies the length of Variable Information (Element No. 113)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050540** (BR94_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information contains a character outside its character type (AN) → declined"*<br>**Goal:** Variable Information contains a character outside its character type (AN)<br>**File:** `TD-TC-050540.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5567842164483256`**<br>• **Card Discretionary Block Data** = **`28012014306789386912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `1018`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (982 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '' is declared, but the table data 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA#' is 982 characters long. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = 982<br><br>**Corrected version.** 982<br><br>**Check by hand:** step 1, [TD-TC-050540.json line 58](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050540.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050542 → TD-TC-050542.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050542** (BR94_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-050542.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564476062816169`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-050542.json line 58](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050542.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**335 TCs** (Main)<br>TC-050075 → TD-TC-050075.json<br>TC-050076 → TD-TC-050076.step1.purchase.json, TD-TC-050076.step2.reversal.json<br>TC-050077 → TD-TC-050077.step1.purchase.json, TD-TC-050077.step2.timeout-reversal.json<br>TC-050080 → TD-TC-050080.step1.purchase.json, TD-TC-050080.step2.timeout-reversal.json<br>TC-050081 → TD-TC-050081.step1.purchase.json, TD-TC-050081.step2.timeout-reversal.json<br>TC-050082 → TD-TC-050082.step1.purchase.json, TD-TC-050082.step2.timeout-reversal.json, TD-TC-050082.step3.timeout-reversal.json, TD-TC-050082.step4.timeout-reversal.json<br>TC-050083 → TD-TC-050083.step1.purchase.json, TD-TC-050083.step2.reversal.json, TD-TC-050083.step3.totals.json<br>TC-050084 → TD-TC-050084.step1.purchase.json, TD-TC-050084.step2.totals.json<br>TC-050085 → TD-TC-050085.json<br>TC-050090 → TD-TC-050090.json<br>TC-050091 → TD-TC-050091.step1.purchase.json, TD-TC-050091.step2.reversal.json<br>TC-050092 → TD-TC-050092.step1.purchase.json, TD-TC-050092.step2.timeout-reversal.json<br>TC-050095 → TD-TC-050095.step1.purchase.json, TD-TC-050095.step2.timeout-reversal.json<br>TC-050096 → TD-TC-050096.step1.purchase.json, TD-TC-050096.step2.timeout-reversal.json<br>TC-050097 → TD-TC-050097.step1.purchase.json, TD-TC-050097.step2.timeout-reversal.json, TD-TC-050097.step3.timeout-reversal.json, TD-TC-050097.step4.timeout-reversal.json<br>TC-050098 → TD-TC-050098.step1.purchase.json, TD-TC-050098.step2.reversal.json, TD-TC-050098.step3.totals.json<br>TC-050099 → TD-TC-050099.step1.purchase.json, TD-TC-050099.step2.totals.json<br>TC-050100 → TD-TC-050100.json<br>TC-050105 → TD-TC-050105.json<br>TC-050106 → TD-TC-050106.step1.purchase.json, TD-TC-050106.step2.reversal.json<br>TC-050107 → TD-TC-050107.step1.purchase.json, TD-TC-050107.step2.timeout-reversal.json<br>TC-050110 → TD-TC-050110.step1.purchase.json, TD-TC-050110.step2.timeout-reversal.json<br>TC-050111 → TD-TC-050111.step1.purchase.json, TD-TC-050111.step2.timeout-reversal.json<br>TC-050112 → TD-TC-050112.step1.purchase.json, TD-TC-050112.step2.timeout-reversal.json, TD-TC-050112.step3.timeout-reversal.json, TD-TC-050112.step4.timeout-reversal.json<br>TC-050113 → TD-TC-050113.step1.purchase.json, TD-TC-050113.step2.reversal.json, TD-TC-050113.step3.totals.json<br>TC-050114 → TD-TC-050114.step1.purchase.json, TD-TC-050114.step2.totals.json<br>TC-050119 → TD-TC-050119.json<br>TC-050120 → TD-TC-050120.step1.purchase.json, TD-TC-050120.step2.reversal.json<br>TC-050121 → TD-TC-050121.step1.purchase.json, TD-TC-050121.step2.timeout-reversal.json<br>TC-050124 → TD-TC-050124.step1.purchase.json, TD-TC-050124.step2.timeout-reversal.json<br>TC-050125 → TD-TC-050125.step1.purchase.json, TD-TC-050125.step2.timeout-reversal.json<br>TC-050126 → TD-TC-050126.step1.purchase.json, TD-TC-050126.step2.timeout-reversal.json, TD-TC-050126.step3.timeout-reversal.json, TD-TC-050126.step4.timeout-reversal.json<br>TC-050127 → TD-TC-050127.step1.purchase.json, TD-TC-050127.step2.reversal.json, TD-TC-050127.step3.totals.json<br>TC-050128 → TD-TC-050128.step1.purchase.json, TD-TC-050128.step2.totals.json<br>TC-050133 → TD-TC-050133.json<br>TC-050134 → TD-TC-050134.step1.purchase.json, TD-TC-050134.step2.reversal.json<br>TC-050135 → TD-TC-050135.step1.purchase.json, TD-TC-050135.step2.timeout-reversal.json<br>TC-050138 → TD-TC-050138.step1.purchase.json, TD-TC-050138.step2.timeout-reversal.json<br>TC-050139 → TD-TC-050139.step1.purchase.json, TD-TC-050139.step2.timeout-reversal.json<br>TC-050140 → TD-TC-050140.step1.purchase.json, TD-TC-050140.step2.timeout-reversal.json, TD-TC-050140.step3.timeout-reversal.json, TD-TC-050140.step4.timeout-reversal.json<br>TC-050141 → TD-TC-050141.step1.purchase.json, TD-TC-050141.step2.reversal.json, TD-TC-050141.step3.totals.json<br>TC-050142 → TD-TC-050142.step1.purchase.json, TD-TC-050142.step2.totals.json<br>TC-050147 → TD-TC-050147.json<br>TC-050148 → TD-TC-050148.step1.purchase.json, TD-TC-050148.step2.reversal.json<br>TC-050149 → TD-TC-050149.step1.purchase.json, TD-TC-050149.step2.timeout-reversal.json<br>TC-050152 → TD-TC-050152.step1.purchase.json, TD-TC-050152.step2.timeout-reversal.json<br>TC-050153 → TD-TC-050153.step1.purchase.json, TD-TC-050153.step2.timeout-reversal.json<br>TC-050154 → TD-TC-050154.step1.purchase.json, TD-TC-050154.step2.timeout-reversal.json, TD-TC-050154.step3.timeout-reversal.json, TD-TC-050154.step4.timeout-reversal.json<br>TC-050155 → TD-TC-050155.step1.purchase.json, TD-TC-050155.step2.reversal.json, TD-TC-050155.step3.totals.json<br>TC-050156 → TD-TC-050156.step1.purchase.json, TD-TC-050156.step2.totals.json<br>TC-050161 → TD-TC-050161.json<br>TC-050162 → TD-TC-050162.step1.purchase.json, TD-TC-050162.step2.reversal.json<br>TC-050163 → TD-TC-050163.step1.purchase.json, TD-TC-050163.step2.timeout-reversal.json<br>TC-050166 → TD-TC-050166.step1.purchase.json, TD-TC-050166.step2.timeout-reversal.json<br>TC-050167 → TD-TC-050167.step1.purchase.json, TD-TC-050167.step2.timeout-reversal.json<br>TC-050168 → TD-TC-050168.step1.purchase.json, TD-TC-050168.step2.timeout-reversal.json, TD-TC-050168.step3.timeout-reversal.json, TD-TC-050168.step4.timeout-reversal.json<br>TC-050169 → TD-TC-050169.step1.purchase.json, TD-TC-050169.step2.reversal.json, TD-TC-050169.step3.totals.json<br>TC-050170 → TD-TC-050170.step1.purchase.json, TD-TC-050170.step2.totals.json<br>TC-050175 → TD-TC-050175.json<br>TC-050176 → TD-TC-050176.step1.purchase.json, TD-TC-050176.step2.reversal.json<br>TC-050177 → TD-TC-050177.step1.purchase.json, TD-TC-050177.step2.timeout-reversal.json<br>TC-050180 → TD-TC-050180.step1.purchase.json, TD-TC-050180.step2.timeout-reversal.json<br>TC-050181 → TD-TC-050181.step1.purchase.json, TD-TC-050181.step2.timeout-reversal.json<br>TC-050182 → TD-TC-050182.step1.purchase.json, TD-TC-050182.step2.timeout-reversal.json, TD-TC-050182.step3.timeout-reversal.json, TD-TC-050182.step4.timeout-reversal.json<br>TC-050183 → TD-TC-050183.step1.purchase.json, TD-TC-050183.step2.reversal.json, TD-TC-050183.step3.totals.json<br>TC-050184 → TD-TC-050184.step1.purchase.json, TD-TC-050184.step2.totals.json<br>TC-050185 → TD-TC-050185.step1.auth-only.json, TD-TC-050185.step2.completion.json<br>TC-050186 → TD-TC-050186.json<br>TC-050187 → TD-TC-050187.json<br>TC-050188 → TD-TC-050188.json<br>TC-050189 → TD-TC-050189.json<br>TC-050190 → TD-TC-050190.json<br>TC-050191 → TD-TC-050191.json<br>TC-050192 → TD-TC-050192.json<br>TC-050193 → TD-TC-050193.json<br>TC-050194 → TD-TC-050194.json<br>TC-050195 → TD-TC-050195.json<br>TC-050196 → TD-TC-050196.json<br>TC-050197 → TD-TC-050197.json<br>TC-050198 → TD-TC-050198.json<br>TC-050199 → TD-TC-050199.json<br>TC-050202 → TD-TC-050202.json<br>TC-050203 → TD-TC-050203.json<br>TC-050204 → TD-TC-050204.json<br>TC-050205 → TD-TC-050205.step1.auth-only.json, TD-TC-050205.step2.completion.json<br>TC-050206 → TD-TC-050206.step1.auth-only.json, TD-TC-050206.step2.completion.json, TD-TC-050206.step3.reversal.json<br>TC-050207 → TD-TC-050207.step1.auth-only.json, TD-TC-050207.step2.completion.json, TD-TC-050207.step3.timeout-reversal.json<br>TC-050208 → TD-TC-050208.step1.auth-only.json, TD-TC-050208.step2.completion.json<br>TC-050209 → TD-TC-050209.step1.auth-only.json, TD-TC-050209.step2.completion.json<br>TC-050210 → TD-TC-050210.step1.auth-only.json, TD-TC-050210.step2.completion.json<br>TC-050211 → TD-TC-050211.step1.auth-only.json, TD-TC-050211.step2.completion.json<br>TC-050212 → TD-TC-050212.step1.auth-only.json, TD-TC-050212.step2.completion.json, TD-TC-050212.step3.totals.json<br>TC-050213 → TD-TC-050213.step1.auth-only.json, TD-TC-050213.step2.totals.json<br>TC-050214 → TD-TC-050214.json<br>TC-050215 → TD-TC-050215.json<br>TC-050216 → TD-TC-050216.json<br>TC-050218 → TD-TC-050218.json<br>TC-050219 → TD-TC-050219.json<br>TC-050221 → TD-TC-050221.json<br>TC-050222 → TD-TC-050222.json<br>TC-050223 → TD-TC-050223.json<br>TC-050226 → TD-TC-050226.json<br>TC-050228 → TD-TC-050228.json<br>TC-050229 → TD-TC-050229.json<br>TC-050230 → TD-TC-050230.json<br>TC-050231 → TD-TC-050231.json<br>TC-050232 → TD-TC-050232.json<br>TC-050233 → TD-TC-050233.json<br>TC-050234 → TD-TC-050234.json<br>TC-050235 → TD-TC-050235.json<br>TC-050236 → TD-TC-050236.json<br>TC-050237 → TD-TC-050237.json<br>TC-050238 → TD-TC-050238.json<br>TC-050239 → TD-TC-050239.json<br>TC-050240 → TD-TC-050240.json<br>TC-050241 → TD-TC-050241.json<br>TC-050242 → TD-TC-050242.json<br>TC-050245 → TD-TC-050245.json<br>TC-050246 → TD-TC-050246.json<br>TC-050247 → TD-TC-050247.json<br>TC-050248 → TD-TC-050248.json<br>TC-050249 → TD-TC-050249.step1.auth-only.json, TD-TC-050249.step2.completion.json<br>TC-050250 → TD-TC-050250.step1.auth-only.json, TD-TC-050250.step2.completion.json, TD-TC-050250.step3.reversal.json<br>TC-050251 → TD-TC-050251.step1.auth-only.json, TD-TC-050251.step2.completion.json, TD-TC-050251.step3.timeout-reversal.json<br>TC-050252 → TD-TC-050252.step1.auth-only.json, TD-TC-050252.step2.completion.json<br>TC-050253 → TD-TC-050253.step1.auth-only.json, TD-TC-050253.step2.completion.json<br>TC-050254 → TD-TC-050254.step1.auth-only.json, TD-TC-050254.step2.completion.json<br>TC-050255 → TD-TC-050255.step1.auth-only.json, TD-TC-050255.step2.completion.json<br>TC-050256 → TD-TC-050256.step1.auth-only.json, TD-TC-050256.step2.completion.json, TD-TC-050256.step3.totals.json<br>TC-050257 → TD-TC-050257.step1.auth-only.json, TD-TC-050257.step2.totals.json<br>TC-050258 → TD-TC-050258.json<br>TC-050260 → TD-TC-050260.json<br>TC-050261 → TD-TC-050261.json<br>TC-050263 → TD-TC-050263.json<br>TC-050264 → TD-TC-050264.json<br>TC-050266 → TD-TC-050266.json<br>TC-050267 → TD-TC-050267.json<br>TC-050268 → TD-TC-050268.json<br>TC-050269 → TD-TC-050269.json<br>TC-050270 → TD-TC-050270.json<br>TC-050272 → TD-TC-050272.json<br>TC-050273 → TD-TC-050273.json<br>TC-050274 → TD-TC-050274.json<br>TC-050275 → TD-TC-050275.json<br>TC-050279 → TD-TC-050279.json<br>TC-050281 → TD-TC-050281.json<br>TC-050282 → TD-TC-050282.step1.auth-only.json, TD-TC-050282.step2.completion.json<br>TC-050283 → TD-TC-050283.step1.auth-only.json, TD-TC-050283.step2.completion.json, TD-TC-050283.step3.reversal.json<br>TC-050284 → TD-TC-050284.step1.auth-only.json, TD-TC-050284.step2.completion.json, TD-TC-050284.step3.timeout-reversal.json<br>TC-050285 → TD-TC-050285.step1.auth-only.json, TD-TC-050285.step2.completion.json<br>TC-050286 → TD-TC-050286.step1.auth-only.json, TD-TC-050286.step2.completion.json<br>TC-050287 → TD-TC-050287.step1.auth-only.json, TD-TC-050287.step2.completion.json, TD-TC-050287.step3.totals.json<br>TC-050288 → TD-TC-050288.step1.auth-only.json, TD-TC-050288.step2.totals.json<br>TC-050289 → TD-TC-050289.json<br>TC-050291 → TD-TC-050291.json<br>TC-050292 → TD-TC-050292.json<br>TC-050295 → TD-TC-050295.json<br>TC-050297 → TD-TC-050297.json<br>TC-050298 → TD-TC-050298.json<br>TC-050299 → TD-TC-050299.json<br>TC-050300 → TD-TC-050300.json<br>TC-050301 → TD-TC-050301.json<br>TC-050303 → TD-TC-050303.json<br>TC-050304 → TD-TC-050304.json<br>TC-050305 → TD-TC-050305.json<br>TC-050306 → TD-TC-050306.json<br>TC-050310 → TD-TC-050310.json<br>TC-050312 → TD-TC-050312.json<br>TC-050313 → TD-TC-050313.step1.auth-only.json, TD-TC-050313.step2.completion.json<br>TC-050314 → TD-TC-050314.step1.auth-only.json, TD-TC-050314.step2.completion.json, TD-TC-050314.step3.reversal.json<br>TC-050315 → TD-TC-050315.step1.auth-only.json, TD-TC-050315.step2.completion.json, TD-TC-050315.step3.timeout-reversal.json<br>TC-050316 → TD-TC-050316.step1.auth-only.json, TD-TC-050316.step2.completion.json<br>TC-050317 → TD-TC-050317.step1.auth-only.json, TD-TC-050317.step2.completion.json<br>TC-050318 → TD-TC-050318.step1.auth-only.json, TD-TC-050318.step2.completion.json, TD-TC-050318.step3.totals.json<br>TC-050319 → TD-TC-050319.step1.auth-only.json, TD-TC-050319.step2.totals.json<br>TC-050320 → TD-TC-050320.json<br>TC-050322 → TD-TC-050322.json<br>TC-050323 → TD-TC-050323.json<br>TC-050326 → TD-TC-050326.json<br>TC-050328 → TD-TC-050328.json<br>TC-050329 → TD-TC-050329.json<br>TC-050330 → TD-TC-050330.json<br>TC-050331 → TD-TC-050331.json<br>TC-050332 → TD-TC-050332.json<br>TC-050334 → TD-TC-050334.json<br>TC-050335 → TD-TC-050335.json<br>TC-050336 → TD-TC-050336.json<br>TC-050337 → TD-TC-050337.json<br>TC-050341 → TD-TC-050341.json<br>TC-050343 → TD-TC-050343.json<br>TC-050344 → TD-TC-050344.step1.auth-only.json, TD-TC-050344.step2.completion.json<br>TC-050345 → TD-TC-050345.step1.auth-only.json, TD-TC-050345.step2.completion.json, TD-TC-050345.step3.reversal.json<br>TC-050346 → TD-TC-050346.step1.auth-only.json, TD-TC-050346.step2.completion.json, TD-TC-050346.step3.timeout-reversal.json<br>TC-050347 → TD-TC-050347.step1.auth-only.json, TD-TC-050347.step2.completion.json<br>TC-050348 → TD-TC-050348.step1.auth-only.json, TD-TC-050348.step2.completion.json<br>TC-050349 → TD-TC-050349.step1.auth-only.json, TD-TC-050349.step2.completion.json, TD-TC-050349.step3.totals.json<br>TC-050350 → TD-TC-050350.step1.auth-only.json, TD-TC-050350.step2.totals.json<br>TC-050351 → TD-TC-050351.json<br>TC-050353 → TD-TC-050353.json<br>TC-050354 → TD-TC-050354.json<br>TC-050357 → TD-TC-050357.json<br>TC-050359 → TD-TC-050359.json<br>TC-050360 → TD-TC-050360.json<br>TC-050361 → TD-TC-050361.json<br>TC-050362 → TD-TC-050362.json<br>TC-050363 → TD-TC-050363.json<br>TC-050365 → TD-TC-050365.json<br>TC-050366 → TD-TC-050366.json<br>TC-050367 → TD-TC-050367.json<br>TC-050368 → TD-TC-050368.json<br>TC-050372 → TD-TC-050372.json<br>TC-050374 → TD-TC-050374.json<br>TC-050375 → TD-TC-050375.step1.auth-only.json, TD-TC-050375.step2.completion.json<br>TC-050376 → TD-TC-050376.step1.auth-only.json, TD-TC-050376.step2.completion.json, TD-TC-050376.step3.reversal.json<br>TC-050377 → TD-TC-050377.step1.auth-only.json, TD-TC-050377.step2.completion.json, TD-TC-050377.step3.timeout-reversal.json<br>TC-050378 → TD-TC-050378.step1.auth-only.json, TD-TC-050378.step2.completion.json<br>TC-050379 → TD-TC-050379.step1.auth-only.json, TD-TC-050379.step2.completion.json<br>TC-050380 → TD-TC-050380.step1.auth-only.json, TD-TC-050380.step2.completion.json, TD-TC-050380.step3.totals.json<br>TC-050381 → TD-TC-050381.step1.auth-only.json, TD-TC-050381.step2.totals.json<br>TC-050382 → TD-TC-050382.json<br>TC-050384 → TD-TC-050384.json<br>TC-050385 → TD-TC-050385.json<br>TC-050388 → TD-TC-050388.json<br>TC-050390 → TD-TC-050390.json<br>TC-050391 → TD-TC-050391.json<br>TC-050392 → TD-TC-050392.json<br>TC-050393 → TD-TC-050393.json<br>TC-050394 → TD-TC-050394.json<br>TC-050396 → TD-TC-050396.json<br>TC-050397 → TD-TC-050397.json<br>TC-050398 → TD-TC-050398.json<br>TC-050399 → TD-TC-050399.json<br>TC-050403 → TD-TC-050403.json<br>TC-050404 → TD-TC-050404.json<br>TC-050405 → TD-TC-050405.step1.auth-only.json, TD-TC-050405.step2.completion.json<br>TC-050406 → TD-TC-050406.step1.auth-only.json, TD-TC-050406.step2.completion.json, TD-TC-050406.step3.reversal.json<br>TC-050407 → TD-TC-050407.step1.auth-only.json, TD-TC-050407.step2.completion.json, TD-TC-050407.step3.timeout-reversal.json<br>TC-050408 → TD-TC-050408.step1.auth-only.json, TD-TC-050408.step2.completion.json<br>TC-050409 → TD-TC-050409.step1.auth-only.json, TD-TC-050409.step2.completion.json<br>TC-050410 → TD-TC-050410.step1.auth-only.json, TD-TC-050410.step2.completion.json, TD-TC-050410.step3.totals.json<br>TC-050411 → TD-TC-050411.step1.auth-only.json, TD-TC-050411.step2.totals.json<br>TC-050413 → TD-TC-050413.json<br>TC-050414 → TD-TC-050414.json<br>TC-050418 → TD-TC-050418.json<br>TC-050419 → TD-TC-050419.json<br>TC-050421 → TD-TC-050421.json<br>TC-050422 → TD-TC-050422.json<br>TC-050423 → TD-TC-050423.json<br>TC-050424 → TD-TC-050424.json<br>TC-050425 → TD-TC-050425.json<br>TC-050427 → TD-TC-050427.json<br>TC-050428 → TD-TC-050428.json<br>TC-050429 → TD-TC-050429.json<br>TC-050430 → TD-TC-050430.json<br>TC-050434 → TD-TC-050434.json<br>TC-050436 → TD-TC-050436.json<br>TC-050437 → TD-TC-050437.step1.auth-only.json, TD-TC-050437.step2.completion.json<br>TC-050438 → TD-TC-050438.step1.auth-only.json, TD-TC-050438.step2.completion.json, TD-TC-050438.step3.reversal.json<br>TC-050439 → TD-TC-050439.step1.auth-only.json, TD-TC-050439.step2.completion.json, TD-TC-050439.step3.timeout-reversal.json<br>TC-050440 → TD-TC-050440.step1.auth-only.json, TD-TC-050440.step2.completion.json<br>TC-050441 → TD-TC-050441.step1.auth-only.json, TD-TC-050441.step2.completion.json<br>TC-050442 → TD-TC-050442.step1.auth-only.json, TD-TC-050442.step2.completion.json, TD-TC-050442.step3.totals.json<br>TC-050443 → TD-TC-050443.step1.auth-only.json, TD-TC-050443.step2.totals.json<br>TC-050444 → TD-TC-050444.json<br>TC-050446 → TD-TC-050446.json<br>TC-050447 → TD-TC-050447.json<br>TC-050450 → TD-TC-050450.json<br>TC-050451 → TD-TC-050451.step1.return.json, TD-TC-050451.step2.totals.json<br>TC-050452 → TD-TC-050452.json<br>TC-050454 → TD-TC-050454.json<br>TC-050455 → TD-TC-050455.step1.return.json, TD-TC-050455.step2.totals.json<br>TC-050456 → TD-TC-050456.json<br>TC-050458 → TD-TC-050458.json<br>TC-050459 → TD-TC-050459.step1.return.json, TD-TC-050459.step2.totals.json<br>TC-050461 → TD-TC-050461.json<br>TC-050462 → TD-TC-050462.step1.return.json, TD-TC-050462.step2.totals.json<br>TC-050464 → TD-TC-050464.json<br>TC-050465 → TD-TC-050465.step1.return.json, TD-TC-050465.step2.totals.json<br>TC-050467 → TD-TC-050467.json<br>TC-050468 → TD-TC-050468.step1.return.json, TD-TC-050468.step2.totals.json<br>TC-050470 → TD-TC-050470.json<br>TC-050471 → TD-TC-050471.step1.return.json, TD-TC-050471.step2.totals.json<br>TC-050473 → TD-TC-050473.json<br>TC-050474 → TD-TC-050474.step1.return.json, TD-TC-050474.step2.totals.json<br>TC-050476 → TD-TC-050476.json<br>TC-050477 → TD-TC-050477.json<br>TC-050478 → TD-TC-050478.json<br>TC-050479 → TD-TC-050479.json<br>TC-050480 → TD-TC-050480.json<br>TC-050481 → TD-TC-050481.json<br>TC-050482 → TD-TC-050482.json<br>TC-050483 → TD-TC-050483.json<br>TC-050486 → TD-TC-050486.json<br>TC-050489 → TD-TC-050489.json<br>TC-050492 → TD-TC-050492.json<br>TC-050495 → TD-TC-050495.json<br>TC-050498 → TD-TC-050498.json<br>TC-050501 → TD-TC-050501.json<br>TC-050504 → TD-TC-050504.json<br>TC-050505 → TD-TC-050505.json<br>TC-050506 → TD-TC-050506.json<br>TC-050508 → TD-TC-050508.json<br>TC-050509 → TD-TC-050509.json<br>TC-050510 → TD-TC-050510.json<br>TC-050512 → TD-TC-050512.json<br>TC-050514 → TD-TC-050514.json<br>TC-050517 → TD-TC-050517.json<br>TC-050518 → TD-TC-050518.json<br>TC-050521 → TD-TC-050521.json<br>TC-050522 → TD-TC-050522.json<br>TC-050525 → TD-TC-050525.json<br>TC-050526 → TD-TC-050526.json<br>TC-050529 → TD-TC-050529.json<br>TC-050530 → TD-TC-050530.json<br>TC-050533 → TD-TC-050533.json<br>TC-050534 → TD-TC-050534.json<br>TC-050535 → TD-TC-050535.json<br>TC-050536 → TD-TC-050536.json<br>TC-050537 → TD-TC-050537.json<br>TC-050538 → TD-TC-050538.json<br>TC-050539 → TD-TC-050539.json<br>TC-050567 → TD-TC-050567.json<br>TC-050568 → TD-TC-050568.json<br>TC-050569 → TD-TC-050569.json<br>TC-050570 → TD-TC-050570.json<br>TC-050571 → TD-TC-050571.json<br>TC-050572 → TD-TC-050572.json<br>TC-050573 → TD-TC-050573.json<br>TC-050574 → TD-TC-050574.json<br>TC-050575 → TD-TC-050575.json<br>TC-050576 → TD-TC-050576.json<br>TC-050577 → TD-TC-050577.json<br>TC-050578 → TD-TC-050578.json<br>TC-050579 → TD-TC-050579.json<br>TC-050580 → TD-TC-050580.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-050070.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050075** (BR94_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-050075.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5563071233663045`**<br>• **Card Discretionary Block Data** = **`31112010328234394112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`1820`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-050075.json line 10](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050075.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-050084 → TD-TC-050084.step1.purchase.json, TD-TC-050084.step2.totals.json<br>TC-050099 → TD-TC-050099.step1.purchase.json, TD-TC-050099.step2.totals.json<br>TC-050114 → TD-TC-050114.step1.purchase.json, TD-TC-050114.step2.totals.json<br>TC-050128 → TD-TC-050128.step1.purchase.json, TD-TC-050128.step2.totals.json<br>TC-050142 → TD-TC-050142.step1.purchase.json, TD-TC-050142.step2.totals.json<br>TC-050156 → TD-TC-050156.step1.purchase.json, TD-TC-050156.step2.totals.json<br>TC-050170 → TD-TC-050170.step1.purchase.json, TD-TC-050170.step2.totals.json<br>TC-050184 → TD-TC-050184.step1.purchase.json, TD-TC-050184.step2.totals.json<br>TC-050212 → TD-TC-050212.step1.auth-only.json, TD-TC-050212.step2.completion.json, TD-TC-050212.step3.totals.json<br>TC-050213 → TD-TC-050213.step1.auth-only.json, TD-TC-050213.step2.totals.json<br>TC-050256 → TD-TC-050256.step1.auth-only.json, TD-TC-050256.step2.completion.json, TD-TC-050256.step3.totals.json<br>TC-050257 → TD-TC-050257.step1.auth-only.json, TD-TC-050257.step2.totals.json<br>TC-050287 → TD-TC-050287.step1.auth-only.json, TD-TC-050287.step2.completion.json, TD-TC-050287.step3.totals.json<br>TC-050288 → TD-TC-050288.step1.auth-only.json, TD-TC-050288.step2.totals.json<br>TC-050318 → TD-TC-050318.step1.auth-only.json, TD-TC-050318.step2.completion.json, TD-TC-050318.step3.totals.json<br>TC-050319 → TD-TC-050319.step1.auth-only.json, TD-TC-050319.step2.totals.json<br>TC-050349 → TD-TC-050349.step1.auth-only.json, TD-TC-050349.step2.completion.json, TD-TC-050349.step3.totals.json<br>TC-050350 → TD-TC-050350.step1.auth-only.json, TD-TC-050350.step2.totals.json<br>TC-050380 → TD-TC-050380.step1.auth-only.json, TD-TC-050380.step2.completion.json, TD-TC-050380.step3.totals.json<br>TC-050381 → TD-TC-050381.step1.auth-only.json, TD-TC-050381.step2.totals.json<br>TC-050410 → TD-TC-050410.step1.auth-only.json, TD-TC-050410.step2.completion.json, TD-TC-050410.step3.totals.json<br>TC-050411 → TD-TC-050411.step1.auth-only.json, TD-TC-050411.step2.totals.json<br>TC-050442 → TD-TC-050442.step1.auth-only.json, TD-TC-050442.step2.completion.json, TD-TC-050442.step3.totals.json<br>TC-050443 → TD-TC-050443.step1.auth-only.json, TD-TC-050443.step2.totals.json<br>TC-050451 → TD-TC-050451.step1.return.json, TD-TC-050451.step2.totals.json<br>TC-050455 → TD-TC-050455.step1.return.json, TD-TC-050455.step2.totals.json<br>TC-050459 → TD-TC-050459.step1.return.json, TD-TC-050459.step2.totals.json<br>TC-050462 → TD-TC-050462.step1.return.json, TD-TC-050462.step2.totals.json<br>TC-050465 → TD-TC-050465.step1.return.json, TD-TC-050465.step2.totals.json<br>TC-050468 → TD-TC-050468.step1.return.json, TD-TC-050468.step2.totals.json<br>TC-050471 → TD-TC-050471.step1.return.json, TD-TC-050471.step2.totals.json<br>TC-050474 → TD-TC-050474.step1.return.json, TD-TC-050474.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'FL  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050084** (BR94_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-050084.step1.purchase.json`, `TD-TC-050084.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-050084.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560837188820944`**<br>• **Card Discretionary Block Data** = **`32072012101214486712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500841`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-050084.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ECS1ZMJW`**<br>• **Software Version** = **`SKMPETXC`**<br>• **Firmware Version** = **`H8FALMG1`**<br>• **Sequence Number** = **`500842`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-050084.step2.totals.json line 20](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050084.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-050161 → TD-TC-050161.json<br>TC-050162 → TD-TC-050162.step1.purchase.json, TD-TC-050162.step2.reversal.json<br>TC-050163 → TD-TC-050163.step1.purchase.json, TD-TC-050163.step2.timeout-reversal.json<br>TC-050166 → TD-TC-050166.step1.purchase.json, TD-TC-050166.step2.timeout-reversal.json<br>TC-050167 → TD-TC-050167.step1.purchase.json, TD-TC-050167.step2.timeout-reversal.json<br>TC-050168 → TD-TC-050168.step1.purchase.json, TD-TC-050168.step2.timeout-reversal.json, TD-TC-050168.step3.timeout-reversal.json, TD-TC-050168.step4.timeout-reversal.json<br>TC-050169 → TD-TC-050169.step1.purchase.json, TD-TC-050169.step2.reversal.json, TD-TC-050169.step3.totals.json<br>TC-050170 → TD-TC-050170.step1.purchase.json, TD-TC-050170.step2.totals.json<br>TC-050388 → TD-TC-050388.json<br>TC-050390 → TD-TC-050390.json<br>TC-050391 → TD-TC-050391.json<br>TC-050392 → TD-TC-050392.json<br>TC-050393 → TD-TC-050393.json<br>TC-050394 → TD-TC-050394.json<br>TC-050396 → TD-TC-050396.json<br>TC-050397 → TD-TC-050397.json<br>TC-050398 → TD-TC-050398.json<br>TC-050399 → TD-TC-050399.json<br>TC-050403 → TD-TC-050403.json<br>TC-050404 → TD-TC-050404.json<br>TC-050405 → TD-TC-050405.step1.auth-only.json, TD-TC-050405.step2.completion.json<br>TC-050406 → TD-TC-050406.step1.auth-only.json, TD-TC-050406.step2.completion.json, TD-TC-050406.step3.reversal.json<br>TC-050407 → TD-TC-050407.step1.auth-only.json, TD-TC-050407.step2.completion.json, TD-TC-050407.step3.timeout-reversal.json<br>TC-050408 → TD-TC-050408.step1.auth-only.json, TD-TC-050408.step2.completion.json<br>TC-050409 → TD-TC-050409.step1.auth-only.json, TD-TC-050409.step2.completion.json<br>TC-050410 → TD-TC-050410.step1.auth-only.json, TD-TC-050410.step2.completion.json, TD-TC-050410.step3.totals.json<br>TC-050411 → TD-TC-050411.step1.auth-only.json, TD-TC-050411.step2.totals.json<br>TC-050413 → TD-TC-050413.json<br>TC-050414 → TD-TC-050414.json<br>TC-050418 → TD-TC-050418.json<br>TC-050470 → TD-TC-050470.json<br>TC-050471 → TD-TC-050471.step1.return.json, TD-TC-050471.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050161** (BR94_TS7_TC6)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-050161.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569031703857729`**<br>• **Card Discretionary Block Data** = **`0630`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`501611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `074`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`1872`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 082` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-050161.json line 58](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050161.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050226 → TD-TC-050226.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a cancellation.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050226** (BR94_TS9_TC43)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-050226.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5533452782154684`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`502261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-050226.json line 23](<../../../../30_11_11_full_run/voyager_fleet/test_data/TD-TC-050226.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050542 → TD-TC-050542.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-050225.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050542** (BR94_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-050542.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564476062816169`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 436](<../../../../30_11_11_full_run/voyager_fleet/test_cases/test_cases.jsonl#L436>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**106 TCs** (Main)<br>TC-050076 → TD-TC-050076.step1.purchase.json, TD-TC-050076.step2.reversal.json<br>TC-050077 → TD-TC-050077.step1.purchase.json, TD-TC-050077.step2.timeout-reversal.json<br>TC-050078 → TD-TC-050078.step1.purchase.json, TD-TC-050078.step2.timeout-reversal.json, TD-TC-050078.step3.timeout-reversal.json<br>TC-050080 → TD-TC-050080.step1.purchase.json, TD-TC-050080.step2.timeout-reversal.json<br>TC-050081 → TD-TC-050081.step1.purchase.json, TD-TC-050081.step2.timeout-reversal.json<br>TC-050082 → TD-TC-050082.step1.purchase.json, TD-TC-050082.step2.timeout-reversal.json, TD-TC-050082.step3.timeout-reversal.json, TD-TC-050082.step4.timeout-reversal.json<br>TC-050083 → TD-TC-050083.step1.purchase.json, TD-TC-050083.step2.reversal.json, TD-TC-050083.step3.totals.json<br>TC-050091 → TD-TC-050091.step1.purchase.json, TD-TC-050091.step2.reversal.json<br>TC-050092 → TD-TC-050092.step1.purchase.json, TD-TC-050092.step2.timeout-reversal.json<br>TC-050093 → TD-TC-050093.step1.purchase.json, TD-TC-050093.step2.timeout-reversal.json, TD-TC-050093.step3.timeout-reversal.json<br>TC-050095 → TD-TC-050095.step1.purchase.json, TD-TC-050095.step2.timeout-reversal.json<br>TC-050096 → TD-TC-050096.step1.purchase.json, TD-TC-050096.step2.timeout-reversal.json<br>TC-050097 → TD-TC-050097.step1.purchase.json, TD-TC-050097.step2.timeout-reversal.json, TD-TC-050097.step3.timeout-reversal.json, TD-TC-050097.step4.timeout-reversal.json<br>TC-050098 → TD-TC-050098.step1.purchase.json, TD-TC-050098.step2.reversal.json, TD-TC-050098.step3.totals.json<br>TC-050106 → TD-TC-050106.step1.purchase.json, TD-TC-050106.step2.reversal.json<br>TC-050107 → TD-TC-050107.step1.purchase.json, TD-TC-050107.step2.timeout-reversal.json<br>TC-050108 → TD-TC-050108.step1.purchase.json, TD-TC-050108.step2.timeout-reversal.json, TD-TC-050108.step3.timeout-reversal.json<br>TC-050110 → TD-TC-050110.step1.purchase.json, TD-TC-050110.step2.timeout-reversal.json<br>TC-050111 → TD-TC-050111.step1.purchase.json, TD-TC-050111.step2.timeout-reversal.json<br>TC-050112 → TD-TC-050112.step1.purchase.json, TD-TC-050112.step2.timeout-reversal.json, TD-TC-050112.step3.timeout-reversal.json, TD-TC-050112.step4.timeout-reversal.json<br>TC-050113 → TD-TC-050113.step1.purchase.json, TD-TC-050113.step2.reversal.json, TD-TC-050113.step3.totals.json<br>TC-050120 → TD-TC-050120.step1.purchase.json, TD-TC-050120.step2.reversal.json<br>TC-050121 → TD-TC-050121.step1.purchase.json, TD-TC-050121.step2.timeout-reversal.json<br>TC-050122 → TD-TC-050122.step1.purchase.json, TD-TC-050122.step2.timeout-reversal.json, TD-TC-050122.step3.timeout-reversal.json<br>TC-050124 → TD-TC-050124.step1.purchase.json, TD-TC-050124.step2.timeout-reversal.json<br>TC-050125 → TD-TC-050125.step1.purchase.json, TD-TC-050125.step2.timeout-reversal.json<br>TC-050126 → TD-TC-050126.step1.purchase.json, TD-TC-050126.step2.timeout-reversal.json, TD-TC-050126.step3.timeout-reversal.json, TD-TC-050126.step4.timeout-reversal.json<br>TC-050127 → TD-TC-050127.step1.purchase.json, TD-TC-050127.step2.reversal.json, TD-TC-050127.step3.totals.json<br>TC-050134 → TD-TC-050134.step1.purchase.json, TD-TC-050134.step2.reversal.json<br>TC-050135 → TD-TC-050135.step1.purchase.json, TD-TC-050135.step2.timeout-reversal.json<br>TC-050136 → TD-TC-050136.step1.purchase.json, TD-TC-050136.step2.timeout-reversal.json, TD-TC-050136.step3.timeout-reversal.json<br>TC-050138 → TD-TC-050138.step1.purchase.json, TD-TC-050138.step2.timeout-reversal.json<br>TC-050139 → TD-TC-050139.step1.purchase.json, TD-TC-050139.step2.timeout-reversal.json<br>TC-050140 → TD-TC-050140.step1.purchase.json, TD-TC-050140.step2.timeout-reversal.json, TD-TC-050140.step3.timeout-reversal.json, TD-TC-050140.step4.timeout-reversal.json<br>TC-050141 → TD-TC-050141.step1.purchase.json, TD-TC-050141.step2.reversal.json, TD-TC-050141.step3.totals.json<br>TC-050148 → TD-TC-050148.step1.purchase.json, TD-TC-050148.step2.reversal.json<br>TC-050149 → TD-TC-050149.step1.purchase.json, TD-TC-050149.step2.timeout-reversal.json<br>TC-050150 → TD-TC-050150.step1.purchase.json, TD-TC-050150.step2.timeout-reversal.json, TD-TC-050150.step3.timeout-reversal.json<br>TC-050152 → TD-TC-050152.step1.purchase.json, TD-TC-050152.step2.timeout-reversal.json<br>TC-050153 → TD-TC-050153.step1.purchase.json, TD-TC-050153.step2.timeout-reversal.json<br>TC-050154 → TD-TC-050154.step1.purchase.json, TD-TC-050154.step2.timeout-reversal.json, TD-TC-050154.step3.timeout-reversal.json, TD-TC-050154.step4.timeout-reversal.json<br>TC-050155 → TD-TC-050155.step1.purchase.json, TD-TC-050155.step2.reversal.json, TD-TC-050155.step3.totals.json<br>TC-050162 → TD-TC-050162.step1.purchase.json, TD-TC-050162.step2.reversal.json<br>TC-050163 → TD-TC-050163.step1.purchase.json, TD-TC-050163.step2.timeout-reversal.json<br>TC-050164 → TD-TC-050164.step1.purchase.json, TD-TC-050164.step2.timeout-reversal.json, TD-TC-050164.step3.timeout-reversal.json<br>TC-050166 → TD-TC-050166.step1.purchase.json, TD-TC-050166.step2.timeout-reversal.json<br>TC-050167 → TD-TC-050167.step1.purchase.json, TD-TC-050167.step2.timeout-reversal.json<br>TC-050168 → TD-TC-050168.step1.purchase.json, TD-TC-050168.step2.timeout-reversal.json, TD-TC-050168.step3.timeout-reversal.json, TD-TC-050168.step4.timeout-reversal.json<br>TC-050169 → TD-TC-050169.step1.purchase.json, TD-TC-050169.step2.reversal.json, TD-TC-050169.step3.totals.json<br>TC-050176 → TD-TC-050176.step1.purchase.json, TD-TC-050176.step2.reversal.json<br>TC-050177 → TD-TC-050177.step1.purchase.json, TD-TC-050177.step2.timeout-reversal.json<br>TC-050178 → TD-TC-050178.step1.purchase.json, TD-TC-050178.step2.timeout-reversal.json, TD-TC-050178.step3.timeout-reversal.json<br>TC-050180 → TD-TC-050180.step1.purchase.json, TD-TC-050180.step2.timeout-reversal.json<br>TC-050181 → TD-TC-050181.step1.purchase.json, TD-TC-050181.step2.timeout-reversal.json<br>TC-050182 → TD-TC-050182.step1.purchase.json, TD-TC-050182.step2.timeout-reversal.json, TD-TC-050182.step3.timeout-reversal.json, TD-TC-050182.step4.timeout-reversal.json<br>TC-050183 → TD-TC-050183.step1.purchase.json, TD-TC-050183.step2.reversal.json, TD-TC-050183.step3.totals.json<br>TC-050206 → TD-TC-050206.step1.auth-only.json, TD-TC-050206.step2.completion.json, TD-TC-050206.step3.reversal.json<br>TC-050207 → TD-TC-050207.step1.auth-only.json, TD-TC-050207.step2.completion.json, TD-TC-050207.step3.timeout-reversal.json<br>TC-050226 → TD-TC-050226.json<br>TC-050228 → TD-TC-050228.json<br>TC-050250 → TD-TC-050250.step1.auth-only.json, TD-TC-050250.step2.completion.json, TD-TC-050250.step3.reversal.json<br>TC-050251 → TD-TC-050251.step1.auth-only.json, TD-TC-050251.step2.completion.json, TD-TC-050251.step3.timeout-reversal.json<br>TC-050283 → TD-TC-050283.step1.auth-only.json, TD-TC-050283.step2.completion.json, TD-TC-050283.step3.reversal.json<br>TC-050284 → TD-TC-050284.step1.auth-only.json, TD-TC-050284.step2.completion.json, TD-TC-050284.step3.timeout-reversal.json<br>TC-050314 → TD-TC-050314.step1.auth-only.json, TD-TC-050314.step2.completion.json, TD-TC-050314.step3.reversal.json<br>TC-050315 → TD-TC-050315.step1.auth-only.json, TD-TC-050315.step2.completion.json, TD-TC-050315.step3.timeout-reversal.json<br>TC-050345 → TD-TC-050345.step1.auth-only.json, TD-TC-050345.step2.completion.json, TD-TC-050345.step3.reversal.json<br>TC-050346 → TD-TC-050346.step1.auth-only.json, TD-TC-050346.step2.completion.json, TD-TC-050346.step3.timeout-reversal.json<br>TC-050376 → TD-TC-050376.step1.auth-only.json, TD-TC-050376.step2.completion.json, TD-TC-050376.step3.reversal.json<br>TC-050377 → TD-TC-050377.step1.auth-only.json, TD-TC-050377.step2.completion.json, TD-TC-050377.step3.timeout-reversal.json<br>TC-050406 → TD-TC-050406.step1.auth-only.json, TD-TC-050406.step2.completion.json, TD-TC-050406.step3.reversal.json<br>TC-050407 → TD-TC-050407.step1.auth-only.json, TD-TC-050407.step2.completion.json, TD-TC-050407.step3.timeout-reversal.json<br>TC-050438 → TD-TC-050438.step1.auth-only.json, TD-TC-050438.step2.completion.json, TD-TC-050438.step3.reversal.json<br>TC-050439 → TD-TC-050439.step1.auth-only.json, TD-TC-050439.step2.completion.json, TD-TC-050439.step3.timeout-reversal.json<br>TC-050450 → TD-TC-050450.json<br>TC-050451 → TD-TC-050451.step1.return.json, TD-TC-050451.step2.totals.json<br>TC-050452 → TD-TC-050452.json<br>TC-050454 → TD-TC-050454.json<br>TC-050455 → TD-TC-050455.step1.return.json, TD-TC-050455.step2.totals.json<br>TC-050456 → TD-TC-050456.json<br>TC-050458 → TD-TC-050458.json<br>TC-050459 → TD-TC-050459.step1.return.json, TD-TC-050459.step2.totals.json<br>TC-050461 → TD-TC-050461.json<br>TC-050462 → TD-TC-050462.step1.return.json, TD-TC-050462.step2.totals.json<br>TC-050464 → TD-TC-050464.json<br>TC-050465 → TD-TC-050465.step1.return.json, TD-TC-050465.step2.totals.json<br>TC-050467 → TD-TC-050467.json<br>TC-050468 → TD-TC-050468.step1.return.json, TD-TC-050468.step2.totals.json<br>TC-050470 → TD-TC-050470.json<br>TC-050471 → TD-TC-050471.step1.return.json, TD-TC-050471.step2.totals.json<br>TC-050473 → TD-TC-050473.json<br>TC-050474 → TD-TC-050474.step1.return.json, TD-TC-050474.step2.totals.json<br>TC-050484 → TD-TC-050484.step1.purchase.json, TD-TC-050484.step2.reversal.json, TD-TC-050484.step3.reversal.json<br>TC-050487 → TD-TC-050487.step1.purchase.json, TD-TC-050487.step2.reversal.json, TD-TC-050487.step3.reversal.json<br>TC-050490 → TD-TC-050490.step1.purchase.json, TD-TC-050490.step2.reversal.json, TD-TC-050490.step3.reversal.json<br>TC-050493 → TD-TC-050493.step1.purchase.json, TD-TC-050493.step2.reversal.json, TD-TC-050493.step3.reversal.json<br>TC-050496 → TD-TC-050496.step1.purchase.json, TD-TC-050496.step2.reversal.json, TD-TC-050496.step3.reversal.json<br>TC-050499 → TD-TC-050499.step1.purchase.json, TD-TC-050499.step2.reversal.json, TD-TC-050499.step3.reversal.json<br>TC-050502 → TD-TC-050502.step1.purchase.json, TD-TC-050502.step2.reversal.json, TD-TC-050502.step3.reversal.json<br>TC-050533 → TD-TC-050533.json<br>TC-050534 → TD-TC-050534.json<br>TC-050535 → TD-TC-050535.json<br>TC-050536 → TD-TC-050536.json<br>TC-050537 → TD-TC-050537.json<br>TC-050538 → TD-TC-050538.json<br>TC-050539 → TD-TC-050539.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-050070.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050076** (BR94_TS1_TC10)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-050076.step1.purchase.json`, `TD-TC-050076.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-050076.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562603499007813`**<br>• **Card Discretionary Block Data** = **`31032017052124844812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-050076.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562603499007813`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500761`**<br>• **Approval Number** = **`V0KIS6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/voyager_fleet/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**472 TCs** (Main)<br>TC-050070 → TD-TC-050070.step1.purchase.json, TD-TC-050070.step2.reversal.json<br>TC-050071 → TD-TC-050071.step1.purchase.json, TD-TC-050071.step2.reversal.json<br>TC-050072 → TD-TC-050072.step1.purchase.json, TD-TC-050072.step2.reversal.json<br>TC-050073 → TD-TC-050073.step1.purchase.json, TD-TC-050073.step2.timeout-reversal.json<br>TC-050074 → TD-TC-050074.step1.purchase.json, TD-TC-050074.step2.timeout-reversal.json<br>TC-050075 → TD-TC-050075.json<br>TC-050076 → TD-TC-050076.step1.purchase.json, TD-TC-050076.step2.reversal.json<br>TC-050077 → TD-TC-050077.step1.purchase.json, TD-TC-050077.step2.timeout-reversal.json<br>TC-050078 → TD-TC-050078.step1.purchase.json, TD-TC-050078.step2.timeout-reversal.json, TD-TC-050078.step3.timeout-reversal.json<br>TC-050079 → TD-TC-050079.step1.purchase.json, TD-TC-050079.step2.timeout-reversal.json<br>TC-050080 → TD-TC-050080.step1.purchase.json, TD-TC-050080.step2.timeout-reversal.json<br>TC-050081 → TD-TC-050081.step1.purchase.json, TD-TC-050081.step2.timeout-reversal.json<br>TC-050082 → TD-TC-050082.step1.purchase.json, TD-TC-050082.step2.timeout-reversal.json, TD-TC-050082.step3.timeout-reversal.json, TD-TC-050082.step4.timeout-reversal.json<br>TC-050083 → TD-TC-050083.step1.purchase.json, TD-TC-050083.step2.reversal.json, TD-TC-050083.step3.totals.json<br>TC-050084 → TD-TC-050084.step1.purchase.json, TD-TC-050084.step2.totals.json<br>TC-050085 → TD-TC-050085.json<br>TC-050086 → TD-TC-050086.step1.purchase.json, TD-TC-050086.step2.reversal.json<br>TC-050087 → TD-TC-050087.step1.purchase.json, TD-TC-050087.step2.reversal.json<br>TC-050088 → TD-TC-050088.step1.purchase.json, TD-TC-050088.step2.timeout-reversal.json<br>TC-050089 → TD-TC-050089.step1.purchase.json, TD-TC-050089.step2.timeout-reversal.json<br>TC-050090 → TD-TC-050090.json<br>TC-050091 → TD-TC-050091.step1.purchase.json, TD-TC-050091.step2.reversal.json<br>TC-050092 → TD-TC-050092.step1.purchase.json, TD-TC-050092.step2.timeout-reversal.json<br>TC-050093 → TD-TC-050093.step1.purchase.json, TD-TC-050093.step2.timeout-reversal.json, TD-TC-050093.step3.timeout-reversal.json<br>TC-050094 → TD-TC-050094.step1.purchase.json, TD-TC-050094.step2.timeout-reversal.json<br>TC-050095 → TD-TC-050095.step1.purchase.json, TD-TC-050095.step2.timeout-reversal.json<br>TC-050096 → TD-TC-050096.step1.purchase.json, TD-TC-050096.step2.timeout-reversal.json<br>TC-050097 → TD-TC-050097.step1.purchase.json, TD-TC-050097.step2.timeout-reversal.json, TD-TC-050097.step3.timeout-reversal.json, TD-TC-050097.step4.timeout-reversal.json<br>TC-050098 → TD-TC-050098.step1.purchase.json, TD-TC-050098.step2.reversal.json, TD-TC-050098.step3.totals.json<br>TC-050099 → TD-TC-050099.step1.purchase.json, TD-TC-050099.step2.totals.json<br>TC-050100 → TD-TC-050100.json<br>TC-050101 → TD-TC-050101.step1.purchase.json, TD-TC-050101.step2.reversal.json<br>TC-050102 → TD-TC-050102.step1.purchase.json, TD-TC-050102.step2.reversal.json<br>TC-050103 → TD-TC-050103.step1.purchase.json, TD-TC-050103.step2.timeout-reversal.json<br>TC-050104 → TD-TC-050104.step1.purchase.json, TD-TC-050104.step2.timeout-reversal.json<br>TC-050105 → TD-TC-050105.json<br>TC-050106 → TD-TC-050106.step1.purchase.json, TD-TC-050106.step2.reversal.json<br>TC-050107 → TD-TC-050107.step1.purchase.json, TD-TC-050107.step2.timeout-reversal.json<br>TC-050108 → TD-TC-050108.step1.purchase.json, TD-TC-050108.step2.timeout-reversal.json, TD-TC-050108.step3.timeout-reversal.json<br>TC-050109 → TD-TC-050109.step1.purchase.json, TD-TC-050109.step2.timeout-reversal.json<br>TC-050110 → TD-TC-050110.step1.purchase.json, TD-TC-050110.step2.timeout-reversal.json<br>TC-050111 → TD-TC-050111.step1.purchase.json, TD-TC-050111.step2.timeout-reversal.json<br>TC-050112 → TD-TC-050112.step1.purchase.json, TD-TC-050112.step2.timeout-reversal.json, TD-TC-050112.step3.timeout-reversal.json, TD-TC-050112.step4.timeout-reversal.json<br>TC-050113 → TD-TC-050113.step1.purchase.json, TD-TC-050113.step2.reversal.json, TD-TC-050113.step3.totals.json<br>TC-050114 → TD-TC-050114.step1.purchase.json, TD-TC-050114.step2.totals.json<br>TC-050115 → TD-TC-050115.step1.purchase.json, TD-TC-050115.step2.reversal.json<br>TC-050116 → TD-TC-050116.step1.purchase.json, TD-TC-050116.step2.reversal.json<br>TC-050117 → TD-TC-050117.step1.purchase.json, TD-TC-050117.step2.timeout-reversal.json<br>TC-050118 → TD-TC-050118.step1.purchase.json, TD-TC-050118.step2.timeout-reversal.json<br>TC-050119 → TD-TC-050119.json<br>TC-050120 → TD-TC-050120.step1.purchase.json, TD-TC-050120.step2.reversal.json<br>TC-050121 → TD-TC-050121.step1.purchase.json, TD-TC-050121.step2.timeout-reversal.json<br>TC-050122 → TD-TC-050122.step1.purchase.json, TD-TC-050122.step2.timeout-reversal.json, TD-TC-050122.step3.timeout-reversal.json<br>TC-050123 → TD-TC-050123.step1.purchase.json, TD-TC-050123.step2.timeout-reversal.json<br>TC-050124 → TD-TC-050124.step1.purchase.json, TD-TC-050124.step2.timeout-reversal.json<br>TC-050125 → TD-TC-050125.step1.purchase.json, TD-TC-050125.step2.timeout-reversal.json<br>TC-050126 → TD-TC-050126.step1.purchase.json, TD-TC-050126.step2.timeout-reversal.json, TD-TC-050126.step3.timeout-reversal.json, TD-TC-050126.step4.timeout-reversal.json<br>TC-050127 → TD-TC-050127.step1.purchase.json, TD-TC-050127.step2.reversal.json, TD-TC-050127.step3.totals.json<br>TC-050128 → TD-TC-050128.step1.purchase.json, TD-TC-050128.step2.totals.json<br>TC-050129 → TD-TC-050129.step1.purchase.json, TD-TC-050129.step2.reversal.json<br>TC-050130 → TD-TC-050130.step1.purchase.json, TD-TC-050130.step2.reversal.json<br>TC-050131 → TD-TC-050131.step1.purchase.json, TD-TC-050131.step2.timeout-reversal.json<br>TC-050132 → TD-TC-050132.step1.purchase.json, TD-TC-050132.step2.timeout-reversal.json<br>TC-050133 → TD-TC-050133.json<br>TC-050134 → TD-TC-050134.step1.purchase.json, TD-TC-050134.step2.reversal.json<br>TC-050135 → TD-TC-050135.step1.purchase.json, TD-TC-050135.step2.timeout-reversal.json<br>TC-050136 → TD-TC-050136.step1.purchase.json, TD-TC-050136.step2.timeout-reversal.json, TD-TC-050136.step3.timeout-reversal.json<br>TC-050137 → TD-TC-050137.step1.purchase.json, TD-TC-050137.step2.timeout-reversal.json<br>TC-050138 → TD-TC-050138.step1.purchase.json, TD-TC-050138.step2.timeout-reversal.json<br>TC-050139 → TD-TC-050139.step1.purchase.json, TD-TC-050139.step2.timeout-reversal.json<br>TC-050140 → TD-TC-050140.step1.purchase.json, TD-TC-050140.step2.timeout-reversal.json, TD-TC-050140.step3.timeout-reversal.json, TD-TC-050140.step4.timeout-reversal.json<br>TC-050141 → TD-TC-050141.step1.purchase.json, TD-TC-050141.step2.reversal.json, TD-TC-050141.step3.totals.json<br>TC-050142 → TD-TC-050142.step1.purchase.json, TD-TC-050142.step2.totals.json<br>TC-050143 → TD-TC-050143.step1.purchase.json, TD-TC-050143.step2.reversal.json<br>TC-050144 → TD-TC-050144.step1.purchase.json, TD-TC-050144.step2.reversal.json<br>TC-050145 → TD-TC-050145.step1.purchase.json, TD-TC-050145.step2.timeout-reversal.json<br>TC-050146 → TD-TC-050146.step1.purchase.json, TD-TC-050146.step2.timeout-reversal.json<br>TC-050147 → TD-TC-050147.json<br>TC-050148 → TD-TC-050148.step1.purchase.json, TD-TC-050148.step2.reversal.json<br>TC-050149 → TD-TC-050149.step1.purchase.json, TD-TC-050149.step2.timeout-reversal.json<br>TC-050150 → TD-TC-050150.step1.purchase.json, TD-TC-050150.step2.timeout-reversal.json, TD-TC-050150.step3.timeout-reversal.json<br>TC-050151 → TD-TC-050151.step1.purchase.json, TD-TC-050151.step2.timeout-reversal.json<br>TC-050152 → TD-TC-050152.step1.purchase.json, TD-TC-050152.step2.timeout-reversal.json<br>TC-050153 → TD-TC-050153.step1.purchase.json, TD-TC-050153.step2.timeout-reversal.json<br>TC-050154 → TD-TC-050154.step1.purchase.json, TD-TC-050154.step2.timeout-reversal.json, TD-TC-050154.step3.timeout-reversal.json, TD-TC-050154.step4.timeout-reversal.json<br>TC-050155 → TD-TC-050155.step1.purchase.json, TD-TC-050155.step2.reversal.json, TD-TC-050155.step3.totals.json<br>TC-050156 → TD-TC-050156.step1.purchase.json, TD-TC-050156.step2.totals.json<br>TC-050157 → TD-TC-050157.step1.purchase.json, TD-TC-050157.step2.reversal.json<br>TC-050158 → TD-TC-050158.step1.purchase.json, TD-TC-050158.step2.reversal.json<br>TC-050159 → TD-TC-050159.step1.purchase.json, TD-TC-050159.step2.timeout-reversal.json<br>TC-050160 → TD-TC-050160.step1.purchase.json, TD-TC-050160.step2.timeout-reversal.json<br>TC-050161 → TD-TC-050161.json<br>TC-050162 → TD-TC-050162.step1.purchase.json, TD-TC-050162.step2.reversal.json<br>TC-050163 → TD-TC-050163.step1.purchase.json, TD-TC-050163.step2.timeout-reversal.json<br>TC-050164 → TD-TC-050164.step1.purchase.json, TD-TC-050164.step2.timeout-reversal.json, TD-TC-050164.step3.timeout-reversal.json<br>TC-050165 → TD-TC-050165.step1.purchase.json, TD-TC-050165.step2.timeout-reversal.json<br>TC-050166 → TD-TC-050166.step1.purchase.json, TD-TC-050166.step2.timeout-reversal.json<br>TC-050167 → TD-TC-050167.step1.purchase.json, TD-TC-050167.step2.timeout-reversal.json<br>TC-050168 → TD-TC-050168.step1.purchase.json, TD-TC-050168.step2.timeout-reversal.json, TD-TC-050168.step3.timeout-reversal.json, TD-TC-050168.step4.timeout-reversal.json<br>TC-050169 → TD-TC-050169.step1.purchase.json, TD-TC-050169.step2.reversal.json, TD-TC-050169.step3.totals.json<br>TC-050170 → TD-TC-050170.step1.purchase.json, TD-TC-050170.step2.totals.json<br>TC-050171 → TD-TC-050171.step1.purchase.json, TD-TC-050171.step2.reversal.json<br>TC-050172 → TD-TC-050172.step1.purchase.json, TD-TC-050172.step2.reversal.json<br>TC-050173 → TD-TC-050173.step1.purchase.json, TD-TC-050173.step2.timeout-reversal.json<br>TC-050174 → TD-TC-050174.step1.purchase.json, TD-TC-050174.step2.timeout-reversal.json<br>TC-050175 → TD-TC-050175.json<br>TC-050176 → TD-TC-050176.step1.purchase.json, TD-TC-050176.step2.reversal.json<br>TC-050177 → TD-TC-050177.step1.purchase.json, TD-TC-050177.step2.timeout-reversal.json<br>TC-050178 → TD-TC-050178.step1.purchase.json, TD-TC-050178.step2.timeout-reversal.json, TD-TC-050178.step3.timeout-reversal.json<br>TC-050179 → TD-TC-050179.step1.purchase.json, TD-TC-050179.step2.timeout-reversal.json<br>TC-050180 → TD-TC-050180.step1.purchase.json, TD-TC-050180.step2.timeout-reversal.json<br>TC-050181 → TD-TC-050181.step1.purchase.json, TD-TC-050181.step2.timeout-reversal.json<br>TC-050182 → TD-TC-050182.step1.purchase.json, TD-TC-050182.step2.timeout-reversal.json, TD-TC-050182.step3.timeout-reversal.json, TD-TC-050182.step4.timeout-reversal.json<br>TC-050183 → TD-TC-050183.step1.purchase.json, TD-TC-050183.step2.reversal.json, TD-TC-050183.step3.totals.json<br>TC-050184 → TD-TC-050184.step1.purchase.json, TD-TC-050184.step2.totals.json<br>TC-050185 → TD-TC-050185.step1.auth-only.json, TD-TC-050185.step2.completion.json<br>TC-050186 → TD-TC-050186.json<br>TC-050187 → TD-TC-050187.json<br>TC-050188 → TD-TC-050188.json<br>TC-050189 → TD-TC-050189.json<br>TC-050190 → TD-TC-050190.json<br>TC-050191 → TD-TC-050191.json<br>TC-050192 → TD-TC-050192.json<br>TC-050193 → TD-TC-050193.json<br>TC-050194 → TD-TC-050194.json<br>TC-050195 → TD-TC-050195.json<br>TC-050196 → TD-TC-050196.json<br>TC-050197 → TD-TC-050197.json<br>TC-050198 → TD-TC-050198.json<br>TC-050199 → TD-TC-050199.json<br>TC-050200 → TD-TC-050200.step1.auth-only.json, TD-TC-050200.step2.completion.json<br>TC-050201 → TD-TC-050201.step1.auth-only.json, TD-TC-050201.step2.completion.json<br>TC-050202 → TD-TC-050202.json<br>TC-050203 → TD-TC-050203.json<br>TC-050204 → TD-TC-050204.json<br>TC-050205 → TD-TC-050205.step1.auth-only.json, TD-TC-050205.step2.completion.json<br>TC-050206 → TD-TC-050206.step1.auth-only.json, TD-TC-050206.step2.completion.json, TD-TC-050206.step3.reversal.json<br>TC-050207 → TD-TC-050207.step1.auth-only.json, TD-TC-050207.step2.completion.json, TD-TC-050207.step3.timeout-reversal.json<br>TC-050208 → TD-TC-050208.step1.auth-only.json, TD-TC-050208.step2.completion.json<br>TC-050209 → TD-TC-050209.step1.auth-only.json, TD-TC-050209.step2.completion.json<br>TC-050210 → TD-TC-050210.step1.auth-only.json, TD-TC-050210.step2.completion.json<br>TC-050211 → TD-TC-050211.step1.auth-only.json, TD-TC-050211.step2.completion.json<br>TC-050212 → TD-TC-050212.step1.auth-only.json, TD-TC-050212.step2.completion.json, TD-TC-050212.step3.totals.json<br>TC-050213 → TD-TC-050213.step1.auth-only.json, TD-TC-050213.step2.totals.json<br>TC-050214 → TD-TC-050214.json<br>TC-050215 → TD-TC-050215.json<br>TC-050216 → TD-TC-050216.json<br>TC-050217 → TD-TC-050217.step1.auth-only.json, TD-TC-050217.step2.completion.json<br>TC-050218 → TD-TC-050218.json<br>TC-050219 → TD-TC-050219.json<br>TC-050220 → TD-TC-050220.json<br>TC-050221 → TD-TC-050221.json<br>TC-050222 → TD-TC-050222.json<br>TC-050223 → TD-TC-050223.json<br>TC-050224 → TD-TC-050224.json<br>TC-050225 → TD-TC-050225.json<br>TC-050226 → TD-TC-050226.json<br>TC-050227 → TD-TC-050227.json<br>TC-050228 → TD-TC-050228.json<br>TC-050229 → TD-TC-050229.json<br>TC-050230 → TD-TC-050230.json<br>TC-050231 → TD-TC-050231.json<br>TC-050232 → TD-TC-050232.json<br>TC-050233 → TD-TC-050233.json<br>TC-050234 → TD-TC-050234.json<br>TC-050235 → TD-TC-050235.json<br>TC-050236 → TD-TC-050236.json<br>TC-050237 → TD-TC-050237.json<br>TC-050238 → TD-TC-050238.json<br>TC-050239 → TD-TC-050239.json<br>TC-050240 → TD-TC-050240.json<br>TC-050241 → TD-TC-050241.json<br>TC-050242 → TD-TC-050242.json<br>TC-050243 → TD-TC-050243.step1.auth-only.json, TD-TC-050243.step2.completion.json<br>TC-050244 → TD-TC-050244.step1.auth-only.json, TD-TC-050244.step2.completion.json<br>TC-050245 → TD-TC-050245.json<br>TC-050246 → TD-TC-050246.json<br>TC-050247 → TD-TC-050247.json<br>TC-050248 → TD-TC-050248.json<br>TC-050249 → TD-TC-050249.step1.auth-only.json, TD-TC-050249.step2.completion.json<br>TC-050250 → TD-TC-050250.step1.auth-only.json, TD-TC-050250.step2.completion.json, TD-TC-050250.step3.reversal.json<br>TC-050251 → TD-TC-050251.step1.auth-only.json, TD-TC-050251.step2.completion.json, TD-TC-050251.step3.timeout-reversal.json<br>TC-050252 → TD-TC-050252.step1.auth-only.json, TD-TC-050252.step2.completion.json<br>TC-050253 → TD-TC-050253.step1.auth-only.json, TD-TC-050253.step2.completion.json<br>TC-050254 → TD-TC-050254.step1.auth-only.json, TD-TC-050254.step2.completion.json<br>TC-050255 → TD-TC-050255.step1.auth-only.json, TD-TC-050255.step2.completion.json<br>TC-050256 → TD-TC-050256.step1.auth-only.json, TD-TC-050256.step2.completion.json, TD-TC-050256.step3.totals.json<br>TC-050257 → TD-TC-050257.step1.auth-only.json, TD-TC-050257.step2.totals.json<br>TC-050258 → TD-TC-050258.json<br>TC-050259 → TD-TC-050259.step1.auth-only.json, TD-TC-050259.step2.completion.json<br>TC-050260 → TD-TC-050260.json<br>TC-050261 → TD-TC-050261.json<br>TC-050262 → TD-TC-050262.json<br>TC-050263 → TD-TC-050263.json<br>TC-050264 → TD-TC-050264.json<br>TC-050266 → TD-TC-050266.json<br>TC-050267 → TD-TC-050267.json<br>TC-050268 → TD-TC-050268.json<br>TC-050269 → TD-TC-050269.json<br>TC-050270 → TD-TC-050270.json<br>TC-050272 → TD-TC-050272.json<br>TC-050273 → TD-TC-050273.json<br>TC-050274 → TD-TC-050274.json<br>TC-050275 → TD-TC-050275.json<br>TC-050277 → TD-TC-050277.step1.auth-only.json, TD-TC-050277.step2.completion.json<br>TC-050278 → TD-TC-050278.step1.auth-only.json, TD-TC-050278.step2.completion.json<br>TC-050279 → TD-TC-050279.json<br>TC-050281 → TD-TC-050281.json<br>TC-050282 → TD-TC-050282.step1.auth-only.json, TD-TC-050282.step2.completion.json<br>TC-050283 → TD-TC-050283.step1.auth-only.json, TD-TC-050283.step2.completion.json, TD-TC-050283.step3.reversal.json<br>TC-050284 → TD-TC-050284.step1.auth-only.json, TD-TC-050284.step2.completion.json, TD-TC-050284.step3.timeout-reversal.json<br>TC-050285 → TD-TC-050285.step1.auth-only.json, TD-TC-050285.step2.completion.json<br>TC-050286 → TD-TC-050286.step1.auth-only.json, TD-TC-050286.step2.completion.json<br>TC-050287 → TD-TC-050287.step1.auth-only.json, TD-TC-050287.step2.completion.json, TD-TC-050287.step3.totals.json<br>TC-050288 → TD-TC-050288.step1.auth-only.json, TD-TC-050288.step2.totals.json<br>TC-050289 → TD-TC-050289.json<br>TC-050290 → TD-TC-050290.step1.auth-only.json, TD-TC-050290.step2.completion.json<br>TC-050291 → TD-TC-050291.json<br>TC-050292 → TD-TC-050292.json<br>TC-050293 → TD-TC-050293.json<br>TC-050295 → TD-TC-050295.json<br>TC-050297 → TD-TC-050297.json<br>TC-050298 → TD-TC-050298.json<br>TC-050299 → TD-TC-050299.json<br>TC-050300 → TD-TC-050300.json<br>TC-050301 → TD-TC-050301.json<br>TC-050303 → TD-TC-050303.json<br>TC-050304 → TD-TC-050304.json<br>TC-050305 → TD-TC-050305.json<br>TC-050306 → TD-TC-050306.json<br>TC-050308 → TD-TC-050308.step1.auth-only.json, TD-TC-050308.step2.completion.json<br>TC-050309 → TD-TC-050309.step1.auth-only.json, TD-TC-050309.step2.completion.json<br>TC-050310 → TD-TC-050310.json<br>TC-050312 → TD-TC-050312.json<br>TC-050313 → TD-TC-050313.step1.auth-only.json, TD-TC-050313.step2.completion.json<br>TC-050314 → TD-TC-050314.step1.auth-only.json, TD-TC-050314.step2.completion.json, TD-TC-050314.step3.reversal.json<br>TC-050315 → TD-TC-050315.step1.auth-only.json, TD-TC-050315.step2.completion.json, TD-TC-050315.step3.timeout-reversal.json<br>TC-050316 → TD-TC-050316.step1.auth-only.json, TD-TC-050316.step2.completion.json<br>TC-050317 → TD-TC-050317.step1.auth-only.json, TD-TC-050317.step2.completion.json<br>TC-050318 → TD-TC-050318.step1.auth-only.json, TD-TC-050318.step2.completion.json, TD-TC-050318.step3.totals.json<br>TC-050319 → TD-TC-050319.step1.auth-only.json, TD-TC-050319.step2.totals.json<br>TC-050320 → TD-TC-050320.json<br>TC-050321 → TD-TC-050321.step1.auth-only.json, TD-TC-050321.step2.completion.json<br>TC-050322 → TD-TC-050322.json<br>TC-050323 → TD-TC-050323.json<br>TC-050324 → TD-TC-050324.json<br>TC-050326 → TD-TC-050326.json<br>TC-050328 → TD-TC-050328.json<br>TC-050329 → TD-TC-050329.json<br>TC-050330 → TD-TC-050330.json<br>TC-050331 → TD-TC-050331.json<br>TC-050332 → TD-TC-050332.json<br>TC-050334 → TD-TC-050334.json<br>TC-050335 → TD-TC-050335.json<br>TC-050336 → TD-TC-050336.json<br>TC-050337 → TD-TC-050337.json<br>TC-050339 → TD-TC-050339.step1.auth-only.json, TD-TC-050339.step2.completion.json<br>TC-050340 → TD-TC-050340.step1.auth-only.json, TD-TC-050340.step2.completion.json<br>TC-050341 → TD-TC-050341.json<br>TC-050343 → TD-TC-050343.json<br>TC-050344 → TD-TC-050344.step1.auth-only.json, TD-TC-050344.step2.completion.json<br>TC-050345 → TD-TC-050345.step1.auth-only.json, TD-TC-050345.step2.completion.json, TD-TC-050345.step3.reversal.json<br>TC-050346 → TD-TC-050346.step1.auth-only.json, TD-TC-050346.step2.completion.json, TD-TC-050346.step3.timeout-reversal.json<br>TC-050347 → TD-TC-050347.step1.auth-only.json, TD-TC-050347.step2.completion.json<br>TC-050348 → TD-TC-050348.step1.auth-only.json, TD-TC-050348.step2.completion.json<br>TC-050349 → TD-TC-050349.step1.auth-only.json, TD-TC-050349.step2.completion.json, TD-TC-050349.step3.totals.json<br>TC-050350 → TD-TC-050350.step1.auth-only.json, TD-TC-050350.step2.totals.json<br>TC-050351 → TD-TC-050351.json<br>TC-050352 → TD-TC-050352.step1.auth-only.json, TD-TC-050352.step2.completion.json<br>TC-050353 → TD-TC-050353.json<br>TC-050354 → TD-TC-050354.json<br>TC-050355 → TD-TC-050355.json<br>TC-050357 → TD-TC-050357.json<br>TC-050359 → TD-TC-050359.json<br>TC-050360 → TD-TC-050360.json<br>TC-050361 → TD-TC-050361.json<br>TC-050362 → TD-TC-050362.json<br>TC-050363 → TD-TC-050363.json<br>TC-050365 → TD-TC-050365.json<br>TC-050366 → TD-TC-050366.json<br>TC-050367 → TD-TC-050367.json<br>TC-050368 → TD-TC-050368.json<br>TC-050370 → TD-TC-050370.step1.auth-only.json, TD-TC-050370.step2.completion.json<br>TC-050371 → TD-TC-050371.step1.auth-only.json, TD-TC-050371.step2.completion.json<br>TC-050372 → TD-TC-050372.json<br>TC-050374 → TD-TC-050374.json<br>TC-050375 → TD-TC-050375.step1.auth-only.json, TD-TC-050375.step2.completion.json<br>TC-050376 → TD-TC-050376.step1.auth-only.json, TD-TC-050376.step2.completion.json, TD-TC-050376.step3.reversal.json<br>TC-050377 → TD-TC-050377.step1.auth-only.json, TD-TC-050377.step2.completion.json, TD-TC-050377.step3.timeout-reversal.json<br>TC-050378 → TD-TC-050378.step1.auth-only.json, TD-TC-050378.step2.completion.json<br>TC-050379 → TD-TC-050379.step1.auth-only.json, TD-TC-050379.step2.completion.json<br>TC-050380 → TD-TC-050380.step1.auth-only.json, TD-TC-050380.step2.completion.json, TD-TC-050380.step3.totals.json<br>TC-050381 → TD-TC-050381.step1.auth-only.json, TD-TC-050381.step2.totals.json<br>TC-050382 → TD-TC-050382.json<br>TC-050383 → TD-TC-050383.step1.auth-only.json, TD-TC-050383.step2.completion.json<br>TC-050384 → TD-TC-050384.json<br>TC-050385 → TD-TC-050385.json<br>TC-050386 → TD-TC-050386.json<br>TC-050388 → TD-TC-050388.json<br>TC-050390 → TD-TC-050390.json<br>TC-050391 → TD-TC-050391.json<br>TC-050392 → TD-TC-050392.json<br>TC-050393 → TD-TC-050393.json<br>TC-050394 → TD-TC-050394.json<br>TC-050396 → TD-TC-050396.json<br>TC-050397 → TD-TC-050397.json<br>TC-050398 → TD-TC-050398.json<br>TC-050399 → TD-TC-050399.json<br>TC-050401 → TD-TC-050401.step1.auth-only.json, TD-TC-050401.step2.completion.json<br>TC-050402 → TD-TC-050402.step1.auth-only.json, TD-TC-050402.step2.completion.json<br>TC-050403 → TD-TC-050403.json<br>TC-050404 → TD-TC-050404.json<br>TC-050405 → TD-TC-050405.step1.auth-only.json, TD-TC-050405.step2.completion.json<br>TC-050406 → TD-TC-050406.step1.auth-only.json, TD-TC-050406.step2.completion.json, TD-TC-050406.step3.reversal.json<br>TC-050407 → TD-TC-050407.step1.auth-only.json, TD-TC-050407.step2.completion.json, TD-TC-050407.step3.timeout-reversal.json<br>TC-050408 → TD-TC-050408.step1.auth-only.json, TD-TC-050408.step2.completion.json<br>TC-050409 → TD-TC-050409.step1.auth-only.json, TD-TC-050409.step2.completion.json<br>TC-050410 → TD-TC-050410.step1.auth-only.json, TD-TC-050410.step2.completion.json, TD-TC-050410.step3.totals.json<br>TC-050411 → TD-TC-050411.step1.auth-only.json, TD-TC-050411.step2.totals.json<br>TC-050412 → TD-TC-050412.step1.auth-only.json, TD-TC-050412.step2.completion.json<br>TC-050413 → TD-TC-050413.json<br>TC-050414 → TD-TC-050414.json<br>TC-050416 → TD-TC-050416.json<br>TC-050418 → TD-TC-050418.json<br>TC-050419 → TD-TC-050419.json<br>TC-050421 → TD-TC-050421.json<br>TC-050422 → TD-TC-050422.json<br>TC-050423 → TD-TC-050423.json<br>TC-050424 → TD-TC-050424.json<br>TC-050425 → TD-TC-050425.json<br>TC-050427 → TD-TC-050427.json<br>TC-050428 → TD-TC-050428.json<br>TC-050429 → TD-TC-050429.json<br>TC-050430 → TD-TC-050430.json<br>TC-050432 → TD-TC-050432.step1.auth-only.json, TD-TC-050432.step2.completion.json<br>TC-050433 → TD-TC-050433.step1.auth-only.json, TD-TC-050433.step2.completion.json<br>TC-050434 → TD-TC-050434.json<br>TC-050436 → TD-TC-050436.json<br>TC-050437 → TD-TC-050437.step1.auth-only.json, TD-TC-050437.step2.completion.json<br>TC-050438 → TD-TC-050438.step1.auth-only.json, TD-TC-050438.step2.completion.json, TD-TC-050438.step3.reversal.json<br>TC-050439 → TD-TC-050439.step1.auth-only.json, TD-TC-050439.step2.completion.json, TD-TC-050439.step3.timeout-reversal.json<br>TC-050440 → TD-TC-050440.step1.auth-only.json, TD-TC-050440.step2.completion.json<br>TC-050441 → TD-TC-050441.step1.auth-only.json, TD-TC-050441.step2.completion.json<br>TC-050442 → TD-TC-050442.step1.auth-only.json, TD-TC-050442.step2.completion.json, TD-TC-050442.step3.totals.json<br>TC-050443 → TD-TC-050443.step1.auth-only.json, TD-TC-050443.step2.totals.json<br>TC-050444 → TD-TC-050444.json<br>TC-050445 → TD-TC-050445.step1.auth-only.json, TD-TC-050445.step2.completion.json<br>TC-050446 → TD-TC-050446.json<br>TC-050447 → TD-TC-050447.json<br>TC-050448 → TD-TC-050448.json<br>TC-050450 → TD-TC-050450.json<br>TC-050451 → TD-TC-050451.step1.return.json, TD-TC-050451.step2.totals.json<br>TC-050452 → TD-TC-050452.json<br>TC-050453 → TD-TC-050453.json<br>TC-050454 → TD-TC-050454.json<br>TC-050455 → TD-TC-050455.step1.return.json, TD-TC-050455.step2.totals.json<br>TC-050456 → TD-TC-050456.json<br>TC-050457 → TD-TC-050457.json<br>TC-050458 → TD-TC-050458.json<br>TC-050459 → TD-TC-050459.step1.return.json, TD-TC-050459.step2.totals.json<br>TC-050460 → TD-TC-050460.json<br>TC-050461 → TD-TC-050461.json<br>TC-050462 → TD-TC-050462.step1.return.json, TD-TC-050462.step2.totals.json<br>TC-050463 → TD-TC-050463.json<br>TC-050464 → TD-TC-050464.json<br>TC-050465 → TD-TC-050465.step1.return.json, TD-TC-050465.step2.totals.json<br>TC-050466 → TD-TC-050466.json<br>TC-050467 → TD-TC-050467.json<br>TC-050468 → TD-TC-050468.step1.return.json, TD-TC-050468.step2.totals.json<br>TC-050469 → TD-TC-050469.json<br>TC-050470 → TD-TC-050470.json<br>TC-050471 → TD-TC-050471.step1.return.json, TD-TC-050471.step2.totals.json<br>TC-050472 → TD-TC-050472.json<br>TC-050473 → TD-TC-050473.json<br>TC-050474 → TD-TC-050474.step1.return.json, TD-TC-050474.step2.totals.json<br>TC-050475 → TD-TC-050475.json<br>TC-050476 → TD-TC-050476.json<br>TC-050477 → TD-TC-050477.json<br>TC-050478 → TD-TC-050478.json<br>TC-050479 → TD-TC-050479.json<br>TC-050480 → TD-TC-050480.json<br>TC-050481 → TD-TC-050481.json<br>TC-050482 → TD-TC-050482.json<br>TC-050483 → TD-TC-050483.json<br>TC-050484 → TD-TC-050484.step1.purchase.json, TD-TC-050484.step2.reversal.json, TD-TC-050484.step3.reversal.json<br>TC-050485 → TD-TC-050485.json<br>TC-050486 → TD-TC-050486.json<br>TC-050487 → TD-TC-050487.step1.purchase.json, TD-TC-050487.step2.reversal.json, TD-TC-050487.step3.reversal.json<br>TC-050488 → TD-TC-050488.json<br>TC-050489 → TD-TC-050489.json<br>TC-050490 → TD-TC-050490.step1.purchase.json, TD-TC-050490.step2.reversal.json, TD-TC-050490.step3.reversal.json<br>TC-050491 → TD-TC-050491.json<br>TC-050492 → TD-TC-050492.json<br>TC-050493 → TD-TC-050493.step1.purchase.json, TD-TC-050493.step2.reversal.json, TD-TC-050493.step3.reversal.json<br>TC-050494 → TD-TC-050494.json<br>TC-050495 → TD-TC-050495.json<br>TC-050496 → TD-TC-050496.step1.purchase.json, TD-TC-050496.step2.reversal.json, TD-TC-050496.step3.reversal.json<br>TC-050497 → TD-TC-050497.json<br>TC-050498 → TD-TC-050498.json<br>TC-050499 → TD-TC-050499.step1.purchase.json, TD-TC-050499.step2.reversal.json, TD-TC-050499.step3.reversal.json<br>… and 72 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.513 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.513 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "94 Voyager Fleet" for p.513. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050070** (BR94_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-050070.step1.purchase.json`, `TD-TC-050070.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-050070.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5563311365176873`**<br>• **Card Discretionary Block Data** = **`29112015250402309312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500701`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`049`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-050070.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5563311365176873`**<br>• **Card Discretionary Block Data** = **`2911`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`500701`**<br>• **Approval Number** = **`ZY1NBI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br><br>**The question.** The test case quotes "94 Voyager Fleet" for p.513. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.513: "94 Voyager Fleet"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/voyager_fleet/test_cases/test_cases.jsonl#L1>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-050540 → TD-TC-050540.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**Outdated page cited for the POS Entry Mode table (Table 005) (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.419** (printed 13-86): definition of Element 113 Variable Information (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=419>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.92**: Element 113 Variable Information, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=92>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050540** (BR94_TS10_TC2)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information contains a character outside its character type (AN) → declined"*<br>**Goal:** Variable Information contains a character outside its character type (AN)<br>**File:** `TD-TC-050540.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5567842164483256`**<br>• **Card Discretionary Block Data** = **`28012014306789386912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`505401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `1018`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **empty**, Data = **`AAAAAAAAAAAA…`** (982 characters) ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case cites p.246 for the POS Entry Mode table (Table 005). In ATL105 2026-4, PDF p.246 (printed 12-29) does not contain it; it is on PDF p.555 (printed Appendix I-6). ⚠️<br>• **Actual** = `request → Variable Information Data Segment → Variable Information (source_page), every step` = `null` ⚠️<br>• **Expected** = Change the cited page from 246 to 555. The data values are not affected.<br><br>**Corrected version.** Change the cited page from 246 to 555. The data values are not affected.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 435](<../../../../30_11_11_full_run/voyager_fleet/test_cases/test_cases.jsonl#L435>)) → `request -> Variable Information Data Segment -> Variable Information (source_page), every step`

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A4 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `0c47dc16`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A5 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `fe1046b8`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A6 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `a7772de9`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-050157/58/59: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-050071`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-050071 steps 1-2: Prompt Codes 0001/8001 use card type 001 'BUYPASS fleet' (App. E-2b, compendium p.274), a valid code, so the validator's 'not 020 Credit' reason is wrong; but App. E-2b also lists 060 'Voyager Fleet', so which card type a Voyager card must use needs BUYPASS/SME.<br><br>**Action:** card type for a Voyager Fleet card<br><br>**Recorded review:** `9e1af9b8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050071** (BR94_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050071.step1.purchase.json`, `TD-TC-050071.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-050071 steps 1-2: Prompt Codes 0001/8001 use card type 001 'BUYPASS fleet' (App. E-2b, compendium p.274), a valid code, so the validator's 'not 020 Credit' reason is wrong; but App. E-2b also lists 060 'Voyager Fleet', so which card type a Voyager card must use needs BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** card type for a Voyager Fleet card

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-050225`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-050225 (Txn Type C, card 001). The validator cites the credit list (10.1.2, p.81); for fleet cards ATL105 2026-3 PDF p.121 (10.6) only refers to the Petroleum Industry Processing Specifications, so ATL105 neither states nor denies the premise.<br><br>**Action:** premise stated in ATL105<br><br>**Recorded review:** `b495cdd6`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050225** (BR94_TS9_TC42)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Voyager Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-050225.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C001`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Voyager Fleet 'not supported'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-050225 (Txn Type C, card 001). The validator cites the credit list (10.1.2, p.81); for fleet cards ATL105 2026-3 PDF p.121 (10.6) only refers to the Petroleum Industry Processing Specifications, so ATL105 neither states nor denies the premise. ⚠️<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-050070`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C6 (30-11): opened TD-TC-050070 steps 1-2: Prompt Codes 0001/8001 use card type 001 'BUYPASS fleet' (App. E-2b, compendium p.274), a valid code, so 'not 020 Credit' is wrong; App. E-2b also lists 060 'Voyager Fleet', so the right card type for a Voyager card needs BUYPASS/SME.<br><br>**Action:** card type for a Voyager Fleet card<br><br>**Recorded review:** `60cebaf7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050070** (BR94_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-050070.step1.purchase.json`, `TD-TC-050070.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-050070 steps 1-2: Prompt Codes 0001/8001 use card type 001 'BUYPASS fleet' (App. E-2b, compendium p.274), a valid code, so 'not 020 Credit' is wrong; App. E-2b also lists 060 'Voyager Fleet', so the right card type for a Voyager card needs BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** card type for a Voyager Fleet card

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-050070`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-050070 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `9e8dde96`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050070** (BR94_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-050070.step1.purchase.json`, `TD-TC-050070.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `INFER, value null, acceptable 0/2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-050070 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-050157`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-050157 steps 1-2: COF purchase/reversal (Table 005 = 101, Table 032 08001C) send expiry 0729; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `ee7365a0`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050157** (BR94_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-050157.step1.purchase.json`, `TD-TC-050157.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0729` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-050157 steps 1-2: COF purchase/reversal (Table 005 = 101, Table 032 08001C) send expiry 0729; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-050212`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TD-TC-050212 step1 (EMV Auth Only with Segment 130) and step2 completion (no Segment 130, CDBD 2711); no rule opened decides whether the completion needs chip data (precedent S-xx).<br><br>**Action:** chip data on completion?<br><br>**Recorded review:** `50bb02cd`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050212** (BR94_TS9_TC29)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-050212.step1.auth-only.json`, `TD-TC-050212.step2.completion.json`, `TD-TC-050212.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-050212 step1 (EMV Auth Only with Segment 130) and step2 completion (no Segment 130, CDBD 2711); no rule opened decides whether the completion needs chip data (precedent S-xx). ⚠️<br><br>**Step 4: Action.** chip data on completion?

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-050212`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-050212 steps 1-3 (auth only, completion, totals with FL only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx).<br><br>**Action:** AO bucket rule after completion<br><br>**Recorded review:** `3637fdd6`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050212** (BR94_TS9_TC29)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-050212.step1.auth-only.json`, `TD-TC-050212.step2.completion.json`, `TD-TC-050212.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-050212 steps 1-3 (auth only, completion, totals with FL only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx). ⚠️<br><br>**Step 4: Action.** AO bucket rule after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-050451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-050451 steps 1-2: EMV Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx).<br><br>**Action:** sign of negative net totals<br><br>**Recorded review:** `6ac14e53`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050451** (BR94_TS17_TC4)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-050451.step1.return.json`, `TD-TC-050451.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `FL count 00001, amount 00000000 after Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-050451 steps 1-2: EMV Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx). ⚠️<br><br>**Step 4: Action.** sign of negative net totals

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-050072 → TD-TC-050072.step1.purchase.json, TD-TC-050072.step2.reversal.json<br>TC-050074 → TD-TC-050074.step1.purchase.json, TD-TC-050074.step2.timeout-reversal.json<br>TC-050087 → TD-TC-050087.step1.purchase.json, TD-TC-050087.step2.reversal.json<br>TC-050089 → TD-TC-050089.step1.purchase.json, TD-TC-050089.step2.timeout-reversal.json<br>TC-050102 → TD-TC-050102.step1.purchase.json, TD-TC-050102.step2.reversal.json<br>TC-050104 → TD-TC-050104.step1.purchase.json, TD-TC-050104.step2.timeout-reversal.json<br>TC-050116 → TD-TC-050116.step1.purchase.json, TD-TC-050116.step2.reversal.json<br>TC-050118 → TD-TC-050118.step1.purchase.json, TD-TC-050118.step2.timeout-reversal.json<br>TC-050130 → TD-TC-050130.step1.purchase.json, TD-TC-050130.step2.reversal.json<br>TC-050132 → TD-TC-050132.step1.purchase.json, TD-TC-050132.step2.timeout-reversal.json<br>TC-050144 → TD-TC-050144.step1.purchase.json, TD-TC-050144.step2.reversal.json<br>TC-050146 → TD-TC-050146.step1.purchase.json, TD-TC-050146.step2.timeout-reversal.json<br>TC-050158 → TD-TC-050158.step1.purchase.json, TD-TC-050158.step2.reversal.json<br>TC-050160 → TD-TC-050160.step1.purchase.json, TD-TC-050160.step2.timeout-reversal.json<br>TC-050172 → TD-TC-050172.step1.purchase.json, TD-TC-050172.step2.reversal.json<br>TC-050174 → TD-TC-050174.step1.purchase.json, TD-TC-050174.step2.timeout-reversal.json<br>TC-050201 → TD-TC-050201.step1.auth-only.json, TD-TC-050201.step2.completion.json<br>TC-050244 → TD-TC-050244.step1.auth-only.json, TD-TC-050244.step2.completion.json<br>TC-050278 → TD-TC-050278.step1.auth-only.json, TD-TC-050278.step2.completion.json<br>TC-050309 → TD-TC-050309.step1.auth-only.json, TD-TC-050309.step2.completion.json<br>TC-050340 → TD-TC-050340.step1.auth-only.json, TD-TC-050340.step2.completion.json<br>TC-050371 → TD-TC-050371.step1.auth-only.json, TD-TC-050371.step2.completion.json<br>TC-050402 → TD-TC-050402.step1.auth-only.json, TD-TC-050402.step2.completion.json<br>TC-050433 → TD-TC-050433.step1.auth-only.json, TD-TC-050433.step2.completion.json<br>TC-050555 → TD-TC-050555.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050072** (BR94_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-050072.step1.purchase.json`, `TD-TC-050072.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-050072.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-050555`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test case marked 'ready' although its Terminal Identifier is a placeholder.**<br><br>Worklist main C5 (30-11): opened TD-TC-050555.json and record: the test deliberately sends a 23-character Terminal Identifier (objective 'one byte over its documented maximum length'), so 'ready with placeholder' does not apply (precedent C-03).<br><br>**Conclusion:** n/a - deliberately malformed terminal<br><br>**Recorded review:** `d0286094`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050555** (BR94_TS18_TC4)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-050555.json`, status `ready`<br><br>**Step 1: What the TC carries.** `test case status / Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `ready; AAAAAAAAAAAAAAAAAAAAAAA` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-050555.json and record: the test deliberately sends a 23-character Terminal Identifier (objective 'one byte over its documented maximum length'), so 'ready with placeholder' does not apply (precedent C-03).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - deliberately malformed terminal

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-050554`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-050554.json and record: the objective is 'Required field Terminal Identifier sent empty', so there is no 'different terminal' (precedent C-07).<br><br>**Conclusion:** n/a - no 'different terminal'<br><br>**Recorded review:** `cb2d391b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/voyager_fleet/Voyager_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-050554** (BR94_TS9_TC1)<br>**Name:** *"BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Required field Terminal Identifier sent empty → declined"*<br>**Goal:** Required field Terminal Identifier sent empty<br>**File:** `TD-TC-050554.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `empty` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-050554.json and record: the objective is 'Required field Terminal Identifier sent empty', so there is no 'different terminal' (precedent C-07).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - no 'different terminal'

</td>
</tr>
</tbody>
</table>
