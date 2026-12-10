# Run Set 30-11-2026: Defect Sheet (Bank of America/Deluxe EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-980e0013ed`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `bank_of_america_deluxe_ebt:main:20261201-153121-fab6f5` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md>) · easy-read: [Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md>)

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

13-37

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

38-41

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (24 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-37

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

38-41

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `bank_of_america_deluxe_ebt@20261201-153121-fab6f5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-035323 → TD-TC-035323.step1.purchase.json, TD-TC-035323.step2.reversal.json<br>TC-035324 → TD-TC-035324.step1.purchase.json, TD-TC-035324.step2.reversal.json<br>TC-035325 → TD-TC-035325.step1.purchase.json, TD-TC-035325.step2.timeout-reversal.json<br>TC-035326 → TD-TC-035326.step1.purchase.json, TD-TC-035326.step2.timeout-reversal.json<br>TC-035331 → TD-TC-035331.step1.purchase.json, TD-TC-035331.step2.reversal.json<br>TC-035332 → TD-TC-035332.step1.purchase.json, TD-TC-035332.step2.timeout-reversal.json<br>TC-035333 → TD-TC-035333.step1.purchase.json, TD-TC-035333.step2.timeout-reversal.json, TD-TC-035333.step3.timeout-reversal.json<br>TC-035334 → TD-TC-035334.step1.purchase.json, TD-TC-035334.step2.timeout-reversal.json<br>TC-035335 → TD-TC-035335.step1.purchase.json, TD-TC-035335.step2.timeout-reversal.json<br>TC-035336 → TD-TC-035336.step1.purchase.json, TD-TC-035336.step2.timeout-reversal.json<br>TC-035337 → TD-TC-035337.step1.purchase.json, TD-TC-035337.step2.timeout-reversal.json, TD-TC-035337.step3.timeout-reversal.json, TD-TC-035337.step4.timeout-reversal.json<br>TC-035338 → TD-TC-035338.step1.purchase.json, TD-TC-035338.step2.reversal.json, TD-TC-035338.step3.totals.json<br>TC-035356 → TD-TC-035356.step1.purchase.json, TD-TC-035356.step2.reversal.json<br>TC-035357 → TD-TC-035357.step1.purchase.json, TD-TC-035357.step2.reversal.json<br>TC-035358 → TD-TC-035358.step1.purchase.json, TD-TC-035358.step2.timeout-reversal.json<br>TC-035359 → TD-TC-035359.step1.purchase.json, TD-TC-035359.step2.timeout-reversal.json<br>TC-035364 → TD-TC-035364.step1.purchase.json, TD-TC-035364.step2.reversal.json<br>TC-035365 → TD-TC-035365.step1.purchase.json, TD-TC-035365.step2.timeout-reversal.json<br>TC-035366 → TD-TC-035366.step1.purchase.json, TD-TC-035366.step2.timeout-reversal.json, TD-TC-035366.step3.timeout-reversal.json<br>TC-035367 → TD-TC-035367.step1.purchase.json, TD-TC-035367.step2.timeout-reversal.json<br>TC-035368 → TD-TC-035368.step1.purchase.json, TD-TC-035368.step2.timeout-reversal.json<br>TC-035369 → TD-TC-035369.step1.purchase.json, TD-TC-035369.step2.timeout-reversal.json<br>TC-035370 → TD-TC-035370.step1.purchase.json, TD-TC-035370.step2.timeout-reversal.json, TD-TC-035370.step3.timeout-reversal.json, TD-TC-035370.step4.timeout-reversal.json<br>TC-035371 → TD-TC-035371.step1.purchase.json, TD-TC-035371.step2.reversal.json, TD-TC-035371.step3.totals.json<br>TC-035389 → TD-TC-035389.step1.purchase.json, TD-TC-035389.step2.reversal.json<br>TC-035390 → TD-TC-035390.step1.purchase.json, TD-TC-035390.step2.reversal.json<br>TC-035391 → TD-TC-035391.step1.purchase.json, TD-TC-035391.step2.timeout-reversal.json<br>TC-035392 → TD-TC-035392.step1.purchase.json, TD-TC-035392.step2.timeout-reversal.json<br>TC-035396 → TD-TC-035396.step1.purchase.json, TD-TC-035396.step2.reversal.json<br>TC-035397 → TD-TC-035397.step1.purchase.json, TD-TC-035397.step2.timeout-reversal.json<br>TC-035398 → TD-TC-035398.step1.purchase.json, TD-TC-035398.step2.timeout-reversal.json, TD-TC-035398.step3.timeout-reversal.json<br>TC-035399 → TD-TC-035399.step1.purchase.json, TD-TC-035399.step2.timeout-reversal.json<br>TC-035400 → TD-TC-035400.step1.purchase.json, TD-TC-035400.step2.timeout-reversal.json<br>TC-035401 → TD-TC-035401.step1.purchase.json, TD-TC-035401.step2.timeout-reversal.json<br>TC-035402 → TD-TC-035402.step1.purchase.json, TD-TC-035402.step2.timeout-reversal.json, TD-TC-035402.step3.timeout-reversal.json, TD-TC-035402.step4.timeout-reversal.json<br>TC-035403 → TD-TC-035403.step1.purchase.json, TD-TC-035403.step2.reversal.json, TD-TC-035403.step3.totals.json<br>TC-035480 → TD-TC-035480.step1.return.json, TD-TC-035480.step2.void-return.json<br>TC-035481 → TD-TC-035481.step1.return.json, TD-TC-035481.step2.void-return.json<br>TC-035482 → TD-TC-035482.step1.return.json, TD-TC-035482.step2.void-return.json<br>TC-035483 → TD-TC-035483.step1.return.json, TD-TC-035483.step2.void-return.json, TD-TC-035483.step3.void-return.json<br>TC-035484 → TD-TC-035484.step1.return.json, TD-TC-035484.step2.void-return.json, TD-TC-035484.step3.totals.json<br>TC-035488 → TD-TC-035488.step1.return.json, TD-TC-035488.step2.void-return.json<br>TC-035489 → TD-TC-035489.step1.return.json, TD-TC-035489.step2.void-return.json<br>TC-035490 → TD-TC-035490.step1.return.json, TD-TC-035490.step2.void-return.json<br>TC-035491 → TD-TC-035491.step1.return.json, TD-TC-035491.step2.void-return.json, TD-TC-035491.step3.void-return.json<br>TC-035492 → TD-TC-035492.step1.return.json, TD-TC-035492.step2.void-return.json, TD-TC-035492.step3.totals.json<br>TC-035496 → TD-TC-035496.step1.return.json, TD-TC-035496.step2.void-return.json<br>TC-035497 → TD-TC-035497.step1.return.json, TD-TC-035497.step2.void-return.json<br>TC-035498 → TD-TC-035498.step1.return.json, TD-TC-035498.step2.void-return.json<br>TC-035499 → TD-TC-035499.step1.return.json, TD-TC-035499.step2.void-return.json, TD-TC-035499.step3.void-return.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035555 → TD-TC-035555.step1.purchase.json, TD-TC-035555.step2.reversal.json, TD-TC-035555.step3.reversal.json<br>TC-035557 → TD-TC-035557.step1.purchase.json, TD-TC-035557.step2.reversal.json, TD-TC-035557.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-035323.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2809)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035323** (BR58_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035323.step1.purchase.json`, `TD-TC-035323.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035323.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560910391128189`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Encrypted PIN Block Data** = **`2801BBB04EE0D2F865FE550755F94021D4E7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`353231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-035323.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560910391128189`**<br>• **Card Discretionary Block Data** = **`0928`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`DDALFL`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-035323.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0928` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2809)<br><br>**Check by hand:** step 2, [TD-TC-035323.step2.reversal.json line 15](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-035449 → TD-TC-035449.step1.return.json, TD-TC-035449.step2.void-return.json, TD-TC-035449.step3.totals.json<br>TC-035458 → TD-TC-035458.step1.return.json, TD-TC-035458.step2.void-return.json, TD-TC-035458.step3.totals.json<br>TC-035468 → TD-TC-035468.step1.return.json, TD-TC-035468.step2.void-return.json, TD-TC-035468.step3.totals.json<br>TC-035476 → TD-TC-035476.step1.return.json, TD-TC-035476.step2.void-return.json, TD-TC-035476.step3.totals.json<br>TC-035484 → TD-TC-035484.step1.return.json, TD-TC-035484.step2.void-return.json, TD-TC-035484.step3.totals.json<br>TC-035492 → TD-TC-035492.step1.return.json, TD-TC-035492.step2.void-return.json, TD-TC-035492.step3.totals.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035508 → TD-TC-035508.step1.return.json, TD-TC-035508.step2.void-return.json, TD-TC-035508.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** EF bucket netting to 0 is not sent (or count/amount consistent with the flow)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035449** (BR58_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-035449.step1.return.json`, `TD-TC-035449.step2.void-return.json`, `TD-TC-035449.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035449.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5565060648201655`**<br>• **Card Discretionary Block Data** = **`31032010811816140010`**<br>• **Encrypted PIN Block Data** = **`A1C9D6F67A0D83724D7589DADBF39F316DE7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`354491`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035449.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5565060648201655`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`354491`**<br>• **Approval Number** = **`Z0RCXJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-035449.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`6JI9MNHO`**<br>• **Software Version** = **`66W1PDM8`**<br>• **Firmware Version** = **`QOM2JO7A`**<br>• **Sequence Number** = **`354492`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** EF bucket netting to 0 is not sent (or count/amount consistent with the flow)<br><br>**Check by hand:** step 3, [TD-TC-035449.step3.totals.json line 5](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-035179 → TD-TC-035179.step1.purchase.json, TD-TC-035179.step2.reversal.json<br>TC-035180 → TD-TC-035180.step1.purchase.json, TD-TC-035180.step2.timeout-reversal.json<br>TC-035181 → TD-TC-035181.step1.purchase.json, TD-TC-035181.step2.timeout-reversal.json<br>TC-035188 → TD-TC-035188.step1.purchase.json, TD-TC-035188.step2.timeout-reversal.json, TD-TC-035188.step3.timeout-reversal.json<br>TC-035189 → TD-TC-035189.step1.purchase.json, TD-TC-035189.step2.timeout-reversal.json<br>TC-035215 → TD-TC-035215.step1.purchase.json, TD-TC-035215.step2.reversal.json<br>TC-035216 → TD-TC-035216.step1.purchase.json, TD-TC-035216.step2.reversal.json<br>TC-035217 → TD-TC-035217.step1.purchase.json, TD-TC-035217.step2.timeout-reversal.json<br>TC-035218 → TD-TC-035218.step1.purchase.json, TD-TC-035218.step2.timeout-reversal.json<br>TC-035226 → TD-TC-035226.step1.purchase.json, TD-TC-035226.step2.timeout-reversal.json, TD-TC-035226.step3.timeout-reversal.json<br>TC-035227 → TD-TC-035227.step1.purchase.json, TD-TC-035227.step2.timeout-reversal.json<br>TC-035251 → TD-TC-035251.step1.purchase.json, TD-TC-035251.step2.reversal.json<br>TC-035252 → TD-TC-035252.step1.purchase.json, TD-TC-035252.step2.reversal.json<br>TC-035253 → TD-TC-035253.step1.purchase.json, TD-TC-035253.step2.timeout-reversal.json<br>TC-035254 → TD-TC-035254.step1.purchase.json, TD-TC-035254.step2.timeout-reversal.json<br>TC-035261 → TD-TC-035261.step1.purchase.json, TD-TC-035261.step2.timeout-reversal.json, TD-TC-035261.step3.timeout-reversal.json<br>TC-035262 → TD-TC-035262.step1.purchase.json, TD-TC-035262.step2.timeout-reversal.json<br>TC-035276 → TD-TC-035276.json<br>TC-035290 → TD-TC-035290.step1.purchase.json, TD-TC-035290.step2.reversal.json<br>TC-035291 → TD-TC-035291.step1.purchase.json, TD-TC-035291.step2.reversal.json<br>TC-035292 → TD-TC-035292.step1.purchase.json, TD-TC-035292.step2.timeout-reversal.json<br>TC-035293 → TD-TC-035293.step1.purchase.json, TD-TC-035293.step2.timeout-reversal.json<br>TC-035300 → TD-TC-035300.step1.purchase.json, TD-TC-035300.step2.timeout-reversal.json, TD-TC-035300.step3.timeout-reversal.json<br>TC-035301 → TD-TC-035301.step1.purchase.json, TD-TC-035301.step2.timeout-reversal.json<br>TC-035323 → TD-TC-035323.step1.purchase.json, TD-TC-035323.step2.reversal.json<br>TC-035324 → TD-TC-035324.step1.purchase.json, TD-TC-035324.step2.reversal.json<br>TC-035325 → TD-TC-035325.step1.purchase.json, TD-TC-035325.step2.timeout-reversal.json<br>TC-035326 → TD-TC-035326.step1.purchase.json, TD-TC-035326.step2.timeout-reversal.json<br>TC-035333 → TD-TC-035333.step1.purchase.json, TD-TC-035333.step2.timeout-reversal.json, TD-TC-035333.step3.timeout-reversal.json<br>TC-035334 → TD-TC-035334.step1.purchase.json, TD-TC-035334.step2.timeout-reversal.json<br>TC-035356 → TD-TC-035356.step1.purchase.json, TD-TC-035356.step2.reversal.json<br>TC-035357 → TD-TC-035357.step1.purchase.json, TD-TC-035357.step2.reversal.json<br>TC-035358 → TD-TC-035358.step1.purchase.json, TD-TC-035358.step2.timeout-reversal.json<br>TC-035359 → TD-TC-035359.step1.purchase.json, TD-TC-035359.step2.timeout-reversal.json<br>TC-035366 → TD-TC-035366.step1.purchase.json, TD-TC-035366.step2.timeout-reversal.json, TD-TC-035366.step3.timeout-reversal.json<br>TC-035367 → TD-TC-035367.step1.purchase.json, TD-TC-035367.step2.timeout-reversal.json<br>TC-035389 → TD-TC-035389.step1.purchase.json, TD-TC-035389.step2.reversal.json<br>TC-035390 → TD-TC-035390.step1.purchase.json, TD-TC-035390.step2.reversal.json<br>TC-035391 → TD-TC-035391.step1.purchase.json, TD-TC-035391.step2.timeout-reversal.json<br>TC-035392 → TD-TC-035392.step1.purchase.json, TD-TC-035392.step2.timeout-reversal.json<br>TC-035398 → TD-TC-035398.step1.purchase.json, TD-TC-035398.step2.timeout-reversal.json, TD-TC-035398.step3.timeout-reversal.json<br>TC-035399 → TD-TC-035399.step1.purchase.json, TD-TC-035399.step2.timeout-reversal.json<br>TC-035422 → TD-TC-035422.step1.purchase.json, TD-TC-035422.step2.reversal.json<br>TC-035423 → TD-TC-035423.step1.purchase.json, TD-TC-035423.step2.reversal.json<br>TC-035424 → TD-TC-035424.step1.purchase.json, TD-TC-035424.step2.timeout-reversal.json<br>TC-035425 → TD-TC-035425.step1.purchase.json, TD-TC-035425.step2.timeout-reversal.json<br>TC-035432 → TD-TC-035432.step1.purchase.json, TD-TC-035432.step2.timeout-reversal.json, TD-TC-035432.step3.timeout-reversal.json<br>TC-035433 → TD-TC-035433.step1.purchase.json, TD-TC-035433.step2.timeout-reversal.json<br>TC-035445 → TD-TC-035445.step1.return.json, TD-TC-035445.step2.void-return.json<br>TC-035446 → TD-TC-035446.step1.return.json, TD-TC-035446.step2.void-return.json<br>TC-035448 → TD-TC-035448.step1.return.json, TD-TC-035448.step2.void-return.json, TD-TC-035448.step3.void-return.json<br>TC-035454 → TD-TC-035454.step1.return.json, TD-TC-035454.step2.void-return.json<br>TC-035455 → TD-TC-035455.step1.return.json, TD-TC-035455.step2.void-return.json<br>TC-035457 → TD-TC-035457.step1.return.json, TD-TC-035457.step2.void-return.json, TD-TC-035457.step3.void-return.json<br>TC-035464 → TD-TC-035464.step1.return.json, TD-TC-035464.step2.void-return.json<br>TC-035465 → TD-TC-035465.step1.return.json, TD-TC-035465.step2.void-return.json<br>TC-035467 → TD-TC-035467.step1.return.json, TD-TC-035467.step2.void-return.json, TD-TC-035467.step3.void-return.json<br>TC-035472 → TD-TC-035472.step1.return.json, TD-TC-035472.step2.void-return.json<br>TC-035473 → TD-TC-035473.step1.return.json, TD-TC-035473.step2.void-return.json<br>TC-035475 → TD-TC-035475.step1.return.json, TD-TC-035475.step2.void-return.json, TD-TC-035475.step3.void-return.json<br>TC-035480 → TD-TC-035480.step1.return.json, TD-TC-035480.step2.void-return.json<br>TC-035481 → TD-TC-035481.step1.return.json, TD-TC-035481.step2.void-return.json<br>TC-035483 → TD-TC-035483.step1.return.json, TD-TC-035483.step2.void-return.json, TD-TC-035483.step3.void-return.json<br>TC-035488 → TD-TC-035488.step1.return.json, TD-TC-035488.step2.void-return.json<br>TC-035489 → TD-TC-035489.step1.return.json, TD-TC-035489.step2.void-return.json<br>TC-035491 → TD-TC-035491.step1.return.json, TD-TC-035491.step2.void-return.json, TD-TC-035491.step3.void-return.json<br>TC-035496 → TD-TC-035496.step1.return.json, TD-TC-035496.step2.void-return.json<br>TC-035497 → TD-TC-035497.step1.return.json, TD-TC-035497.step2.void-return.json<br>TC-035499 → TD-TC-035499.step1.return.json, TD-TC-035499.step2.void-return.json, TD-TC-035499.step3.void-return.json<br>TC-035504 → TD-TC-035504.step1.return.json, TD-TC-035504.step2.void-return.json<br>TC-035505 → TD-TC-035505.step1.return.json, TD-TC-035505.step2.void-return.json<br>TC-035507 → TD-TC-035507.step1.return.json, TD-TC-035507.step2.void-return.json, TD-TC-035507.step3.void-return.json<br>TC-035545 → TD-TC-035545.step1.purchase.json, TD-TC-035545.step2.reversal.json, TD-TC-035545.step3.reversal.json<br>TC-035548 → TD-TC-035548.step1.purchase.json, TD-TC-035548.step2.reversal.json, TD-TC-035548.step3.reversal.json<br>TC-035551 → TD-TC-035551.step1.purchase.json, TD-TC-035551.step2.reversal.json, TD-TC-035551.step3.reversal.json<br>TC-035553 → TD-TC-035553.step1.purchase.json, TD-TC-035553.step2.reversal.json, TD-TC-035553.step3.reversal.json<br>TC-035555 → TD-TC-035555.step1.purchase.json, TD-TC-035555.step2.reversal.json, TD-TC-035555.step3.reversal.json<br>TC-035557 → TD-TC-035557.step1.purchase.json, TD-TC-035557.step2.reversal.json, TD-TC-035557.step3.reversal.json<br>TC-035559 → TD-TC-035559.step1.purchase.json, TD-TC-035559.step2.reversal.json, TD-TC-035559.step3.reversal.json<br>TC-035574 → TD-TC-035574.json<br>TC-035575 → TD-TC-035575.json<br>TC-035576 → TD-TC-035576.json<br>TC-035577 → TD-TC-035577.json<br>TC-035578 → TD-TC-035578.json<br>TC-035579 → TD-TC-035579.json<br>TC-035580 → TD-TC-035580.json<br>TC-035585 → TD-TC-035585.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035178.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035179** (BR58_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035179.step1.purchase.json`, `TD-TC-035179.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035179.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5565138170626257`**<br>• **Card Discretionary Block Data** = **`30102011955431444610`**<br>• **Encrypted PIN Block Data** = **`4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351791`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035179.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565138170626257`**<br>• **Card Discretionary Block Data** = **`3010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351791`**<br>• **Approval Number** = **`JFA8CF`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-035179.step1.purchase.json line 10](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-035389 → TD-TC-035389.step1.purchase.json, TD-TC-035389.step2.reversal.json<br>TC-035390 → TD-TC-035390.step1.purchase.json, TD-TC-035390.step2.reversal.json<br>TC-035391 → TD-TC-035391.step1.purchase.json, TD-TC-035391.step2.timeout-reversal.json<br>TC-035392 → TD-TC-035392.step1.purchase.json, TD-TC-035392.step2.timeout-reversal.json<br>TC-035398 → TD-TC-035398.step1.purchase.json, TD-TC-035398.step2.timeout-reversal.json, TD-TC-035398.step3.timeout-reversal.json<br>TC-035399 → TD-TC-035399.step1.purchase.json, TD-TC-035399.step2.timeout-reversal.json<br>TC-035496 → TD-TC-035496.step1.return.json, TD-TC-035496.step2.void-return.json<br>TC-035497 → TD-TC-035497.step1.return.json, TD-TC-035497.step2.void-return.json<br>TC-035499 → TD-TC-035499.step1.return.json, TD-TC-035499.step2.void-return.json, TD-TC-035499.step3.void-return.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035389** (BR58_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035389.step1.purchase.json`, `TD-TC-035389.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035389.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560990705976192`**<br>• **Card Discretionary Block Data** = **`0632`**<br>• **Encrypted PIN Block Data** = **`0466F3CB2115A099D25A69710FF59BF98F64`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`353891`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-035389.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560990705976192`**<br>• **Card Discretionary Block Data** = **`0632`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`WOWX54`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-035389.step1.purchase.json line 27](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-035167 → TD-TC-035167.json<br>TC-035168 → TD-TC-035168.json<br>TC-035169 → TD-TC-035169.json<br>TC-035170 → TD-TC-035170.json<br>TC-035171 → TD-TC-035171.json<br>TC-035172 → TD-TC-035172.json<br>TC-035173 → TD-TC-035173.json<br>TC-035174 → TD-TC-035174.json<br>TC-035175 → TD-TC-035175.json<br>TC-035176 → TD-TC-035176.json<br>TC-035177 → TD-TC-035177.json<br>TC-035182 → TD-TC-035182.json<br>TC-035183 → TD-TC-035183.json<br>TC-035184 → TD-TC-035184.json<br>TC-035185 → TD-TC-035185.json<br>TC-035186 → TD-TC-035186.step1.purchase.json, TD-TC-035186.step2.reversal.json<br>TC-035187 → TD-TC-035187.step1.purchase.json, TD-TC-035187.step2.timeout-reversal.json<br>TC-035190 → TD-TC-035190.step1.purchase.json, TD-TC-035190.step2.timeout-reversal.json<br>TC-035191 → TD-TC-035191.step1.purchase.json, TD-TC-035191.step2.timeout-reversal.json<br>TC-035192 → TD-TC-035192.step1.purchase.json, TD-TC-035192.step2.timeout-reversal.json, TD-TC-035192.step3.timeout-reversal.json, TD-TC-035192.step4.timeout-reversal.json<br>TC-035193 → TD-TC-035193.step1.purchase.json, TD-TC-035193.step2.reversal.json, TD-TC-035193.step3.totals.json<br>TC-035194 → TD-TC-035194.step1.purchase.json, TD-TC-035194.step2.totals.json<br>TC-035195 → TD-TC-035195.json<br>TC-035196 → TD-TC-035196.json<br>TC-035197 → TD-TC-035197.json<br>TC-035198 → TD-TC-035198.json<br>TC-035199 → TD-TC-035199.json<br>TC-035200 → TD-TC-035200.json<br>TC-035202 → TD-TC-035202.json<br>TC-035203 → TD-TC-035203.json<br>TC-035204 → TD-TC-035204.json<br>TC-035205 → TD-TC-035205.json<br>TC-035206 → TD-TC-035206.json<br>TC-035207 → TD-TC-035207.json<br>TC-035208 → TD-TC-035208.json<br>TC-035209 → TD-TC-035209.json<br>TC-035210 → TD-TC-035210.json<br>TC-035211 → TD-TC-035211.json<br>TC-035212 → TD-TC-035212.json<br>TC-035213 → TD-TC-035213.json<br>TC-035214 → TD-TC-035214.json<br>TC-035219 → TD-TC-035219.json<br>TC-035220 → TD-TC-035220.json<br>TC-035221 → TD-TC-035221.json<br>TC-035222 → TD-TC-035222.json<br>TC-035223 → TD-TC-035223.json<br>TC-035224 → TD-TC-035224.step1.purchase.json, TD-TC-035224.step2.reversal.json<br>TC-035225 → TD-TC-035225.step1.purchase.json, TD-TC-035225.step2.timeout-reversal.json<br>TC-035228 → TD-TC-035228.step1.purchase.json, TD-TC-035228.step2.timeout-reversal.json<br>TC-035229 → TD-TC-035229.step1.purchase.json, TD-TC-035229.step2.timeout-reversal.json<br>TC-035230 → TD-TC-035230.step1.purchase.json, TD-TC-035230.step2.timeout-reversal.json, TD-TC-035230.step3.timeout-reversal.json, TD-TC-035230.step4.timeout-reversal.json<br>TC-035231 → TD-TC-035231.step1.purchase.json, TD-TC-035231.step2.reversal.json, TD-TC-035231.step3.totals.json<br>TC-035232 → TD-TC-035232.step1.purchase.json, TD-TC-035232.step2.totals.json<br>TC-035233 → TD-TC-035233.json<br>TC-035234 → TD-TC-035234.json<br>TC-035235 → TD-TC-035235.json<br>TC-035236 → TD-TC-035236.json<br>TC-035238 → TD-TC-035238.json<br>TC-035239 → TD-TC-035239.step1.purchase.json, TD-TC-035239.step2.reversal.json<br>TC-035240 → TD-TC-035240.json<br>TC-035242 → TD-TC-035242.json<br>TC-035243 → TD-TC-035243.json<br>TC-035244 → TD-TC-035244.json<br>TC-035245 → TD-TC-035245.json<br>TC-035247 → TD-TC-035247.json<br>TC-035248 → TD-TC-035248.json<br>TC-035249 → TD-TC-035249.json<br>TC-035250 → TD-TC-035250.json<br>TC-035255 → TD-TC-035255.json<br>TC-035257 → TD-TC-035257.json<br>TC-035258 → TD-TC-035258.json<br>TC-035259 → TD-TC-035259.step1.purchase.json, TD-TC-035259.step2.reversal.json<br>TC-035260 → TD-TC-035260.step1.purchase.json, TD-TC-035260.step2.timeout-reversal.json<br>TC-035263 → TD-TC-035263.step1.purchase.json, TD-TC-035263.step2.timeout-reversal.json<br>TC-035264 → TD-TC-035264.step1.purchase.json, TD-TC-035264.step2.timeout-reversal.json<br>TC-035265 → TD-TC-035265.step1.purchase.json, TD-TC-035265.step2.timeout-reversal.json, TD-TC-035265.step3.timeout-reversal.json, TD-TC-035265.step4.timeout-reversal.json<br>TC-035266 → TD-TC-035266.step1.purchase.json, TD-TC-035266.step2.reversal.json, TD-TC-035266.step3.totals.json<br>TC-035267 → TD-TC-035267.step1.purchase.json, TD-TC-035267.step2.totals.json<br>TC-035269 → TD-TC-035269.json<br>TC-035270 → TD-TC-035270.json<br>TC-035273 → TD-TC-035273.json<br>TC-035274 → TD-TC-035274.json<br>TC-035275 → TD-TC-035275.json<br>TC-035277 → TD-TC-035277.json<br>TC-035278 → TD-TC-035278.json<br>TC-035279 → TD-TC-035279.json<br>TC-035281 → TD-TC-035281.json<br>TC-035282 → TD-TC-035282.json<br>TC-035283 → TD-TC-035283.json<br>TC-035284 → TD-TC-035284.json<br>TC-035286 → TD-TC-035286.json<br>TC-035287 → TD-TC-035287.json<br>TC-035288 → TD-TC-035288.json<br>TC-035289 → TD-TC-035289.json<br>TC-035294 → TD-TC-035294.json<br>TC-035296 → TD-TC-035296.json<br>TC-035297 → TD-TC-035297.json<br>TC-035298 → TD-TC-035298.step1.purchase.json, TD-TC-035298.step2.reversal.json<br>TC-035299 → TD-TC-035299.step1.purchase.json, TD-TC-035299.step2.timeout-reversal.json<br>TC-035302 → TD-TC-035302.step1.purchase.json, TD-TC-035302.step2.timeout-reversal.json<br>TC-035303 → TD-TC-035303.step1.purchase.json, TD-TC-035303.step2.timeout-reversal.json<br>TC-035304 → TD-TC-035304.step1.purchase.json, TD-TC-035304.step2.timeout-reversal.json, TD-TC-035304.step3.timeout-reversal.json, TD-TC-035304.step4.timeout-reversal.json<br>TC-035305 → TD-TC-035305.step1.purchase.json, TD-TC-035305.step2.reversal.json, TD-TC-035305.step3.totals.json<br>TC-035306 → TD-TC-035306.step1.purchase.json, TD-TC-035306.step2.totals.json<br>TC-035308 → TD-TC-035308.json<br>TC-035309 → TD-TC-035309.json<br>TC-035312 → TD-TC-035312.json<br>TC-035314 → TD-TC-035314.json<br>TC-035315 → TD-TC-035315.json<br>TC-035316 → TD-TC-035316.json<br>TC-035317 → TD-TC-035317.json<br>TC-035319 → TD-TC-035319.json<br>TC-035320 → TD-TC-035320.json<br>TC-035321 → TD-TC-035321.json<br>TC-035322 → TD-TC-035322.json<br>TC-035327 → TD-TC-035327.json<br>TC-035329 → TD-TC-035329.json<br>TC-035330 → TD-TC-035330.json<br>TC-035331 → TD-TC-035331.step1.purchase.json, TD-TC-035331.step2.reversal.json<br>TC-035332 → TD-TC-035332.step1.purchase.json, TD-TC-035332.step2.timeout-reversal.json<br>TC-035335 → TD-TC-035335.step1.purchase.json, TD-TC-035335.step2.timeout-reversal.json<br>TC-035336 → TD-TC-035336.step1.purchase.json, TD-TC-035336.step2.timeout-reversal.json<br>TC-035337 → TD-TC-035337.step1.purchase.json, TD-TC-035337.step2.timeout-reversal.json, TD-TC-035337.step3.timeout-reversal.json, TD-TC-035337.step4.timeout-reversal.json<br>TC-035338 → TD-TC-035338.step1.purchase.json, TD-TC-035338.step2.reversal.json, TD-TC-035338.step3.totals.json<br>TC-035339 → TD-TC-035339.step1.purchase.json, TD-TC-035339.step2.totals.json<br>TC-035341 → TD-TC-035341.json<br>TC-035342 → TD-TC-035342.json<br>TC-035345 → TD-TC-035345.json<br>TC-035347 → TD-TC-035347.json<br>TC-035348 → TD-TC-035348.json<br>TC-035349 → TD-TC-035349.json<br>TC-035350 → TD-TC-035350.json<br>TC-035352 → TD-TC-035352.json<br>TC-035353 → TD-TC-035353.json<br>TC-035354 → TD-TC-035354.json<br>TC-035355 → TD-TC-035355.json<br>TC-035360 → TD-TC-035360.json<br>TC-035362 → TD-TC-035362.json<br>TC-035363 → TD-TC-035363.json<br>TC-035364 → TD-TC-035364.step1.purchase.json, TD-TC-035364.step2.reversal.json<br>TC-035365 → TD-TC-035365.step1.purchase.json, TD-TC-035365.step2.timeout-reversal.json<br>TC-035368 → TD-TC-035368.step1.purchase.json, TD-TC-035368.step2.timeout-reversal.json<br>TC-035369 → TD-TC-035369.step1.purchase.json, TD-TC-035369.step2.timeout-reversal.json<br>TC-035370 → TD-TC-035370.step1.purchase.json, TD-TC-035370.step2.timeout-reversal.json, TD-TC-035370.step3.timeout-reversal.json, TD-TC-035370.step4.timeout-reversal.json<br>TC-035371 → TD-TC-035371.step1.purchase.json, TD-TC-035371.step2.reversal.json, TD-TC-035371.step3.totals.json<br>TC-035372 → TD-TC-035372.step1.purchase.json, TD-TC-035372.step2.totals.json<br>TC-035374 → TD-TC-035374.json<br>TC-035375 → TD-TC-035375.json<br>TC-035378 → TD-TC-035378.json<br>TC-035380 → TD-TC-035380.json<br>TC-035381 → TD-TC-035381.json<br>TC-035382 → TD-TC-035382.json<br>TC-035383 → TD-TC-035383.json<br>TC-035385 → TD-TC-035385.json<br>TC-035386 → TD-TC-035386.json<br>TC-035387 → TD-TC-035387.json<br>TC-035388 → TD-TC-035388.json<br>TC-035393 → TD-TC-035393.json<br>TC-035394 → TD-TC-035394.json<br>TC-035395 → TD-TC-035395.json<br>TC-035396 → TD-TC-035396.step1.purchase.json, TD-TC-035396.step2.reversal.json<br>TC-035397 → TD-TC-035397.step1.purchase.json, TD-TC-035397.step2.timeout-reversal.json<br>TC-035400 → TD-TC-035400.step1.purchase.json, TD-TC-035400.step2.timeout-reversal.json<br>TC-035401 → TD-TC-035401.step1.purchase.json, TD-TC-035401.step2.timeout-reversal.json<br>TC-035402 → TD-TC-035402.step1.purchase.json, TD-TC-035402.step2.timeout-reversal.json, TD-TC-035402.step3.timeout-reversal.json, TD-TC-035402.step4.timeout-reversal.json<br>TC-035403 → TD-TC-035403.step1.purchase.json, TD-TC-035403.step2.reversal.json, TD-TC-035403.step3.totals.json<br>TC-035404 → TD-TC-035404.step1.purchase.json, TD-TC-035404.step2.totals.json<br>TC-035405 → TD-TC-035405.json<br>TC-035406 → TD-TC-035406.json<br>TC-035410 → TD-TC-035410.json<br>TC-035411 → TD-TC-035411.json<br>TC-035413 → TD-TC-035413.json<br>TC-035414 → TD-TC-035414.json<br>TC-035415 → TD-TC-035415.json<br>TC-035416 → TD-TC-035416.json<br>TC-035418 → TD-TC-035418.json<br>TC-035419 → TD-TC-035419.json<br>TC-035420 → TD-TC-035420.json<br>TC-035421 → TD-TC-035421.json<br>TC-035426 → TD-TC-035426.json<br>TC-035428 → TD-TC-035428.json<br>TC-035429 → TD-TC-035429.json<br>TC-035430 → TD-TC-035430.step1.purchase.json, TD-TC-035430.step2.reversal.json<br>TC-035431 → TD-TC-035431.step1.purchase.json, TD-TC-035431.step2.timeout-reversal.json<br>TC-035434 → TD-TC-035434.step1.purchase.json, TD-TC-035434.step2.timeout-reversal.json<br>TC-035435 → TD-TC-035435.step1.purchase.json, TD-TC-035435.step2.timeout-reversal.json<br>TC-035436 → TD-TC-035436.step1.purchase.json, TD-TC-035436.step2.timeout-reversal.json, TD-TC-035436.step3.timeout-reversal.json, TD-TC-035436.step4.timeout-reversal.json<br>TC-035437 → TD-TC-035437.step1.purchase.json, TD-TC-035437.step2.reversal.json, TD-TC-035437.step3.totals.json<br>TC-035438 → TD-TC-035438.step1.purchase.json, TD-TC-035438.step2.totals.json<br>TC-035440 → TD-TC-035440.json<br>TC-035441 → TD-TC-035441.json<br>TC-035444 → TD-TC-035444.json<br>TC-035447 → TD-TC-035447.step1.return.json, TD-TC-035447.step2.void-return.json<br>TC-035449 → TD-TC-035449.step1.return.json, TD-TC-035449.step2.void-return.json, TD-TC-035449.step3.totals.json<br>TC-035450 → TD-TC-035450.step1.return.json, TD-TC-035450.step2.totals.json<br>TC-035451 → TD-TC-035451.json<br>TC-035453 → TD-TC-035453.json<br>TC-035456 → TD-TC-035456.step1.return.json, TD-TC-035456.step2.void-return.json<br>TC-035458 → TD-TC-035458.step1.return.json, TD-TC-035458.step2.void-return.json, TD-TC-035458.step3.totals.json<br>TC-035459 → TD-TC-035459.step1.return.json, TD-TC-035459.step2.totals.json<br>TC-035460 → TD-TC-035460.json<br>TC-035462 → TD-TC-035462.step1.return.json, TD-TC-035462.step2.void-return.json<br>TC-035463 → TD-TC-035463.json<br>TC-035466 → TD-TC-035466.step1.return.json, TD-TC-035466.step2.void-return.json<br>TC-035468 → TD-TC-035468.step1.return.json, TD-TC-035468.step2.void-return.json, TD-TC-035468.step3.totals.json<br>TC-035469 → TD-TC-035469.step1.return.json, TD-TC-035469.step2.totals.json<br>TC-035471 → TD-TC-035471.json<br>TC-035474 → TD-TC-035474.step1.return.json, TD-TC-035474.step2.void-return.json<br>TC-035476 → TD-TC-035476.step1.return.json, TD-TC-035476.step2.void-return.json, TD-TC-035476.step3.totals.json<br>TC-035477 → TD-TC-035477.step1.return.json, TD-TC-035477.step2.totals.json<br>TC-035479 → TD-TC-035479.json<br>TC-035482 → TD-TC-035482.step1.return.json, TD-TC-035482.step2.void-return.json<br>TC-035484 → TD-TC-035484.step1.return.json, TD-TC-035484.step2.void-return.json, TD-TC-035484.step3.totals.json<br>TC-035485 → TD-TC-035485.step1.return.json, TD-TC-035485.step2.totals.json<br>TC-035487 → TD-TC-035487.json<br>TC-035490 → TD-TC-035490.step1.return.json, TD-TC-035490.step2.void-return.json<br>TC-035492 → TD-TC-035492.step1.return.json, TD-TC-035492.step2.void-return.json, TD-TC-035492.step3.totals.json<br>TC-035493 → TD-TC-035493.step1.return.json, TD-TC-035493.step2.totals.json<br>TC-035495 → TD-TC-035495.json<br>TC-035498 → TD-TC-035498.step1.return.json, TD-TC-035498.step2.void-return.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035501 → TD-TC-035501.step1.return.json, TD-TC-035501.step2.totals.json<br>TC-035503 → TD-TC-035503.json<br>TC-035506 → TD-TC-035506.step1.return.json, TD-TC-035506.step2.void-return.json<br>TC-035508 → TD-TC-035508.step1.return.json, TD-TC-035508.step2.void-return.json, TD-TC-035508.step3.totals.json<br>TC-035509 → TD-TC-035509.step1.return.json, TD-TC-035509.step2.totals.json<br>TC-035511 → TD-TC-035511.json<br>TC-035512 → TD-TC-035512.step1.balance-inquiry.json, TD-TC-035512.step2.totals.json<br>TC-035513 → TD-TC-035513.json<br>TC-035515 → TD-TC-035515.json<br>TC-035516 → TD-TC-035516.step1.balance-inquiry.json, TD-TC-035516.step2.totals.json<br>TC-035517 → TD-TC-035517.json<br>TC-035519 → TD-TC-035519.json<br>TC-035520 → TD-TC-035520.step1.balance-inquiry.json, TD-TC-035520.step2.totals.json<br>TC-035522 → TD-TC-035522.json<br>TC-035523 → TD-TC-035523.step1.balance-inquiry.json, TD-TC-035523.step2.totals.json<br>TC-035525 → TD-TC-035525.json<br>TC-035526 → TD-TC-035526.step1.balance-inquiry.json, TD-TC-035526.step2.totals.json<br>TC-035528 → TD-TC-035528.json<br>TC-035529 → TD-TC-035529.step1.balance-inquiry.json, TD-TC-035529.step2.totals.json<br>TC-035531 → TD-TC-035531.json<br>TC-035532 → TD-TC-035532.step1.balance-inquiry.json, TD-TC-035532.step2.totals.json<br>TC-035534 → TD-TC-035534.json<br>TC-035535 → TD-TC-035535.step1.balance-inquiry.json, TD-TC-035535.step2.totals.json<br>TC-035537 → TD-TC-035537.json<br>TC-035538 → TD-TC-035538.json<br>TC-035539 → TD-TC-035539.json<br>TC-035540 → TD-TC-035540.json<br>TC-035541 → TD-TC-035541.json<br>TC-035542 → TD-TC-035542.json<br>TC-035543 → TD-TC-035543.json<br>TC-035544 → TD-TC-035544.json<br>TC-035546 → TD-TC-035546.json<br>TC-035547 → TD-TC-035547.json<br>TC-035549 → TD-TC-035549.json<br>TC-035550 → TD-TC-035550.json<br>TC-035552 → TD-TC-035552.json<br>TC-035554 → TD-TC-035554.json<br>TC-035556 → TD-TC-035556.json<br>TC-035558 → TD-TC-035558.json<br>TC-035560 → TD-TC-035560.json<br>TC-035561 → TD-TC-035561.json<br>TC-035562 → TD-TC-035562.json<br>TC-035563 → TD-TC-035563.json<br>TC-035564 → TD-TC-035564.json<br>TC-035565 → TD-TC-035565.json<br>TC-035566 → TD-TC-035566.json<br>TC-035567 → TD-TC-035567.json<br>TC-035568 → TD-TC-035568.json<br>TC-035569 → TD-TC-035569.json<br>TC-035570 → TD-TC-035570.json<br>TC-035571 → TD-TC-035571.json<br>TC-035572 → TD-TC-035572.json<br>TC-035573 → TD-TC-035573.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035166.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035167** (BR58_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-035167.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5569535858361790`**<br>• **Card Discretionary Block Data** = **`29062019933041610910`**<br>• **Encrypted PIN Block Data** = **`868F9352EB677F590007AF3F6D7494D49520`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-035167.json line 10](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035167.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-035194 → TD-TC-035194.step1.purchase.json, TD-TC-035194.step2.totals.json<br>TC-035232 → TD-TC-035232.step1.purchase.json, TD-TC-035232.step2.totals.json<br>TC-035267 → TD-TC-035267.step1.purchase.json, TD-TC-035267.step2.totals.json<br>TC-035306 → TD-TC-035306.step1.purchase.json, TD-TC-035306.step2.totals.json<br>TC-035339 → TD-TC-035339.step1.purchase.json, TD-TC-035339.step2.totals.json<br>TC-035372 → TD-TC-035372.step1.purchase.json, TD-TC-035372.step2.totals.json<br>TC-035404 → TD-TC-035404.step1.purchase.json, TD-TC-035404.step2.totals.json<br>TC-035438 → TD-TC-035438.step1.purchase.json, TD-TC-035438.step2.totals.json<br>TC-035449 → TD-TC-035449.step1.return.json, TD-TC-035449.step2.void-return.json, TD-TC-035449.step3.totals.json<br>TC-035450 → TD-TC-035450.step1.return.json, TD-TC-035450.step2.totals.json<br>TC-035458 → TD-TC-035458.step1.return.json, TD-TC-035458.step2.void-return.json, TD-TC-035458.step3.totals.json<br>TC-035459 → TD-TC-035459.step1.return.json, TD-TC-035459.step2.totals.json<br>TC-035468 → TD-TC-035468.step1.return.json, TD-TC-035468.step2.void-return.json, TD-TC-035468.step3.totals.json<br>TC-035469 → TD-TC-035469.step1.return.json, TD-TC-035469.step2.totals.json<br>TC-035476 → TD-TC-035476.step1.return.json, TD-TC-035476.step2.void-return.json, TD-TC-035476.step3.totals.json<br>TC-035477 → TD-TC-035477.step1.return.json, TD-TC-035477.step2.totals.json<br>TC-035484 → TD-TC-035484.step1.return.json, TD-TC-035484.step2.void-return.json, TD-TC-035484.step3.totals.json<br>TC-035485 → TD-TC-035485.step1.return.json, TD-TC-035485.step2.totals.json<br>TC-035492 → TD-TC-035492.step1.return.json, TD-TC-035492.step2.void-return.json, TD-TC-035492.step3.totals.json<br>TC-035493 → TD-TC-035493.step1.return.json, TD-TC-035493.step2.totals.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035501 → TD-TC-035501.step1.return.json, TD-TC-035501.step2.totals.json<br>TC-035508 → TD-TC-035508.step1.return.json, TD-TC-035508.step2.void-return.json, TD-TC-035508.step3.totals.json<br>TC-035509 → TD-TC-035509.step1.return.json, TD-TC-035509.step2.totals.json<br>TC-035512 → TD-TC-035512.step1.balance-inquiry.json, TD-TC-035512.step2.totals.json<br>TC-035516 → TD-TC-035516.step1.balance-inquiry.json, TD-TC-035516.step2.totals.json<br>TC-035520 → TD-TC-035520.step1.balance-inquiry.json, TD-TC-035520.step2.totals.json<br>TC-035523 → TD-TC-035523.step1.balance-inquiry.json, TD-TC-035523.step2.totals.json<br>TC-035526 → TD-TC-035526.step1.balance-inquiry.json, TD-TC-035526.step2.totals.json<br>TC-035529 → TD-TC-035529.step1.balance-inquiry.json, TD-TC-035529.step2.totals.json<br>TC-035532 → TD-TC-035532.step1.balance-inquiry.json, TD-TC-035532.step2.totals.json<br>TC-035535 → TD-TC-035535.step1.balance-inquiry.json, TD-TC-035535.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'EF  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035194** (BR58_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-035194.step1.purchase.json`, `TD-TC-035194.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035194.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533484726315410`**<br>• **Card Discretionary Block Data** = **`29102012531014726110`**<br>• **Encrypted PIN Block Data** = **`06A6CAE03E7DE2C7D03ED7643F1503876691`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035194.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`6XFMQP3D`**<br>• **Software Version** = **`3U6ATXGM`**<br>• **Firmware Version** = **`HIW1Y2C8`**<br>• **Sequence Number** = **`351942`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-035194.step2.totals.json line 20](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-035378 → TD-TC-035378.json<br>TC-035380 → TD-TC-035380.json<br>TC-035381 → TD-TC-035381.json<br>TC-035382 → TD-TC-035382.json<br>TC-035383 → TD-TC-035383.json<br>TC-035385 → TD-TC-035385.json<br>TC-035386 → TD-TC-035386.json<br>TC-035387 → TD-TC-035387.json<br>TC-035388 → TD-TC-035388.json<br>TC-035393 → TD-TC-035393.json<br>TC-035394 → TD-TC-035394.json<br>TC-035395 → TD-TC-035395.json<br>TC-035396 → TD-TC-035396.step1.purchase.json, TD-TC-035396.step2.reversal.json<br>TC-035397 → TD-TC-035397.step1.purchase.json, TD-TC-035397.step2.timeout-reversal.json<br>TC-035400 → TD-TC-035400.step1.purchase.json, TD-TC-035400.step2.timeout-reversal.json<br>TC-035401 → TD-TC-035401.step1.purchase.json, TD-TC-035401.step2.timeout-reversal.json<br>TC-035402 → TD-TC-035402.step1.purchase.json, TD-TC-035402.step2.timeout-reversal.json, TD-TC-035402.step3.timeout-reversal.json, TD-TC-035402.step4.timeout-reversal.json<br>TC-035403 → TD-TC-035403.step1.purchase.json, TD-TC-035403.step2.reversal.json, TD-TC-035403.step3.totals.json<br>TC-035404 → TD-TC-035404.step1.purchase.json, TD-TC-035404.step2.totals.json<br>TC-035405 → TD-TC-035405.json<br>TC-035406 → TD-TC-035406.json<br>TC-035410 → TD-TC-035410.json<br>TC-035495 → TD-TC-035495.json<br>TC-035498 → TD-TC-035498.step1.return.json, TD-TC-035498.step2.void-return.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035501 → TD-TC-035501.step1.return.json, TD-TC-035501.step2.totals.json<br>TC-035531 → TD-TC-035531.json<br>TC-035532 → TD-TC-035532.step1.balance-inquiry.json, TD-TC-035532.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569507236212607`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Encrypted PIN Block Data** = **`C36403EC7BF1CF0D6D9A3D12DC3884298337`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`353781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-035378.json line 27](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035277 → TD-TC-035277.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035277** (BR58_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035277.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5532611000890889`**<br>• **Card Discretionary Block Data** = **`2708`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`352771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-035277.json line 23](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035575 → TD-TC-035575.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035276.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035575** (BR58_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-035575.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562767883438684`**<br>• **Card Discretionary Block Data** = **`28122014390422312110`**<br>• **Encrypted PIN Block Data** = **`5244D61B4B117ABBCCAC2704AB8268C3FEDD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-035186 → TD-TC-035186.step1.purchase.json, TD-TC-035186.step2.reversal.json<br>TC-035187 → TD-TC-035187.step1.purchase.json, TD-TC-035187.step2.timeout-reversal.json<br>TC-035188 → TD-TC-035188.step1.purchase.json, TD-TC-035188.step2.timeout-reversal.json, TD-TC-035188.step3.timeout-reversal.json<br>TC-035190 → TD-TC-035190.step1.purchase.json, TD-TC-035190.step2.timeout-reversal.json<br>TC-035191 → TD-TC-035191.step1.purchase.json, TD-TC-035191.step2.timeout-reversal.json<br>TC-035192 → TD-TC-035192.step1.purchase.json, TD-TC-035192.step2.timeout-reversal.json, TD-TC-035192.step3.timeout-reversal.json, TD-TC-035192.step4.timeout-reversal.json<br>TC-035193 → TD-TC-035193.step1.purchase.json, TD-TC-035193.step2.reversal.json, TD-TC-035193.step3.totals.json<br>TC-035224 → TD-TC-035224.step1.purchase.json, TD-TC-035224.step2.reversal.json<br>TC-035225 → TD-TC-035225.step1.purchase.json, TD-TC-035225.step2.timeout-reversal.json<br>TC-035226 → TD-TC-035226.step1.purchase.json, TD-TC-035226.step2.timeout-reversal.json, TD-TC-035226.step3.timeout-reversal.json<br>TC-035228 → TD-TC-035228.step1.purchase.json, TD-TC-035228.step2.timeout-reversal.json<br>TC-035229 → TD-TC-035229.step1.purchase.json, TD-TC-035229.step2.timeout-reversal.json<br>TC-035230 → TD-TC-035230.step1.purchase.json, TD-TC-035230.step2.timeout-reversal.json, TD-TC-035230.step3.timeout-reversal.json, TD-TC-035230.step4.timeout-reversal.json<br>TC-035231 → TD-TC-035231.step1.purchase.json, TD-TC-035231.step2.reversal.json, TD-TC-035231.step3.totals.json<br>TC-035239 → TD-TC-035239.step1.purchase.json, TD-TC-035239.step2.reversal.json<br>TC-035259 → TD-TC-035259.step1.purchase.json, TD-TC-035259.step2.reversal.json<br>TC-035260 → TD-TC-035260.step1.purchase.json, TD-TC-035260.step2.timeout-reversal.json<br>TC-035261 → TD-TC-035261.step1.purchase.json, TD-TC-035261.step2.timeout-reversal.json, TD-TC-035261.step3.timeout-reversal.json<br>TC-035263 → TD-TC-035263.step1.purchase.json, TD-TC-035263.step2.timeout-reversal.json<br>TC-035264 → TD-TC-035264.step1.purchase.json, TD-TC-035264.step2.timeout-reversal.json<br>TC-035265 → TD-TC-035265.step1.purchase.json, TD-TC-035265.step2.timeout-reversal.json, TD-TC-035265.step3.timeout-reversal.json, TD-TC-035265.step4.timeout-reversal.json<br>TC-035266 → TD-TC-035266.step1.purchase.json, TD-TC-035266.step2.reversal.json, TD-TC-035266.step3.totals.json<br>TC-035278 → TD-TC-035278.json<br>TC-035298 → TD-TC-035298.step1.purchase.json, TD-TC-035298.step2.reversal.json<br>TC-035299 → TD-TC-035299.step1.purchase.json, TD-TC-035299.step2.timeout-reversal.json<br>TC-035300 → TD-TC-035300.step1.purchase.json, TD-TC-035300.step2.timeout-reversal.json, TD-TC-035300.step3.timeout-reversal.json<br>TC-035302 → TD-TC-035302.step1.purchase.json, TD-TC-035302.step2.timeout-reversal.json<br>TC-035303 → TD-TC-035303.step1.purchase.json, TD-TC-035303.step2.timeout-reversal.json<br>TC-035304 → TD-TC-035304.step1.purchase.json, TD-TC-035304.step2.timeout-reversal.json, TD-TC-035304.step3.timeout-reversal.json, TD-TC-035304.step4.timeout-reversal.json<br>TC-035305 → TD-TC-035305.step1.purchase.json, TD-TC-035305.step2.reversal.json, TD-TC-035305.step3.totals.json<br>TC-035331 → TD-TC-035331.step1.purchase.json, TD-TC-035331.step2.reversal.json<br>TC-035332 → TD-TC-035332.step1.purchase.json, TD-TC-035332.step2.timeout-reversal.json<br>TC-035333 → TD-TC-035333.step1.purchase.json, TD-TC-035333.step2.timeout-reversal.json, TD-TC-035333.step3.timeout-reversal.json<br>TC-035335 → TD-TC-035335.step1.purchase.json, TD-TC-035335.step2.timeout-reversal.json<br>TC-035336 → TD-TC-035336.step1.purchase.json, TD-TC-035336.step2.timeout-reversal.json<br>TC-035337 → TD-TC-035337.step1.purchase.json, TD-TC-035337.step2.timeout-reversal.json, TD-TC-035337.step3.timeout-reversal.json, TD-TC-035337.step4.timeout-reversal.json<br>TC-035338 → TD-TC-035338.step1.purchase.json, TD-TC-035338.step2.reversal.json, TD-TC-035338.step3.totals.json<br>TC-035364 → TD-TC-035364.step1.purchase.json, TD-TC-035364.step2.reversal.json<br>TC-035365 → TD-TC-035365.step1.purchase.json, TD-TC-035365.step2.timeout-reversal.json<br>TC-035366 → TD-TC-035366.step1.purchase.json, TD-TC-035366.step2.timeout-reversal.json, TD-TC-035366.step3.timeout-reversal.json<br>TC-035368 → TD-TC-035368.step1.purchase.json, TD-TC-035368.step2.timeout-reversal.json<br>TC-035369 → TD-TC-035369.step1.purchase.json, TD-TC-035369.step2.timeout-reversal.json<br>TC-035370 → TD-TC-035370.step1.purchase.json, TD-TC-035370.step2.timeout-reversal.json, TD-TC-035370.step3.timeout-reversal.json, TD-TC-035370.step4.timeout-reversal.json<br>TC-035371 → TD-TC-035371.step1.purchase.json, TD-TC-035371.step2.reversal.json, TD-TC-035371.step3.totals.json<br>TC-035396 → TD-TC-035396.step1.purchase.json, TD-TC-035396.step2.reversal.json<br>TC-035397 → TD-TC-035397.step1.purchase.json, TD-TC-035397.step2.timeout-reversal.json<br>TC-035398 → TD-TC-035398.step1.purchase.json, TD-TC-035398.step2.timeout-reversal.json, TD-TC-035398.step3.timeout-reversal.json<br>TC-035400 → TD-TC-035400.step1.purchase.json, TD-TC-035400.step2.timeout-reversal.json<br>TC-035401 → TD-TC-035401.step1.purchase.json, TD-TC-035401.step2.timeout-reversal.json<br>TC-035402 → TD-TC-035402.step1.purchase.json, TD-TC-035402.step2.timeout-reversal.json, TD-TC-035402.step3.timeout-reversal.json, TD-TC-035402.step4.timeout-reversal.json<br>TC-035403 → TD-TC-035403.step1.purchase.json, TD-TC-035403.step2.reversal.json, TD-TC-035403.step3.totals.json<br>TC-035430 → TD-TC-035430.step1.purchase.json, TD-TC-035430.step2.reversal.json<br>TC-035431 → TD-TC-035431.step1.purchase.json, TD-TC-035431.step2.timeout-reversal.json<br>TC-035432 → TD-TC-035432.step1.purchase.json, TD-TC-035432.step2.timeout-reversal.json, TD-TC-035432.step3.timeout-reversal.json<br>TC-035434 → TD-TC-035434.step1.purchase.json, TD-TC-035434.step2.timeout-reversal.json<br>TC-035435 → TD-TC-035435.step1.purchase.json, TD-TC-035435.step2.timeout-reversal.json<br>TC-035436 → TD-TC-035436.step1.purchase.json, TD-TC-035436.step2.timeout-reversal.json, TD-TC-035436.step3.timeout-reversal.json, TD-TC-035436.step4.timeout-reversal.json<br>TC-035437 → TD-TC-035437.step1.purchase.json, TD-TC-035437.step2.reversal.json, TD-TC-035437.step3.totals.json<br>TC-035444 → TD-TC-035444.json<br>TC-035445 → TD-TC-035445.step1.return.json, TD-TC-035445.step2.void-return.json<br>TC-035446 → TD-TC-035446.step1.return.json, TD-TC-035446.step2.void-return.json<br>TC-035447 → TD-TC-035447.step1.return.json, TD-TC-035447.step2.void-return.json<br>TC-035448 → TD-TC-035448.step1.return.json, TD-TC-035448.step2.void-return.json, TD-TC-035448.step3.void-return.json<br>TC-035449 → TD-TC-035449.step1.return.json, TD-TC-035449.step2.void-return.json, TD-TC-035449.step3.totals.json<br>TC-035450 → TD-TC-035450.step1.return.json, TD-TC-035450.step2.totals.json<br>TC-035451 → TD-TC-035451.json<br>TC-035453 → TD-TC-035453.json<br>TC-035454 → TD-TC-035454.step1.return.json, TD-TC-035454.step2.void-return.json<br>TC-035455 → TD-TC-035455.step1.return.json, TD-TC-035455.step2.void-return.json<br>TC-035456 → TD-TC-035456.step1.return.json, TD-TC-035456.step2.void-return.json<br>TC-035457 → TD-TC-035457.step1.return.json, TD-TC-035457.step2.void-return.json, TD-TC-035457.step3.void-return.json<br>TC-035458 → TD-TC-035458.step1.return.json, TD-TC-035458.step2.void-return.json, TD-TC-035458.step3.totals.json<br>TC-035459 → TD-TC-035459.step1.return.json, TD-TC-035459.step2.totals.json<br>TC-035460 → TD-TC-035460.json<br>TC-035462 → TD-TC-035462.step1.return.json, TD-TC-035462.step2.void-return.json<br>TC-035463 → TD-TC-035463.json<br>TC-035464 → TD-TC-035464.step1.return.json, TD-TC-035464.step2.void-return.json<br>TC-035465 → TD-TC-035465.step1.return.json, TD-TC-035465.step2.void-return.json<br>TC-035466 → TD-TC-035466.step1.return.json, TD-TC-035466.step2.void-return.json<br>TC-035467 → TD-TC-035467.step1.return.json, TD-TC-035467.step2.void-return.json, TD-TC-035467.step3.void-return.json<br>TC-035468 → TD-TC-035468.step1.return.json, TD-TC-035468.step2.void-return.json, TD-TC-035468.step3.totals.json<br>TC-035469 → TD-TC-035469.step1.return.json, TD-TC-035469.step2.totals.json<br>TC-035471 → TD-TC-035471.json<br>TC-035472 → TD-TC-035472.step1.return.json, TD-TC-035472.step2.void-return.json<br>TC-035473 → TD-TC-035473.step1.return.json, TD-TC-035473.step2.void-return.json<br>TC-035474 → TD-TC-035474.step1.return.json, TD-TC-035474.step2.void-return.json<br>TC-035475 → TD-TC-035475.step1.return.json, TD-TC-035475.step2.void-return.json, TD-TC-035475.step3.void-return.json<br>TC-035476 → TD-TC-035476.step1.return.json, TD-TC-035476.step2.void-return.json, TD-TC-035476.step3.totals.json<br>TC-035477 → TD-TC-035477.step1.return.json, TD-TC-035477.step2.totals.json<br>TC-035479 → TD-TC-035479.json<br>TC-035480 → TD-TC-035480.step1.return.json, TD-TC-035480.step2.void-return.json<br>TC-035481 → TD-TC-035481.step1.return.json, TD-TC-035481.step2.void-return.json<br>TC-035482 → TD-TC-035482.step1.return.json, TD-TC-035482.step2.void-return.json<br>TC-035483 → TD-TC-035483.step1.return.json, TD-TC-035483.step2.void-return.json, TD-TC-035483.step3.void-return.json<br>TC-035484 → TD-TC-035484.step1.return.json, TD-TC-035484.step2.void-return.json, TD-TC-035484.step3.totals.json<br>TC-035485 → TD-TC-035485.step1.return.json, TD-TC-035485.step2.totals.json<br>TC-035487 → TD-TC-035487.json<br>TC-035488 → TD-TC-035488.step1.return.json, TD-TC-035488.step2.void-return.json<br>TC-035489 → TD-TC-035489.step1.return.json, TD-TC-035489.step2.void-return.json<br>TC-035490 → TD-TC-035490.step1.return.json, TD-TC-035490.step2.void-return.json<br>TC-035491 → TD-TC-035491.step1.return.json, TD-TC-035491.step2.void-return.json, TD-TC-035491.step3.void-return.json<br>TC-035492 → TD-TC-035492.step1.return.json, TD-TC-035492.step2.void-return.json, TD-TC-035492.step3.totals.json<br>TC-035493 → TD-TC-035493.step1.return.json, TD-TC-035493.step2.totals.json<br>TC-035495 → TD-TC-035495.json<br>TC-035496 → TD-TC-035496.step1.return.json, TD-TC-035496.step2.void-return.json<br>TC-035497 → TD-TC-035497.step1.return.json, TD-TC-035497.step2.void-return.json<br>TC-035498 → TD-TC-035498.step1.return.json, TD-TC-035498.step2.void-return.json<br>TC-035499 → TD-TC-035499.step1.return.json, TD-TC-035499.step2.void-return.json, TD-TC-035499.step3.void-return.json<br>TC-035500 → TD-TC-035500.step1.return.json, TD-TC-035500.step2.void-return.json, TD-TC-035500.step3.totals.json<br>TC-035501 → TD-TC-035501.step1.return.json, TD-TC-035501.step2.totals.json<br>TC-035503 → TD-TC-035503.json<br>TC-035504 → TD-TC-035504.step1.return.json, TD-TC-035504.step2.void-return.json<br>TC-035505 → TD-TC-035505.step1.return.json, TD-TC-035505.step2.void-return.json<br>TC-035506 → TD-TC-035506.step1.return.json, TD-TC-035506.step2.void-return.json<br>TC-035507 → TD-TC-035507.step1.return.json, TD-TC-035507.step2.void-return.json, TD-TC-035507.step3.void-return.json<br>TC-035508 → TD-TC-035508.step1.return.json, TD-TC-035508.step2.void-return.json, TD-TC-035508.step3.totals.json<br>TC-035509 → TD-TC-035509.step1.return.json, TD-TC-035509.step2.totals.json<br>TC-035511 → TD-TC-035511.json<br>TC-035512 → TD-TC-035512.step1.balance-inquiry.json, TD-TC-035512.step2.totals.json<br>TC-035513 → TD-TC-035513.json<br>TC-035515 → TD-TC-035515.json<br>TC-035516 → TD-TC-035516.step1.balance-inquiry.json, TD-TC-035516.step2.totals.json<br>TC-035517 → TD-TC-035517.json<br>TC-035519 → TD-TC-035519.json<br>TC-035520 → TD-TC-035520.step1.balance-inquiry.json, TD-TC-035520.step2.totals.json<br>TC-035522 → TD-TC-035522.json<br>TC-035523 → TD-TC-035523.step1.balance-inquiry.json, TD-TC-035523.step2.totals.json<br>TC-035525 → TD-TC-035525.json<br>TC-035526 → TD-TC-035526.step1.balance-inquiry.json, TD-TC-035526.step2.totals.json<br>TC-035528 → TD-TC-035528.json<br>TC-035529 → TD-TC-035529.step1.balance-inquiry.json, TD-TC-035529.step2.totals.json<br>TC-035531 → TD-TC-035531.json<br>TC-035532 → TD-TC-035532.step1.balance-inquiry.json, TD-TC-035532.step2.totals.json<br>TC-035534 → TD-TC-035534.json<br>TC-035535 → TD-TC-035535.step1.balance-inquiry.json, TD-TC-035535.step2.totals.json<br>TC-035545 → TD-TC-035545.step1.purchase.json, TD-TC-035545.step2.reversal.json, TD-TC-035545.step3.reversal.json<br>TC-035548 → TD-TC-035548.step1.purchase.json, TD-TC-035548.step2.reversal.json, TD-TC-035548.step3.reversal.json<br>TC-035551 → TD-TC-035551.step1.purchase.json, TD-TC-035551.step2.reversal.json, TD-TC-035551.step3.reversal.json<br>TC-035553 → TD-TC-035553.step1.purchase.json, TD-TC-035553.step2.reversal.json, TD-TC-035553.step3.reversal.json<br>TC-035555 → TD-TC-035555.step1.purchase.json, TD-TC-035555.step2.reversal.json, TD-TC-035555.step3.reversal.json<br>TC-035557 → TD-TC-035557.step1.purchase.json, TD-TC-035557.step2.reversal.json, TD-TC-035557.step3.reversal.json<br>TC-035559 → TD-TC-035559.step1.purchase.json, TD-TC-035559.step2.reversal.json, TD-TC-035559.step3.reversal.json<br>TC-035560 → TD-TC-035560.json<br>TC-035561 → TD-TC-035561.json<br>TC-035562 → TD-TC-035562.json<br>TC-035563 → TD-TC-035563.json<br>TC-035564 → TD-TC-035564.json<br>TC-035565 → TD-TC-035565.json<br>TC-035566 → TD-TC-035566.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-035277.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035186** (BR58_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-035186.step1.purchase.json`, `TD-TC-035186.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035186.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562362167524225`**<br>• **Card Discretionary Block Data** = **`30052011304014915510`**<br>• **Encrypted PIN Block Data** = **`F19D0546C9D2FD180DC039F30A48E2AF9E67`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351861`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035186.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5562362167524225`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351861`**<br>• **Approval Number** = **`SN7U9T`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-035167 → TD-TC-035167.json<br>TC-035173 → TD-TC-035173.json<br>TC-035174 → TD-TC-035174.json<br>TC-035182 → TD-TC-035182.json<br>TC-035204 → TD-TC-035204.json<br>TC-035210 → TD-TC-035210.json<br>TC-035211 → TD-TC-035211.json<br>TC-035219 → TD-TC-035219.json<br>TC-035240 → TD-TC-035240.json<br>TC-035247 → TD-TC-035247.json<br>TC-035255 → TD-TC-035255.json<br>TC-035279 → TD-TC-035279.json<br>TC-035286 → TD-TC-035286.json<br>TC-035294 → TD-TC-035294.json<br>TC-035312 → TD-TC-035312.json<br>TC-035319 → TD-TC-035319.json<br>TC-035327 → TD-TC-035327.json<br>TC-035345 → TD-TC-035345.json<br>TC-035352 → TD-TC-035352.json<br>TC-035360 → TD-TC-035360.json<br>TC-035378 → TD-TC-035378.json<br>TC-035385 → TD-TC-035385.json<br>TC-035393 → TD-TC-035393.json<br>TC-035411 → TD-TC-035411.json<br>TC-035418 → TD-TC-035418.json<br>TC-035426 → TD-TC-035426.json<br>TC-035574 → TD-TC-035574.json<br>TC-035576 → TD-TC-035576.json<br>TC-035577 → TD-TC-035577.json<br>TC-035578 → TD-TC-035578.json<br>TC-035579 → TD-TC-035579.json<br>TC-035580 → TD-TC-035580.json<br>TC-035583 → TD-TC-035583.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035167** (BR58_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-035167.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569535858361790`**<br>• **Card Discretionary Block Data** = **`29062019933041610910`**<br>• **Encrypted PIN Block Data** = **`868F9352EB677F590007AF3F6D7494D49520`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035585 → TD-TC-035585.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035585** (BR58_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-035585.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532616081270703`**<br>• **Card Discretionary Block Data** = **`30012017322364199910`**<br>• **Encrypted PIN Block Data** = **`9049CDF89E83EEBDB2142C6DDF923FD2123A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355851`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `65a22b60`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f73c107c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f60cc284`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A7 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `ce83793a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e4a6b5aa`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `f1a08d06`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A8 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `87eaeb64`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b4f4659a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b2ef8ccd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A9 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `043e8c04`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `81b15325`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e1e24f69`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A10 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `8a93519c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `02415fd4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e69650b9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A11 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `1bdd9e89`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `47a5c0f2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `791e8644`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A12 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `a06cef8a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-035380`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `500dd67b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035380** (BR58_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-035380.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-035381`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-035378: Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `b54dfe8b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035381** (BR58_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-035381.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-035378: Worklist main A13 (30-11): opened TD-TC-035378/380/381 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-035277`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-035277 and its test data (Cancellation, support to confirm, open SME question on EBT support); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `45a61079`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035277** (BR58_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035277.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-035277 and its test data (Cancellation, support to confirm, open SME question on EBT support); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-035378`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-035378.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `bc9b0ee7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035378** (BR58_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035378.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0431` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-035378.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-035450`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-035450 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign of a negative net<br><br>**Recorded review:** `b7100abe`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035450** (BR58_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-035450.step1.return.json`, `TD-TC-035450.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-035450 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign of a negative net

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-035181 → TD-TC-035181.step1.purchase.json, TD-TC-035181.step2.timeout-reversal.json<br>TC-035216 → TD-TC-035216.step1.purchase.json, TD-TC-035216.step2.reversal.json<br>TC-035218 → TD-TC-035218.step1.purchase.json, TD-TC-035218.step2.timeout-reversal.json<br>TC-035252 → TD-TC-035252.step1.purchase.json, TD-TC-035252.step2.reversal.json<br>TC-035254 → TD-TC-035254.step1.purchase.json, TD-TC-035254.step2.timeout-reversal.json<br>TC-035291 → TD-TC-035291.step1.purchase.json, TD-TC-035291.step2.reversal.json<br>TC-035293 → TD-TC-035293.step1.purchase.json, TD-TC-035293.step2.timeout-reversal.json<br>TC-035324 → TD-TC-035324.step1.purchase.json, TD-TC-035324.step2.reversal.json<br>TC-035326 → TD-TC-035326.step1.purchase.json, TD-TC-035326.step2.timeout-reversal.json<br>TC-035357 → TD-TC-035357.step1.purchase.json, TD-TC-035357.step2.reversal.json<br>TC-035359 → TD-TC-035359.step1.purchase.json, TD-TC-035359.step2.timeout-reversal.json<br>TC-035390 → TD-TC-035390.step1.purchase.json, TD-TC-035390.step2.reversal.json<br>TC-035392 → TD-TC-035392.step1.purchase.json, TD-TC-035392.step2.timeout-reversal.json<br>TC-035423 → TD-TC-035423.step1.purchase.json, TD-TC-035423.step2.reversal.json<br>TC-035425 → TD-TC-035425.step1.purchase.json, TD-TC-035425.step2.timeout-reversal.json<br>TC-035446 → TD-TC-035446.step1.return.json, TD-TC-035446.step2.void-return.json<br>TC-035455 → TD-TC-035455.step1.return.json, TD-TC-035455.step2.void-return.json<br>TC-035465 → TD-TC-035465.step1.return.json, TD-TC-035465.step2.void-return.json<br>TC-035473 → TD-TC-035473.step1.return.json, TD-TC-035473.step2.void-return.json<br>TC-035481 → TD-TC-035481.step1.return.json, TD-TC-035481.step2.void-return.json<br>TC-035489 → TD-TC-035489.step1.return.json, TD-TC-035489.step2.void-return.json<br>TC-035497 → TD-TC-035497.step1.return.json, TD-TC-035497.step2.void-return.json<br>TC-035505 → TD-TC-035505.step1.return.json, TD-TC-035505.step2.void-return.json<br>TC-035577 → TD-TC-035577.json<br>TC-035584 → TD-TC-035584.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035181** (BR58_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035181.step1.purchase.json`, `TD-TC-035181.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-035181.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-035178`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-035178 steps 1-2 and `code E-2b 073` (compendium p.274): card type 073 is EBT food stamps, the right card type for this Bank of America/Deluxe EBT run; the Credit card type the validator expects does not apply, so the Prompt Code is not a second broken rule<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `7401174c`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035178** (BR58_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035178.step1.purchase.json`, `TD-TC-035178.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073 (card type 073 = EBT food stamps)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-035178 steps 1-2 and `code E-2b 073` (compendium p.274): card type 073 is EBT food stamps, the right card type for this Bank of America/Deluxe EBT run; the Credit card type the validator expects does not apply, so the Prompt Code is not a second broken rule<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-035276`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-035276.json and spec p.112: the card is EBT; Section 10.5.2 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return ...) does not include Mail/Phone Reversal, so the negative premise has an ATL105 basis and the credit-list argument does not apply<br><br>**Conclusion:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `e24e4355`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035276** (BR58_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) → declined<br>**File:** `TD-TC-035276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (TT C) on EBT card type 073, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-035276.json and spec p.112: the card is EBT; Section 10.5.2 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return ...) does not include Mail/Phone Reversal, so the negative premise has an ATL105 basis and the credit-list argument does not apply<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-035166`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-035166.json and `code E-2b 073` (compendium p.274): card type 073 is EBT food stamps, the right card type for this Bank of America/Deluxe EBT run; the Credit card type the validator expects does not apply<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `24d68339`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035166** (BR58_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035166.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073 (card type 073 = EBT food stamps)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-035166.json and `code E-2b 073` (compendium p.274): card type 073 is EBT food stamps, the right card type for this Bank of America/Deluxe EBT run; the Credit card type the validator expects does not apply<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-035179`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-035179 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `11e70f69`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_deluxe_ebt/Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035179** (BR58_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035179.step1.purchase.json`, `TD-TC-035179.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-035179 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
