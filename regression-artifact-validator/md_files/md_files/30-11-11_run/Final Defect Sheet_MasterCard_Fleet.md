# Run Set 30-11-2026: Defect Sheet (MasterCard Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl>) (559 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/mastercard_fleet/test_data>) (851 files)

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

**Main:** `atl105-full-generated-fa81c8f742`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `mastercard_fleet:main:20261130-222440-4d33b2` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 3 · FAIL 555 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [MasterCard_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md>) · easy-read: [MasterCard_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md>)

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

1-12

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

13-18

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

19-32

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

33-36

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

§ Main: all 18 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-18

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

19-32

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

33-36

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `mastercard_fleet@20261130-222440-4d33b2`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**45 TCs** (Main)<br>TC-013508 → TD-TC-013508.step1.purchase.json, TD-TC-013508.step2.reversal.json<br>TC-013509 → TD-TC-013509.step1.purchase.json, TD-TC-013509.step2.reversal.json<br>TC-013510 → TD-TC-013510.step1.purchase.json, TD-TC-013510.step2.timeout-reversal.json<br>TC-013511 → TD-TC-013511.step1.purchase.json, TD-TC-013511.step2.timeout-reversal.json<br>TC-013516 → TD-TC-013516.step1.purchase.json, TD-TC-013516.step2.reversal.json<br>TC-013517 → TD-TC-013517.step1.purchase.json, TD-TC-013517.step2.timeout-reversal.json<br>TC-013518 → TD-TC-013518.step1.purchase.json, TD-TC-013518.step2.timeout-reversal.json, TD-TC-013518.step3.timeout-reversal.json<br>TC-013519 → TD-TC-013519.step1.purchase.json, TD-TC-013519.step2.timeout-reversal.json<br>TC-013520 → TD-TC-013520.step1.purchase.json, TD-TC-013520.step2.timeout-reversal.json<br>TC-013521 → TD-TC-013521.step1.purchase.json, TD-TC-013521.step2.timeout-reversal.json<br>TC-013522 → TD-TC-013522.step1.purchase.json, TD-TC-013522.step2.timeout-reversal.json, TD-TC-013522.step3.timeout-reversal.json, TD-TC-013522.step4.timeout-reversal.json<br>TC-013523 → TD-TC-013523.step1.purchase.json, TD-TC-013523.step2.reversal.json, TD-TC-013523.step3.totals.json<br>TC-013542 → TD-TC-013542.step1.purchase.json, TD-TC-013542.step2.reversal.json<br>TC-013543 → TD-TC-013543.step1.purchase.json, TD-TC-013543.step2.reversal.json<br>TC-013544 → TD-TC-013544.step1.purchase.json, TD-TC-013544.step2.timeout-reversal.json<br>TC-013545 → TD-TC-013545.step1.purchase.json, TD-TC-013545.step2.timeout-reversal.json<br>TC-013550 → TD-TC-013550.step1.purchase.json, TD-TC-013550.step2.reversal.json<br>TC-013551 → TD-TC-013551.step1.purchase.json, TD-TC-013551.step2.timeout-reversal.json<br>TC-013552 → TD-TC-013552.step1.purchase.json, TD-TC-013552.step2.timeout-reversal.json, TD-TC-013552.step3.timeout-reversal.json<br>TC-013553 → TD-TC-013553.step1.purchase.json, TD-TC-013553.step2.timeout-reversal.json<br>TC-013554 → TD-TC-013554.step1.purchase.json, TD-TC-013554.step2.timeout-reversal.json<br>TC-013555 → TD-TC-013555.step1.purchase.json, TD-TC-013555.step2.timeout-reversal.json<br>TC-013556 → TD-TC-013556.step1.purchase.json, TD-TC-013556.step2.timeout-reversal.json, TD-TC-013556.step3.timeout-reversal.json, TD-TC-013556.step4.timeout-reversal.json<br>TC-013557 → TD-TC-013557.step1.purchase.json, TD-TC-013557.step2.reversal.json, TD-TC-013557.step3.totals.json<br>TC-013565 → TD-TC-013565.step1.purchase.json, TD-TC-013565.step2.reversal.json<br>TC-013577 → TD-TC-013577.step1.purchase.json, TD-TC-013577.step2.reversal.json<br>TC-013578 → TD-TC-013578.step1.purchase.json, TD-TC-013578.step2.reversal.json<br>TC-013579 → TD-TC-013579.step1.purchase.json, TD-TC-013579.step2.timeout-reversal.json<br>TC-013580 → TD-TC-013580.step1.purchase.json, TD-TC-013580.step2.timeout-reversal.json<br>TC-013583 → TD-TC-013583.step1.purchase.json, TD-TC-013583.step2.reversal.json<br>TC-013584 → TD-TC-013584.step1.purchase.json, TD-TC-013584.step2.timeout-reversal.json<br>TC-013585 → TD-TC-013585.step1.purchase.json, TD-TC-013585.step2.timeout-reversal.json, TD-TC-013585.step3.timeout-reversal.json<br>TC-013586 → TD-TC-013586.step1.purchase.json, TD-TC-013586.step2.timeout-reversal.json<br>TC-013587 → TD-TC-013587.step1.purchase.json, TD-TC-013587.step2.timeout-reversal.json<br>TC-013588 → TD-TC-013588.step1.purchase.json, TD-TC-013588.step2.timeout-reversal.json<br>TC-013589 → TD-TC-013589.step1.purchase.json, TD-TC-013589.step2.timeout-reversal.json, TD-TC-013589.step3.timeout-reversal.json, TD-TC-013589.step4.timeout-reversal.json<br>TC-013590 → TD-TC-013590.step1.purchase.json, TD-TC-013590.step2.reversal.json, TD-TC-013590.step3.totals.json<br>TC-013697 → TD-TC-013697.step1.auth-only.json, TD-TC-013697.step2.completion.json, TD-TC-013697.step3.reversal.json<br>TC-013698 → TD-TC-013698.step1.auth-only.json, TD-TC-013698.step2.completion.json, TD-TC-013698.step3.timeout-reversal.json<br>TC-013710 → TD-TC-013710.step1.auth-only.json, TD-TC-013710.step2.completion.json, TD-TC-013710.step3.reversal.json<br>TC-013711 → TD-TC-013711.step1.auth-only.json, TD-TC-013711.step2.completion.json, TD-TC-013711.step3.timeout-reversal.json<br>TC-013723 → TD-TC-013723.step1.auth-only.json, TD-TC-013723.step2.completion.json, TD-TC-013723.step3.reversal.json<br>TC-013724 → TD-TC-013724.step1.auth-only.json, TD-TC-013724.step2.completion.json, TD-TC-013724.step3.timeout-reversal.json<br>TC-013791 → TD-TC-013791.step1.purchase.json, TD-TC-013791.step2.reversal.json, TD-TC-013791.step3.reversal.json<br>TC-013794 → TD-TC-013794.step1.purchase.json, TD-TC-013794.step2.reversal.json, TD-TC-013794.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0927' (September 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2709'; the file repeats '0927', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2709)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013508** (BR4_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013508.step1.purchase.json`, `TD-TC-013508.step2.reversal.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-013508.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560862111816587`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`135081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-013508.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5560862111816587`**<br>• **Card Discretionary Block Data** = **`0927`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`3JCU99`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0927' (September 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2709'; the file repeats '0927', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `0927` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2709` - the expiry as YYMM (the original's MMYY `0927` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2709)<br><br>**Check by hand:** step 2, [TD-TC-013508.step2.reversal.json line 15](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json<br>TC-013644 → TD-TC-013644.step1.auth-only.json, TD-TC-013644.step2.totals.json<br>TC-013659 → TD-TC-013659.step1.auth-only.json, TD-TC-013659.step2.completion.json, TD-TC-013659.step3.totals.json<br>TC-013660 → TD-TC-013660.step1.auth-only.json, TD-TC-013660.step2.totals.json<br>TC-013675 → TD-TC-013675.step1.auth-only.json, TD-TC-013675.step2.completion.json, TD-TC-013675.step3.totals.json<br>TC-013676 → TD-TC-013676.step1.auth-only.json, TD-TC-013676.step2.totals.json<br>TC-013688 → TD-TC-013688.step1.auth-only.json, TD-TC-013688.step2.completion.json, TD-TC-013688.step3.totals.json<br>TC-013689 → TD-TC-013689.step1.auth-only.json, TD-TC-013689.step2.totals.json<br>TC-013701 → TD-TC-013701.step1.auth-only.json, TD-TC-013701.step2.completion.json, TD-TC-013701.step3.totals.json<br>TC-013702 → TD-TC-013702.step1.auth-only.json, TD-TC-013702.step2.totals.json<br>TC-013714 → TD-TC-013714.step1.auth-only.json, TD-TC-013714.step2.completion.json, TD-TC-013714.step3.totals.json<br>TC-013715 → TD-TC-013715.step1.auth-only.json, TD-TC-013715.step2.totals.json<br>TC-013727 → TD-TC-013727.step1.auth-only.json, TD-TC-013727.step2.completion.json, TD-TC-013727.step3.totals.json<br>TC-013728 → TD-TC-013728.step1.auth-only.json, TD-TC-013728.step2.totals.json<br>TC-013740 → TD-TC-013740.step1.auth-only.json, TD-TC-013740.step2.completion.json, TD-TC-013740.step3.totals.json<br>TC-013741 → TD-TC-013741.step1.auth-only.json, TD-TC-013741.step2.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-013643.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5567507029481916`**<br>• **Card Discretionary Block Data** = **`28042015705765344312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`136431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013643.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5567507029481916`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`136431`**<br>• **Approval Number** = **`YOK3WH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-013643.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`PGMTWWV5`**<br>• **Software Version** = **`00RJI6EV`**<br>• **Firmware Version** = **`V08I9NK7`**<br>• **Sequence Number** = **`136432`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-013643.step3.totals.json line 5](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013890 → TD-TC-013890.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Vehicle Number of exactly 10 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.414** (printed 13-81): definition of Element 108 Vehicle Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=414>)<br>
**Compendium p.86**: Element 108 Vehicle Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=86>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013890** (BR4_TS178_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Vehicle Number exactly at its documented maximum length (10 bytes) is accepted → approved"*<br>**Goal:** Vehicle Number exactly at its documented maximum length (10 bytes) is accepted<br>**File:** `TD-TC-013890.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `090`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`VZ15598162001`**<br>• **Prompt Code** = `5` + `080`<br>• **Account Number** = **`5565270928211932`**<br>• **Card Discretionary Block Data** = **`31102013018156288512`**<br>• **Pump Lane Number** = **`01`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`** ❌<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`00`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`1000000007`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested. ❌<br>• **Actual** = `0042` ❌<br>• **Expected** = A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Vehicle Number of exactly 10 characters<br><br>**Check by hand:** step 1, [TD-TC-013890.json line 31](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013890.json#L31>) → Fleet Data Segment (Segment 101) → `VehicleNumber` - this is Element 108 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**140 TCs** (Main)<br>TC-013362 → TD-TC-013362.step1.purchase.json, TD-TC-013362.step2.reversal.json<br>TC-013363 → TD-TC-013363.step1.purchase.json, TD-TC-013363.step2.timeout-reversal.json<br>TC-013364 → TD-TC-013364.step1.purchase.json, TD-TC-013364.step2.timeout-reversal.json<br>TC-013371 → TD-TC-013371.step1.purchase.json, TD-TC-013371.step2.timeout-reversal.json, TD-TC-013371.step3.timeout-reversal.json<br>TC-013372 → TD-TC-013372.step1.purchase.json, TD-TC-013372.step2.timeout-reversal.json<br>TC-013398 → TD-TC-013398.step1.purchase.json, TD-TC-013398.step2.reversal.json<br>TC-013399 → TD-TC-013399.step1.purchase.json, TD-TC-013399.step2.reversal.json<br>TC-013400 → TD-TC-013400.step1.purchase.json, TD-TC-013400.step2.timeout-reversal.json<br>TC-013401 → TD-TC-013401.step1.purchase.json, TD-TC-013401.step2.timeout-reversal.json<br>TC-013409 → TD-TC-013409.step1.purchase.json, TD-TC-013409.step2.timeout-reversal.json, TD-TC-013409.step3.timeout-reversal.json<br>TC-013410 → TD-TC-013410.step1.purchase.json, TD-TC-013410.step2.timeout-reversal.json<br>TC-013435 → TD-TC-013435.step1.purchase.json, TD-TC-013435.step2.reversal.json<br>TC-013436 → TD-TC-013436.step1.purchase.json, TD-TC-013436.step2.reversal.json<br>TC-013437 → TD-TC-013437.step1.purchase.json, TD-TC-013437.step2.timeout-reversal.json<br>TC-013438 → TD-TC-013438.step1.purchase.json, TD-TC-013438.step2.timeout-reversal.json<br>TC-013445 → TD-TC-013445.step1.purchase.json, TD-TC-013445.step2.timeout-reversal.json, TD-TC-013445.step3.timeout-reversal.json<br>TC-013446 → TD-TC-013446.step1.purchase.json, TD-TC-013446.step2.timeout-reversal.json<br>TC-013459 → TD-TC-013459.json<br>TC-013460 → TD-TC-013460.json<br>TC-013462 → TD-TC-013462.json<br>TC-013475 → TD-TC-013475.step1.purchase.json, TD-TC-013475.step2.reversal.json<br>TC-013476 → TD-TC-013476.step1.purchase.json, TD-TC-013476.step2.reversal.json<br>TC-013477 → TD-TC-013477.step1.purchase.json, TD-TC-013477.step2.timeout-reversal.json<br>TC-013478 → TD-TC-013478.step1.purchase.json, TD-TC-013478.step2.timeout-reversal.json<br>TC-013485 → TD-TC-013485.step1.purchase.json, TD-TC-013485.step2.timeout-reversal.json, TD-TC-013485.step3.timeout-reversal.json<br>TC-013486 → TD-TC-013486.step1.purchase.json, TD-TC-013486.step2.timeout-reversal.json<br>TC-013508 → TD-TC-013508.step1.purchase.json, TD-TC-013508.step2.reversal.json<br>TC-013509 → TD-TC-013509.step1.purchase.json, TD-TC-013509.step2.reversal.json<br>TC-013510 → TD-TC-013510.step1.purchase.json, TD-TC-013510.step2.timeout-reversal.json<br>TC-013511 → TD-TC-013511.step1.purchase.json, TD-TC-013511.step2.timeout-reversal.json<br>TC-013518 → TD-TC-013518.step1.purchase.json, TD-TC-013518.step2.timeout-reversal.json, TD-TC-013518.step3.timeout-reversal.json<br>TC-013519 → TD-TC-013519.step1.purchase.json, TD-TC-013519.step2.timeout-reversal.json<br>TC-013542 → TD-TC-013542.step1.purchase.json, TD-TC-013542.step2.reversal.json<br>TC-013543 → TD-TC-013543.step1.purchase.json, TD-TC-013543.step2.reversal.json<br>TC-013544 → TD-TC-013544.step1.purchase.json, TD-TC-013544.step2.timeout-reversal.json<br>TC-013545 → TD-TC-013545.step1.purchase.json, TD-TC-013545.step2.timeout-reversal.json<br>TC-013552 → TD-TC-013552.step1.purchase.json, TD-TC-013552.step2.timeout-reversal.json, TD-TC-013552.step3.timeout-reversal.json<br>TC-013553 → TD-TC-013553.step1.purchase.json, TD-TC-013553.step2.timeout-reversal.json<br>TC-013577 → TD-TC-013577.step1.purchase.json, TD-TC-013577.step2.reversal.json<br>TC-013578 → TD-TC-013578.step1.purchase.json, TD-TC-013578.step2.reversal.json<br>TC-013579 → TD-TC-013579.step1.purchase.json, TD-TC-013579.step2.timeout-reversal.json<br>TC-013580 → TD-TC-013580.step1.purchase.json, TD-TC-013580.step2.timeout-reversal.json<br>TC-013585 → TD-TC-013585.step1.purchase.json, TD-TC-013585.step2.timeout-reversal.json, TD-TC-013585.step3.timeout-reversal.json<br>TC-013586 → TD-TC-013586.step1.purchase.json, TD-TC-013586.step2.timeout-reversal.json<br>TC-013610 → TD-TC-013610.step1.purchase.json, TD-TC-013610.step2.reversal.json<br>TC-013611 → TD-TC-013611.step1.purchase.json, TD-TC-013611.step2.reversal.json<br>TC-013612 → TD-TC-013612.step1.purchase.json, TD-TC-013612.step2.timeout-reversal.json<br>TC-013613 → TD-TC-013613.step1.purchase.json, TD-TC-013613.step2.timeout-reversal.json<br>TC-013620 → TD-TC-013620.step1.purchase.json, TD-TC-013620.step2.timeout-reversal.json, TD-TC-013620.step3.timeout-reversal.json<br>TC-013621 → TD-TC-013621.step1.purchase.json, TD-TC-013621.step2.timeout-reversal.json<br>TC-013634 → TD-TC-013634.step1.auth-only.json, TD-TC-013634.step2.completion.json<br>TC-013635 → TD-TC-013635.step1.auth-only.json, TD-TC-013635.step2.completion.json<br>TC-013646 → TD-TC-013646.step1.auth-only.json, TD-TC-013646.step2.completion.json<br>TC-013647 → TD-TC-013647.json<br>TC-013650 → TD-TC-013650.step1.auth-only.json, TD-TC-013650.step2.completion.json<br>TC-013651 → TD-TC-013651.step1.auth-only.json, TD-TC-013651.step2.completion.json<br>TC-013662 → TD-TC-013662.step1.auth-only.json, TD-TC-013662.step2.completion.json<br>TC-013663 → TD-TC-013663.json<br>TC-013668 → TD-TC-013668.step1.auth-only.json, TD-TC-013668.step2.completion.json<br>TC-013669 → TD-TC-013669.step1.auth-only.json, TD-TC-013669.step2.completion.json<br>TC-013677 → TD-TC-013677.step1.auth-only.json, TD-TC-013677.step2.completion.json<br>TC-013678 → TD-TC-013678.json<br>TC-013681 → TD-TC-013681.step1.auth-only.json, TD-TC-013681.step2.completion.json<br>TC-013682 → TD-TC-013682.step1.auth-only.json, TD-TC-013682.step2.completion.json<br>TC-013690 → TD-TC-013690.step1.auth-only.json, TD-TC-013690.step2.completion.json<br>TC-013691 → TD-TC-013691.json<br>TC-013694 → TD-TC-013694.step1.auth-only.json, TD-TC-013694.step2.completion.json<br>TC-013695 → TD-TC-013695.step1.auth-only.json, TD-TC-013695.step2.completion.json<br>TC-013703 → TD-TC-013703.step1.auth-only.json, TD-TC-013703.step2.completion.json<br>TC-013704 → TD-TC-013704.json<br>TC-013707 → TD-TC-013707.step1.auth-only.json, TD-TC-013707.step2.completion.json<br>TC-013708 → TD-TC-013708.step1.auth-only.json, TD-TC-013708.step2.completion.json<br>TC-013716 → TD-TC-013716.step1.auth-only.json, TD-TC-013716.step2.completion.json<br>TC-013717 → TD-TC-013717.json<br>TC-013720 → TD-TC-013720.step1.auth-only.json, TD-TC-013720.step2.completion.json<br>TC-013721 → TD-TC-013721.step1.auth-only.json, TD-TC-013721.step2.completion.json<br>TC-013729 → TD-TC-013729.step1.auth-only.json, TD-TC-013729.step2.completion.json<br>TC-013730 → TD-TC-013730.json<br>TC-013733 → TD-TC-013733.step1.auth-only.json, TD-TC-013733.step2.completion.json<br>TC-013734 → TD-TC-013734.step1.auth-only.json, TD-TC-013734.step2.completion.json<br>TC-013742 → TD-TC-013742.step1.auth-only.json, TD-TC-013742.step2.completion.json<br>TC-013743 → TD-TC-013743.json<br>TC-013747 → TD-TC-013747.json<br>TC-013751 → TD-TC-013751.json<br>TC-013754 → TD-TC-013754.json<br>TC-013757 → TD-TC-013757.json<br>TC-013760 → TD-TC-013760.json<br>TC-013763 → TD-TC-013763.json<br>TC-013766 → TD-TC-013766.json<br>TC-013769 → TD-TC-013769.json<br>TC-013778 → TD-TC-013778.step1.purchase.json, TD-TC-013778.step2.reversal.json, TD-TC-013778.step3.reversal.json<br>TC-013779 → TD-TC-013779.json<br>TC-013781 → TD-TC-013781.step1.purchase.json, TD-TC-013781.step2.reversal.json, TD-TC-013781.step3.reversal.json<br>TC-013782 → TD-TC-013782.json<br>TC-013785 → TD-TC-013785.step1.purchase.json, TD-TC-013785.step2.reversal.json, TD-TC-013785.step3.reversal.json<br>TC-013786 → TD-TC-013786.json<br>TC-013788 → TD-TC-013788.step1.purchase.json, TD-TC-013788.step2.reversal.json, TD-TC-013788.step3.reversal.json<br>TC-013789 → TD-TC-013789.json<br>TC-013791 → TD-TC-013791.step1.purchase.json, TD-TC-013791.step2.reversal.json, TD-TC-013791.step3.reversal.json<br>TC-013792 → TD-TC-013792.json<br>TC-013794 → TD-TC-013794.step1.purchase.json, TD-TC-013794.step2.reversal.json, TD-TC-013794.step3.reversal.json<br>TC-013795 → TD-TC-013795.json<br>TC-013797 → TD-TC-013797.step1.purchase.json, TD-TC-013797.step2.reversal.json, TD-TC-013797.step3.reversal.json<br>TC-013798 → TD-TC-013798.json<br>TC-013801 → TD-TC-013801.json<br>TC-013804 → TD-TC-013804.json<br>TC-013807 → TD-TC-013807.json<br>TC-013810 → TD-TC-013810.json<br>TC-013813 → TD-TC-013813.json<br>TC-013816 → TD-TC-013816.json<br>TC-013819 → TD-TC-013819.json<br>TC-013828 → TD-TC-013828.json<br>TC-013830 → TD-TC-013830.json<br>TC-013833 → TD-TC-013833.json<br>TC-013835 → TD-TC-013835.json<br>TC-013837 → TD-TC-013837.json<br>TC-013845 → TD-TC-013845.json<br>TC-013853 → TD-TC-013853.json<br>TC-013861 → TD-TC-013861.json<br>TC-013867 → TD-TC-013867.json<br>TC-013873 → TD-TC-013873.json<br>TC-013876 → TD-TC-013876.json<br>TC-013877 → TD-TC-013877.json<br>TC-013878 → TD-TC-013878.json<br>TC-013879 → TD-TC-013879.json<br>TC-013880 → TD-TC-013880.json<br>TC-013881 → TD-TC-013881.json<br>TC-013882 → TD-TC-013882.json<br>TC-013883 → TD-TC-013883.json<br>TC-013884 → TD-TC-013884.json<br>TC-013886 → TD-TC-013886.json<br>TC-013889 → TD-TC-013889.json<br>TC-013896 → TD-TC-013896.json<br>TC-013897 → TD-TC-013897.json<br>TC-013899 → TD-TC-013899.json<br>TC-013900 → TD-TC-013900.json<br>TC-013901 → TD-TC-013901.json<br>TC-013902 → TD-TC-013902.json<br>TC-013903 → TD-TC-013903.json<br>TC-013904 → TD-TC-013904.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0080' has Card Type '080', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-013361.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013362** (BR4_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-013362.step1.purchase.json`, `TD-TC-013362.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-013362.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080` ⚠️<br>• **Account Number** = **`5564647209709307`**<br>• **Card Discretionary Block Data** = **`31082013243479147012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013362.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5564647209709307`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133621`**<br>• **Approval Number** = **`JC84ZP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0080' has Card Type '080', not 020 (Credit). ⚠️<br>• **Actual** = `0080` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-013362.step1.purchase.json line 10](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013362.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013881 → TD-TC-013881.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013881** (BR4_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.590 requires it<br>**File:** `TD-TC-013881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560884231909118`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-013881.json line 58](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013881.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013881 → TD-TC-013881.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013881** (BR4_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.590 requires it<br>**File:** `TD-TC-013881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560884231909118`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-013881.json line 58](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013881.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013882 → TD-TC-013882.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013882** (BR4_TS11_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-013882.json`, status `ready`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `075`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `3` + `080`<br>• **Account Number** = **`5569613935455362`**<br>• **Card Discretionary Block Data** = **`32071018382205900812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-013882.json line 58](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013882.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013903 → TD-TC-013903.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013902.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013903** (BR4_TS18_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined"*<br>**Goal:** Variable Information Indicator one byte over its documented maximum length (3)<br>**File:** `TD-TC-013903.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `080`<br>• **Account Number** = **`5560900894360835`**<br>• **Card Discretionary Block Data** = **`0832`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139031`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `AAAA` **Variable Information**: Length = **`003`**, Data = **`000`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`382`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0832' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0832` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-013903.json line 15](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013903.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**413 TCs** (Main)<br>TC-013350 → TD-TC-013350.json<br>TC-013351 → TD-TC-013351.json<br>TC-013352 → TD-TC-013352.json<br>TC-013353 → TD-TC-013353.json<br>TC-013354 → TD-TC-013354.json<br>TC-013355 → TD-TC-013355.json<br>TC-013356 → TD-TC-013356.json<br>TC-013357 → TD-TC-013357.json<br>TC-013358 → TD-TC-013358.json<br>TC-013359 → TD-TC-013359.json<br>TC-013360 → TD-TC-013360.json<br>TC-013365 → TD-TC-013365.json<br>TC-013366 → TD-TC-013366.json<br>TC-013367 → TD-TC-013367.json<br>TC-013368 → TD-TC-013368.json<br>TC-013369 → TD-TC-013369.step1.purchase.json, TD-TC-013369.step2.reversal.json<br>TC-013370 → TD-TC-013370.step1.purchase.json, TD-TC-013370.step2.timeout-reversal.json<br>TC-013373 → TD-TC-013373.step1.purchase.json, TD-TC-013373.step2.timeout-reversal.json<br>TC-013374 → TD-TC-013374.step1.purchase.json, TD-TC-013374.step2.timeout-reversal.json<br>TC-013375 → TD-TC-013375.step1.purchase.json, TD-TC-013375.step2.timeout-reversal.json, TD-TC-013375.step3.timeout-reversal.json, TD-TC-013375.step4.timeout-reversal.json<br>TC-013376 → TD-TC-013376.step1.purchase.json, TD-TC-013376.step2.reversal.json, TD-TC-013376.step3.totals.json<br>TC-013377 → TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json<br>TC-013378 → TD-TC-013378.json<br>TC-013379 → TD-TC-013379.json<br>TC-013380 → TD-TC-013380.json<br>TC-013381 → TD-TC-013381.json<br>TC-013382 → TD-TC-013382.json<br>TC-013383 → TD-TC-013383.json<br>TC-013384 → TD-TC-013384.json<br>TC-013385 → TD-TC-013385.json<br>TC-013386 → TD-TC-013386.json<br>TC-013387 → TD-TC-013387.json<br>TC-013388 → TD-TC-013388.json<br>TC-013389 → TD-TC-013389.json<br>TC-013390 → TD-TC-013390.json<br>TC-013391 → TD-TC-013391.json<br>TC-013392 → TD-TC-013392.json<br>TC-013393 → TD-TC-013393.json<br>TC-013394 → TD-TC-013394.json<br>TC-013395 → TD-TC-013395.json<br>TC-013396 → TD-TC-013396.json<br>TC-013397 → TD-TC-013397.json<br>TC-013402 → TD-TC-013402.json<br>TC-013403 → TD-TC-013403.json<br>TC-013404 → TD-TC-013404.json<br>TC-013405 → TD-TC-013405.json<br>TC-013406 → TD-TC-013406.json<br>TC-013407 → TD-TC-013407.step1.purchase.json, TD-TC-013407.step2.reversal.json<br>TC-013408 → TD-TC-013408.step1.purchase.json, TD-TC-013408.step2.timeout-reversal.json<br>TC-013411 → TD-TC-013411.step1.purchase.json, TD-TC-013411.step2.timeout-reversal.json<br>TC-013412 → TD-TC-013412.step1.purchase.json, TD-TC-013412.step2.timeout-reversal.json<br>TC-013413 → TD-TC-013413.step1.purchase.json, TD-TC-013413.step2.timeout-reversal.json, TD-TC-013413.step3.timeout-reversal.json, TD-TC-013413.step4.timeout-reversal.json<br>TC-013414 → TD-TC-013414.step1.purchase.json, TD-TC-013414.step2.reversal.json, TD-TC-013414.step3.totals.json<br>TC-013415 → TD-TC-013415.step1.purchase.json, TD-TC-013415.step2.totals.json<br>TC-013416 → TD-TC-013416.json<br>TC-013417 → TD-TC-013417.json<br>TC-013418 → TD-TC-013418.json<br>TC-013419 → TD-TC-013419.json<br>TC-013420 → TD-TC-013420.json<br>TC-013421 → TD-TC-013421.json<br>TC-013422 → TD-TC-013422.step1.purchase.json, TD-TC-013422.step2.reversal.json<br>TC-013423 → TD-TC-013423.step1.purchase.json, TD-TC-013423.step2.reversal.json<br>TC-013424 → TD-TC-013424.json<br>TC-013425 → TD-TC-013425.json<br>TC-013426 → TD-TC-013426.json<br>TC-013427 → TD-TC-013427.json<br>TC-013429 → TD-TC-013429.json<br>TC-013430 → TD-TC-013430.json<br>TC-013431 → TD-TC-013431.json<br>TC-013432 → TD-TC-013432.json<br>TC-013439 → TD-TC-013439.json<br>TC-013441 → TD-TC-013441.json<br>TC-013442 → TD-TC-013442.json<br>TC-013443 → TD-TC-013443.step1.purchase.json, TD-TC-013443.step2.reversal.json<br>TC-013444 → TD-TC-013444.step1.purchase.json, TD-TC-013444.step2.timeout-reversal.json<br>TC-013447 → TD-TC-013447.step1.purchase.json, TD-TC-013447.step2.timeout-reversal.json<br>TC-013448 → TD-TC-013448.step1.purchase.json, TD-TC-013448.step2.timeout-reversal.json<br>TC-013449 → TD-TC-013449.step1.purchase.json, TD-TC-013449.step2.timeout-reversal.json, TD-TC-013449.step3.timeout-reversal.json, TD-TC-013449.step4.timeout-reversal.json<br>TC-013450 → TD-TC-013450.step1.purchase.json, TD-TC-013450.step2.reversal.json, TD-TC-013450.step3.totals.json<br>TC-013451 → TD-TC-013451.step1.purchase.json, TD-TC-013451.step2.totals.json<br>TC-013452 → TD-TC-013452.json<br>TC-013453 → TD-TC-013453.json<br>TC-013454 → TD-TC-013454.json<br>TC-013455 → TD-TC-013455.json<br>TC-013456 → TD-TC-013456.json<br>TC-013457 → TD-TC-013457.json<br>TC-013458 → TD-TC-013458.json<br>TC-013461 → TD-TC-013461.json<br>TC-013463 → TD-TC-013463.json<br>TC-013464 → TD-TC-013464.json<br>TC-013465 → TD-TC-013465.json<br>TC-013466 → TD-TC-013466.json<br>TC-013467 → TD-TC-013467.json<br>TC-013469 → TD-TC-013469.json<br>TC-013470 → TD-TC-013470.json<br>TC-013471 → TD-TC-013471.json<br>TC-013472 → TD-TC-013472.json<br>TC-013479 → TD-TC-013479.json<br>TC-013481 → TD-TC-013481.json<br>TC-013482 → TD-TC-013482.json<br>TC-013483 → TD-TC-013483.step1.purchase.json, TD-TC-013483.step2.reversal.json<br>TC-013484 → TD-TC-013484.step1.purchase.json, TD-TC-013484.step2.timeout-reversal.json<br>TC-013487 → TD-TC-013487.step1.purchase.json, TD-TC-013487.step2.timeout-reversal.json<br>TC-013488 → TD-TC-013488.step1.purchase.json, TD-TC-013488.step2.timeout-reversal.json<br>TC-013489 → TD-TC-013489.step1.purchase.json, TD-TC-013489.step2.timeout-reversal.json, TD-TC-013489.step3.timeout-reversal.json, TD-TC-013489.step4.timeout-reversal.json<br>TC-013490 → TD-TC-013490.step1.purchase.json, TD-TC-013490.step2.reversal.json, TD-TC-013490.step3.totals.json<br>TC-013491 → TD-TC-013491.step1.purchase.json, TD-TC-013491.step2.totals.json<br>TC-013492 → TD-TC-013492.json<br>TC-013493 → TD-TC-013493.json<br>TC-013494 → TD-TC-013494.json<br>TC-013495 → TD-TC-013495.json<br>TC-013496 → TD-TC-013496.json<br>TC-013497 → TD-TC-013497.json<br>TC-013498 → TD-TC-013498.json<br>TC-013499 → TD-TC-013499.json<br>TC-013500 → TD-TC-013500.json<br>TC-013502 → TD-TC-013502.json<br>TC-013503 → TD-TC-013503.json<br>TC-013504 → TD-TC-013504.json<br>TC-013505 → TD-TC-013505.json<br>TC-013512 → TD-TC-013512.json<br>TC-013514 → TD-TC-013514.json<br>TC-013515 → TD-TC-013515.json<br>TC-013516 → TD-TC-013516.step1.purchase.json, TD-TC-013516.step2.reversal.json<br>TC-013517 → TD-TC-013517.step1.purchase.json, TD-TC-013517.step2.timeout-reversal.json<br>TC-013520 → TD-TC-013520.step1.purchase.json, TD-TC-013520.step2.timeout-reversal.json<br>TC-013521 → TD-TC-013521.step1.purchase.json, TD-TC-013521.step2.timeout-reversal.json<br>TC-013522 → TD-TC-013522.step1.purchase.json, TD-TC-013522.step2.timeout-reversal.json, TD-TC-013522.step3.timeout-reversal.json, TD-TC-013522.step4.timeout-reversal.json<br>TC-013523 → TD-TC-013523.step1.purchase.json, TD-TC-013523.step2.reversal.json, TD-TC-013523.step3.totals.json<br>TC-013524 → TD-TC-013524.step1.purchase.json, TD-TC-013524.step2.totals.json<br>TC-013525 → TD-TC-013525.json<br>TC-013526 → TD-TC-013526.json<br>TC-013527 → TD-TC-013527.json<br>TC-013528 → TD-TC-013528.json<br>TC-013529 → TD-TC-013529.json<br>TC-013531 → TD-TC-013531.json<br>TC-013532 → TD-TC-013532.json<br>TC-013533 → TD-TC-013533.json<br>TC-013534 → TD-TC-013534.json<br>TC-013536 → TD-TC-013536.json<br>TC-013537 → TD-TC-013537.json<br>TC-013538 → TD-TC-013538.json<br>TC-013539 → TD-TC-013539.json<br>TC-013546 → TD-TC-013546.json<br>TC-013548 → TD-TC-013548.json<br>TC-013549 → TD-TC-013549.json<br>TC-013550 → TD-TC-013550.step1.purchase.json, TD-TC-013550.step2.reversal.json<br>TC-013551 → TD-TC-013551.step1.purchase.json, TD-TC-013551.step2.timeout-reversal.json<br>TC-013554 → TD-TC-013554.step1.purchase.json, TD-TC-013554.step2.timeout-reversal.json<br>TC-013555 → TD-TC-013555.step1.purchase.json, TD-TC-013555.step2.timeout-reversal.json<br>TC-013556 → TD-TC-013556.step1.purchase.json, TD-TC-013556.step2.timeout-reversal.json, TD-TC-013556.step3.timeout-reversal.json, TD-TC-013556.step4.timeout-reversal.json<br>TC-013557 → TD-TC-013557.step1.purchase.json, TD-TC-013557.step2.reversal.json, TD-TC-013557.step3.totals.json<br>TC-013558 → TD-TC-013558.step1.purchase.json, TD-TC-013558.step2.totals.json<br>TC-013559 → TD-TC-013559.json<br>TC-013560 → TD-TC-013560.json<br>TC-013561 → TD-TC-013561.json<br>TC-013562 → TD-TC-013562.json<br>TC-013563 → TD-TC-013563.json<br>TC-013565 → TD-TC-013565.step1.purchase.json, TD-TC-013565.step2.reversal.json<br>TC-013566 → TD-TC-013566.json<br>TC-013567 → TD-TC-013567.json<br>TC-013568 → TD-TC-013568.json<br>TC-013569 → TD-TC-013569.json<br>TC-013571 → TD-TC-013571.json<br>TC-013572 → TD-TC-013572.json<br>TC-013573 → TD-TC-013573.json<br>TC-013574 → TD-TC-013574.json<br>TC-013581 → TD-TC-013581.json<br>TC-013582 → TD-TC-013582.json<br>TC-013583 → TD-TC-013583.step1.purchase.json, TD-TC-013583.step2.reversal.json<br>TC-013584 → TD-TC-013584.step1.purchase.json, TD-TC-013584.step2.timeout-reversal.json<br>TC-013587 → TD-TC-013587.step1.purchase.json, TD-TC-013587.step2.timeout-reversal.json<br>TC-013588 → TD-TC-013588.step1.purchase.json, TD-TC-013588.step2.timeout-reversal.json<br>TC-013589 → TD-TC-013589.step1.purchase.json, TD-TC-013589.step2.timeout-reversal.json, TD-TC-013589.step3.timeout-reversal.json, TD-TC-013589.step4.timeout-reversal.json<br>TC-013590 → TD-TC-013590.step1.purchase.json, TD-TC-013590.step2.reversal.json, TD-TC-013590.step3.totals.json<br>TC-013591 → TD-TC-013591.step1.purchase.json, TD-TC-013591.step2.totals.json<br>TC-013592 → TD-TC-013592.json<br>TC-013593 → TD-TC-013593.json<br>TC-013595 → TD-TC-013595.json<br>TC-013596 → TD-TC-013596.json<br>TC-013597 → TD-TC-013597.json<br>TC-013598 → TD-TC-013598.json<br>TC-013599 → TD-TC-013599.json<br>TC-013600 → TD-TC-013600.json<br>TC-013601 → TD-TC-013601.json<br>TC-013602 → TD-TC-013602.json<br>TC-013604 → TD-TC-013604.json<br>TC-013605 → TD-TC-013605.json<br>TC-013606 → TD-TC-013606.json<br>TC-013607 → TD-TC-013607.json<br>TC-013614 → TD-TC-013614.json<br>TC-013616 → TD-TC-013616.json<br>TC-013617 → TD-TC-013617.json<br>TC-013618 → TD-TC-013618.step1.purchase.json, TD-TC-013618.step2.reversal.json<br>TC-013619 → TD-TC-013619.step1.purchase.json, TD-TC-013619.step2.timeout-reversal.json<br>TC-013622 → TD-TC-013622.step1.purchase.json, TD-TC-013622.step2.timeout-reversal.json<br>TC-013623 → TD-TC-013623.step1.purchase.json, TD-TC-013623.step2.timeout-reversal.json<br>TC-013624 → TD-TC-013624.step1.purchase.json, TD-TC-013624.step2.timeout-reversal.json, TD-TC-013624.step3.timeout-reversal.json, TD-TC-013624.step4.timeout-reversal.json<br>TC-013625 → TD-TC-013625.step1.purchase.json, TD-TC-013625.step2.reversal.json, TD-TC-013625.step3.totals.json<br>TC-013626 → TD-TC-013626.step1.purchase.json, TD-TC-013626.step2.totals.json<br>TC-013627 → TD-TC-013627.json<br>TC-013628 → TD-TC-013628.json<br>TC-013629 → TD-TC-013629.json<br>TC-013630 → TD-TC-013630.json<br>TC-013631 → TD-TC-013631.json<br>TC-013632 → TD-TC-013632.json<br>TC-013633 → TD-TC-013633.json<br>TC-013636 → TD-TC-013636.step1.auth-only.json, TD-TC-013636.step2.completion.json<br>TC-013637 → TD-TC-013637.step1.auth-only.json, TD-TC-013637.step2.completion.json, TD-TC-013637.step3.reversal.json<br>TC-013638 → TD-TC-013638.step1.auth-only.json, TD-TC-013638.step2.completion.json, TD-TC-013638.step3.timeout-reversal.json<br>TC-013639 → TD-TC-013639.step1.auth-only.json, TD-TC-013639.step2.completion.json<br>TC-013640 → TD-TC-013640.step1.auth-only.json, TD-TC-013640.step2.completion.json<br>TC-013641 → TD-TC-013641.step1.auth-only.json, TD-TC-013641.step2.completion.json<br>TC-013642 → TD-TC-013642.step1.auth-only.json, TD-TC-013642.step2.completion.json<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json<br>TC-013644 → TD-TC-013644.step1.auth-only.json, TD-TC-013644.step2.totals.json<br>TC-013645 → TD-TC-013645.json<br>TC-013648 → TD-TC-013648.json<br>TC-013649 → TD-TC-013649.json<br>TC-013652 → TD-TC-013652.step1.auth-only.json, TD-TC-013652.step2.completion.json<br>TC-013653 → TD-TC-013653.step1.auth-only.json, TD-TC-013653.step2.completion.json, TD-TC-013653.step3.reversal.json<br>TC-013654 → TD-TC-013654.step1.auth-only.json, TD-TC-013654.step2.completion.json, TD-TC-013654.step3.timeout-reversal.json<br>TC-013655 → TD-TC-013655.step1.auth-only.json, TD-TC-013655.step2.completion.json<br>TC-013656 → TD-TC-013656.step1.auth-only.json, TD-TC-013656.step2.completion.json<br>TC-013657 → TD-TC-013657.step1.auth-only.json, TD-TC-013657.step2.completion.json<br>TC-013658 → TD-TC-013658.step1.auth-only.json, TD-TC-013658.step2.completion.json<br>TC-013659 → TD-TC-013659.step1.auth-only.json, TD-TC-013659.step2.completion.json, TD-TC-013659.step3.totals.json<br>TC-013660 → TD-TC-013660.step1.auth-only.json, TD-TC-013660.step2.totals.json<br>TC-013661 → TD-TC-013661.json<br>TC-013664 → TD-TC-013664.step1.auth-only.json, TD-TC-013664.step2.completion.json<br>TC-013665 → TD-TC-013665.step1.auth-only.json, TD-TC-013665.step2.completion.json<br>TC-013666 → TD-TC-013666.json<br>TC-013667 → TD-TC-013667.json<br>TC-013670 → TD-TC-013670.step1.auth-only.json, TD-TC-013670.step2.completion.json<br>TC-013671 → TD-TC-013671.step1.auth-only.json, TD-TC-013671.step2.completion.json, TD-TC-013671.step3.reversal.json<br>TC-013672 → TD-TC-013672.step1.auth-only.json, TD-TC-013672.step2.completion.json, TD-TC-013672.step3.timeout-reversal.json<br>TC-013673 → TD-TC-013673.step1.auth-only.json, TD-TC-013673.step2.completion.json<br>TC-013674 → TD-TC-013674.step1.auth-only.json, TD-TC-013674.step2.completion.json<br>TC-013675 → TD-TC-013675.step1.auth-only.json, TD-TC-013675.step2.completion.json, TD-TC-013675.step3.totals.json<br>TC-013676 → TD-TC-013676.step1.auth-only.json, TD-TC-013676.step2.totals.json<br>TC-013679 → TD-TC-013679.json<br>TC-013680 → TD-TC-013680.json<br>TC-013683 → TD-TC-013683.step1.auth-only.json, TD-TC-013683.step2.completion.json<br>TC-013684 → TD-TC-013684.step1.auth-only.json, TD-TC-013684.step2.completion.json, TD-TC-013684.step3.reversal.json<br>TC-013685 → TD-TC-013685.step1.auth-only.json, TD-TC-013685.step2.completion.json, TD-TC-013685.step3.timeout-reversal.json<br>TC-013686 → TD-TC-013686.step1.auth-only.json, TD-TC-013686.step2.completion.json<br>TC-013687 → TD-TC-013687.step1.auth-only.json, TD-TC-013687.step2.completion.json<br>TC-013688 → TD-TC-013688.step1.auth-only.json, TD-TC-013688.step2.completion.json, TD-TC-013688.step3.totals.json<br>TC-013689 → TD-TC-013689.step1.auth-only.json, TD-TC-013689.step2.totals.json<br>TC-013692 → TD-TC-013692.json<br>TC-013693 → TD-TC-013693.json<br>TC-013696 → TD-TC-013696.step1.auth-only.json, TD-TC-013696.step2.completion.json<br>TC-013697 → TD-TC-013697.step1.auth-only.json, TD-TC-013697.step2.completion.json, TD-TC-013697.step3.reversal.json<br>TC-013698 → TD-TC-013698.step1.auth-only.json, TD-TC-013698.step2.completion.json, TD-TC-013698.step3.timeout-reversal.json<br>TC-013699 → TD-TC-013699.step1.auth-only.json, TD-TC-013699.step2.completion.json<br>TC-013700 → TD-TC-013700.step1.auth-only.json, TD-TC-013700.step2.completion.json<br>TC-013701 → TD-TC-013701.step1.auth-only.json, TD-TC-013701.step2.completion.json, TD-TC-013701.step3.totals.json<br>TC-013702 → TD-TC-013702.step1.auth-only.json, TD-TC-013702.step2.totals.json<br>TC-013705 → TD-TC-013705.json<br>TC-013706 → TD-TC-013706.json<br>TC-013709 → TD-TC-013709.step1.auth-only.json, TD-TC-013709.step2.completion.json<br>TC-013710 → TD-TC-013710.step1.auth-only.json, TD-TC-013710.step2.completion.json, TD-TC-013710.step3.reversal.json<br>TC-013711 → TD-TC-013711.step1.auth-only.json, TD-TC-013711.step2.completion.json, TD-TC-013711.step3.timeout-reversal.json<br>TC-013712 → TD-TC-013712.step1.auth-only.json, TD-TC-013712.step2.completion.json<br>TC-013713 → TD-TC-013713.step1.auth-only.json, TD-TC-013713.step2.completion.json<br>TC-013714 → TD-TC-013714.step1.auth-only.json, TD-TC-013714.step2.completion.json, TD-TC-013714.step3.totals.json<br>TC-013715 → TD-TC-013715.step1.auth-only.json, TD-TC-013715.step2.totals.json<br>TC-013718 → TD-TC-013718.json<br>TC-013719 → TD-TC-013719.json<br>TC-013722 → TD-TC-013722.step1.auth-only.json, TD-TC-013722.step2.completion.json<br>TC-013723 → TD-TC-013723.step1.auth-only.json, TD-TC-013723.step2.completion.json, TD-TC-013723.step3.reversal.json<br>TC-013724 → TD-TC-013724.step1.auth-only.json, TD-TC-013724.step2.completion.json, TD-TC-013724.step3.timeout-reversal.json<br>TC-013725 → TD-TC-013725.step1.auth-only.json, TD-TC-013725.step2.completion.json<br>TC-013726 → TD-TC-013726.step1.auth-only.json, TD-TC-013726.step2.completion.json<br>TC-013727 → TD-TC-013727.step1.auth-only.json, TD-TC-013727.step2.completion.json, TD-TC-013727.step3.totals.json<br>TC-013728 → TD-TC-013728.step1.auth-only.json, TD-TC-013728.step2.totals.json<br>TC-013731 → TD-TC-013731.json<br>TC-013732 → TD-TC-013732.json<br>TC-013735 → TD-TC-013735.step1.auth-only.json, TD-TC-013735.step2.completion.json<br>TC-013736 → TD-TC-013736.step1.auth-only.json, TD-TC-013736.step2.completion.json, TD-TC-013736.step3.reversal.json<br>TC-013737 → TD-TC-013737.step1.auth-only.json, TD-TC-013737.step2.completion.json, TD-TC-013737.step3.timeout-reversal.json<br>TC-013738 → TD-TC-013738.step1.auth-only.json, TD-TC-013738.step2.completion.json<br>TC-013739 → TD-TC-013739.step1.auth-only.json, TD-TC-013739.step2.completion.json<br>TC-013740 → TD-TC-013740.step1.auth-only.json, TD-TC-013740.step2.completion.json, TD-TC-013740.step3.totals.json<br>TC-013741 → TD-TC-013741.step1.auth-only.json, TD-TC-013741.step2.totals.json<br>TC-013744 → TD-TC-013744.json<br>TC-013745 → TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json<br>TC-013746 → TD-TC-013746.json<br>TC-013748 → TD-TC-013748.json<br>TC-013749 → TD-TC-013749.step1.return.json, TD-TC-013749.step2.totals.json<br>TC-013750 → TD-TC-013750.json<br>TC-013752 → TD-TC-013752.json<br>TC-013753 → TD-TC-013753.step1.return.json, TD-TC-013753.step2.totals.json<br>TC-013755 → TD-TC-013755.json<br>TC-013756 → TD-TC-013756.step1.return.json, TD-TC-013756.step2.totals.json<br>TC-013758 → TD-TC-013758.json<br>TC-013759 → TD-TC-013759.step1.return.json, TD-TC-013759.step2.totals.json<br>TC-013761 → TD-TC-013761.json<br>TC-013762 → TD-TC-013762.step1.return.json, TD-TC-013762.step2.totals.json<br>TC-013764 → TD-TC-013764.json<br>TC-013765 → TD-TC-013765.step1.return.json, TD-TC-013765.step2.totals.json<br>TC-013767 → TD-TC-013767.json<br>TC-013768 → TD-TC-013768.step1.return.json, TD-TC-013768.step2.totals.json<br>TC-013770 → TD-TC-013770.json<br>TC-013771 → TD-TC-013771.json<br>TC-013772 → TD-TC-013772.json<br>TC-013773 → TD-TC-013773.json<br>TC-013774 → TD-TC-013774.json<br>TC-013775 → TD-TC-013775.json<br>TC-013776 → TD-TC-013776.json<br>TC-013777 → TD-TC-013777.json<br>TC-013780 → TD-TC-013780.json<br>TC-013783 → TD-TC-013783.json<br>TC-013787 → TD-TC-013787.json<br>TC-013790 → TD-TC-013790.json<br>TC-013793 → TD-TC-013793.json<br>TC-013796 → TD-TC-013796.json<br>TC-013799 → TD-TC-013799.json<br>TC-013800 → TD-TC-013800.json<br>TC-013802 → TD-TC-013802.json<br>TC-013803 → TD-TC-013803.json<br>TC-013805 → TD-TC-013805.json<br>TC-013806 → TD-TC-013806.json<br>TC-013808 → TD-TC-013808.json<br>TC-013809 → TD-TC-013809.json<br>TC-013811 → TD-TC-013811.json<br>TC-013812 → TD-TC-013812.json<br>TC-013814 → TD-TC-013814.json<br>TC-013815 → TD-TC-013815.json<br>TC-013817 → TD-TC-013817.json<br>TC-013818 → TD-TC-013818.json<br>TC-013820 → TD-TC-013820.json<br>TC-013821 → TD-TC-013821.json<br>TC-013822 → TD-TC-013822.json<br>TC-013823 → TD-TC-013823.json<br>TC-013824 → TD-TC-013824.json<br>TC-013825 → TD-TC-013825.json<br>TC-013826 → TD-TC-013826.json<br>TC-013827 → TD-TC-013827.json<br>TC-013829 → TD-TC-013829.json<br>TC-013831 → TD-TC-013831.json<br>TC-013834 → TD-TC-013834.json<br>TC-013836 → TD-TC-013836.json<br>TC-013838 → TD-TC-013838.json<br>TC-013839 → TD-TC-013839.json<br>TC-013840 → TD-TC-013840.step1.auth-only.json, TD-TC-013840.step2.completion.json<br>TC-013841 → TD-TC-013841.step1.auth-only.json, TD-TC-013841.step2.completion.json<br>TC-013842 → TD-TC-013842.step1.auth-only.json, TD-TC-013842.step2.completion.json<br>TC-013843 → TD-TC-013843.step1.auth-only.json, TD-TC-013843.step2.completion.json<br>TC-013844 → TD-TC-013844.step1.auth-only.json, TD-TC-013844.step2.completion.json<br>TC-013846 → TD-TC-013846.json<br>TC-013847 → TD-TC-013847.json<br>TC-013848 → TD-TC-013848.step1.auth-only.json, TD-TC-013848.step2.completion.json<br>TC-013849 → TD-TC-013849.step1.auth-only.json, TD-TC-013849.step2.completion.json<br>TC-013850 → TD-TC-013850.step1.auth-only.json, TD-TC-013850.step2.completion.json<br>TC-013851 → TD-TC-013851.step1.auth-only.json, TD-TC-013851.step2.completion.json<br>TC-013852 → TD-TC-013852.step1.auth-only.json, TD-TC-013852.step2.completion.json<br>TC-013854 → TD-TC-013854.step1.auth-only.json, TD-TC-013854.step2.completion.json<br>TC-013855 → TD-TC-013855.step1.auth-only.json, TD-TC-013855.step2.completion.json<br>TC-013856 → TD-TC-013856.json<br>TC-013857 → TD-TC-013857.json<br>TC-013858 → TD-TC-013858.step1.auth-only.json, TD-TC-013858.step2.completion.json<br>TC-013859 → TD-TC-013859.step1.auth-only.json, TD-TC-013859.step2.completion.json<br>TC-013860 → TD-TC-013860.step1.auth-only.json, TD-TC-013860.step2.completion.json<br>TC-013862 → TD-TC-013862.json<br>TC-013863 → TD-TC-013863.json<br>TC-013864 → TD-TC-013864.step1.auth-only.json, TD-TC-013864.step2.completion.json<br>TC-013865 → TD-TC-013865.step1.auth-only.json, TD-TC-013865.step2.completion.json<br>TC-013866 → TD-TC-013866.step1.auth-only.json, TD-TC-013866.step2.completion.json<br>TC-013868 → TD-TC-013868.json<br>TC-013869 → TD-TC-013869.json<br>TC-013870 → TD-TC-013870.step1.auth-only.json, TD-TC-013870.step2.completion.json<br>TC-013871 → TD-TC-013871.step1.auth-only.json, TD-TC-013871.step2.completion.json<br>TC-013872 → TD-TC-013872.step1.auth-only.json, TD-TC-013872.step2.completion.json<br>TC-013874 → TD-TC-013874.json<br>TC-013875 → TD-TC-013875.json<br>TC-013890 → TD-TC-013890.json<br>TC-013905 → TD-TC-013905.json<br>TC-013906 → TD-TC-013906.json<br>TC-013907 → TD-TC-013907.json<br>TC-013908 → TD-TC-013908.json<br>TC-013909 → TD-TC-013909.json<br>TC-013910 → TD-TC-013910.json<br>TC-013911 → TD-TC-013911.json<br>TC-013912 → TD-TC-013912.json<br>TC-013913 → TD-TC-013913.json<br>TC-013914 → TD-TC-013914.json<br>TC-013915 → TD-TC-013915.json<br>TC-013916 → TD-TC-013916.json<br>TC-013917 → TD-TC-013917.json<br>TC-013918 → TD-TC-013918.json<br>TC-013919 → TD-TC-013919.json<br>TC-013920 → TD-TC-013920.json<br>TC-013921 → TD-TC-013921.json<br>TC-013922 → TD-TC-013922.json<br>TC-013923 → TD-TC-013923.json<br>TC-013924 → TD-TC-013924.json<br>TC-013925 → TD-TC-013925.json<br>TC-013926 → TD-TC-013926.json<br>TC-013927 → TD-TC-013927.json<br>… and 13 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0080' has Card Type '080', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-013349.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013350** (BR4_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-013350.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080` ⚠️<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `051`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `006` **Currency Code**: Length = **`003`**, Data = **`840`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0080' has Card Type '080', not 020 (Credit). ⚠️<br>• **Actual** = `0080` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-013350.json line 10](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013350.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-013377 → TD-TC-013377.step1.purchase.json, TD-TC-013377.step2.totals.json<br>TC-013415 → TD-TC-013415.step1.purchase.json, TD-TC-013415.step2.totals.json<br>TC-013451 → TD-TC-013451.step1.purchase.json, TD-TC-013451.step2.totals.json<br>TC-013491 → TD-TC-013491.step1.purchase.json, TD-TC-013491.step2.totals.json<br>TC-013524 → TD-TC-013524.step1.purchase.json, TD-TC-013524.step2.totals.json<br>TC-013558 → TD-TC-013558.step1.purchase.json, TD-TC-013558.step2.totals.json<br>TC-013591 → TD-TC-013591.step1.purchase.json, TD-TC-013591.step2.totals.json<br>TC-013626 → TD-TC-013626.step1.purchase.json, TD-TC-013626.step2.totals.json<br>TC-013643 → TD-TC-013643.step1.auth-only.json, TD-TC-013643.step2.completion.json, TD-TC-013643.step3.totals.json<br>TC-013644 → TD-TC-013644.step1.auth-only.json, TD-TC-013644.step2.totals.json<br>TC-013659 → TD-TC-013659.step1.auth-only.json, TD-TC-013659.step2.completion.json, TD-TC-013659.step3.totals.json<br>TC-013660 → TD-TC-013660.step1.auth-only.json, TD-TC-013660.step2.totals.json<br>TC-013675 → TD-TC-013675.step1.auth-only.json, TD-TC-013675.step2.completion.json, TD-TC-013675.step3.totals.json<br>TC-013676 → TD-TC-013676.step1.auth-only.json, TD-TC-013676.step2.totals.json<br>TC-013688 → TD-TC-013688.step1.auth-only.json, TD-TC-013688.step2.completion.json, TD-TC-013688.step3.totals.json<br>TC-013689 → TD-TC-013689.step1.auth-only.json, TD-TC-013689.step2.totals.json<br>TC-013701 → TD-TC-013701.step1.auth-only.json, TD-TC-013701.step2.completion.json, TD-TC-013701.step3.totals.json<br>TC-013702 → TD-TC-013702.step1.auth-only.json, TD-TC-013702.step2.totals.json<br>TC-013714 → TD-TC-013714.step1.auth-only.json, TD-TC-013714.step2.completion.json, TD-TC-013714.step3.totals.json<br>TC-013715 → TD-TC-013715.step1.auth-only.json, TD-TC-013715.step2.totals.json<br>TC-013727 → TD-TC-013727.step1.auth-only.json, TD-TC-013727.step2.completion.json, TD-TC-013727.step3.totals.json<br>TC-013728 → TD-TC-013728.step1.auth-only.json, TD-TC-013728.step2.totals.json<br>TC-013740 → TD-TC-013740.step1.auth-only.json, TD-TC-013740.step2.completion.json, TD-TC-013740.step3.totals.json<br>TC-013741 → TD-TC-013741.step1.auth-only.json, TD-TC-013741.step2.totals.json<br>TC-013745 → TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json<br>TC-013749 → TD-TC-013749.step1.return.json, TD-TC-013749.step2.totals.json<br>TC-013753 → TD-TC-013753.step1.return.json, TD-TC-013753.step2.totals.json<br>TC-013756 → TD-TC-013756.step1.return.json, TD-TC-013756.step2.totals.json<br>TC-013759 → TD-TC-013759.step1.return.json, TD-TC-013759.step2.totals.json<br>TC-013762 → TD-TC-013762.step1.return.json, TD-TC-013762.step2.totals.json<br>TC-013765 → TD-TC-013765.step1.return.json, TD-TC-013765.step2.totals.json<br>TC-013768 → TD-TC-013768.step1.return.json, TD-TC-013768.step2.totals.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013377** (BR4_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-013377.step1.purchase.json`, `TD-TC-013377.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-013377.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560959619588161`**<br>• **Card Discretionary Block Data** = **`28102013944428791412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013377.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`E5KR90P9`**<br>• **Software Version** = **`DXK6F49O`**<br>• **Firmware Version** = **`9OGNY0QU`**<br>• **Sequence Number** = **`133772`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-013377.step2.totals.json line 20](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-013461 → TD-TC-013461.json<br>TC-013910 → TD-TC-013910.json<br>TC-013924 → TD-TC-013924.json<br>TC-013935 → TD-TC-013935.json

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
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013461** (BR4_TS3_TC36)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-013461.json`, status `requires_review`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `080`<br>• **Account Number** = **`5564556257447704`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`134611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-013461.json line 23](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013461.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013595 → TD-TC-013595.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013595** (BR4_TS7_TC28)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013595.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560893600980923`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`135951`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `078`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`071Y`** ⚠️<br>• Table `056` **Stored Credentials Transaction Additional Data**: Length = **`008`**, Data = **`0904C101`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049, 056` ⚠️<br>• **Expected** = Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Corrected version.** Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').<br><br>**Check by hand:** step 1, [TD-TC-013595.json line 58](<../../../../30_11_11_full_run/mastercard_fleet/test_data/TD-TC-013595.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-013876 → TD-TC-013876.json<br>TC-013881 → TD-TC-013881.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013460.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013876** (BR4_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-013876.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5569917768464122`**<br>• **Card Discretionary Block Data** = **`30082012640510686212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 500](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L500>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-013369 → TD-TC-013369.step1.purchase.json, TD-TC-013369.step2.reversal.json<br>TC-013370 → TD-TC-013370.step1.purchase.json, TD-TC-013370.step2.timeout-reversal.json<br>TC-013371 → TD-TC-013371.step1.purchase.json, TD-TC-013371.step2.timeout-reversal.json, TD-TC-013371.step3.timeout-reversal.json<br>TC-013373 → TD-TC-013373.step1.purchase.json, TD-TC-013373.step2.timeout-reversal.json<br>TC-013374 → TD-TC-013374.step1.purchase.json, TD-TC-013374.step2.timeout-reversal.json<br>TC-013375 → TD-TC-013375.step1.purchase.json, TD-TC-013375.step2.timeout-reversal.json, TD-TC-013375.step3.timeout-reversal.json, TD-TC-013375.step4.timeout-reversal.json<br>TC-013376 → TD-TC-013376.step1.purchase.json, TD-TC-013376.step2.reversal.json, TD-TC-013376.step3.totals.json<br>TC-013407 → TD-TC-013407.step1.purchase.json, TD-TC-013407.step2.reversal.json<br>TC-013408 → TD-TC-013408.step1.purchase.json, TD-TC-013408.step2.timeout-reversal.json<br>TC-013409 → TD-TC-013409.step1.purchase.json, TD-TC-013409.step2.timeout-reversal.json, TD-TC-013409.step3.timeout-reversal.json<br>TC-013411 → TD-TC-013411.step1.purchase.json, TD-TC-013411.step2.timeout-reversal.json<br>TC-013412 → TD-TC-013412.step1.purchase.json, TD-TC-013412.step2.timeout-reversal.json<br>TC-013413 → TD-TC-013413.step1.purchase.json, TD-TC-013413.step2.timeout-reversal.json, TD-TC-013413.step3.timeout-reversal.json, TD-TC-013413.step4.timeout-reversal.json<br>TC-013414 → TD-TC-013414.step1.purchase.json, TD-TC-013414.step2.reversal.json, TD-TC-013414.step3.totals.json<br>TC-013422 → TD-TC-013422.step1.purchase.json, TD-TC-013422.step2.reversal.json<br>TC-013423 → TD-TC-013423.step1.purchase.json, TD-TC-013423.step2.reversal.json<br>TC-013443 → TD-TC-013443.step1.purchase.json, TD-TC-013443.step2.reversal.json<br>TC-013444 → TD-TC-013444.step1.purchase.json, TD-TC-013444.step2.timeout-reversal.json<br>TC-013445 → TD-TC-013445.step1.purchase.json, TD-TC-013445.step2.timeout-reversal.json, TD-TC-013445.step3.timeout-reversal.json<br>TC-013447 → TD-TC-013447.step1.purchase.json, TD-TC-013447.step2.timeout-reversal.json<br>TC-013448 → TD-TC-013448.step1.purchase.json, TD-TC-013448.step2.timeout-reversal.json<br>TC-013449 → TD-TC-013449.step1.purchase.json, TD-TC-013449.step2.timeout-reversal.json, TD-TC-013449.step3.timeout-reversal.json, TD-TC-013449.step4.timeout-reversal.json<br>TC-013450 → TD-TC-013450.step1.purchase.json, TD-TC-013450.step2.reversal.json, TD-TC-013450.step3.totals.json<br>TC-013463 → TD-TC-013463.json<br>TC-013483 → TD-TC-013483.step1.purchase.json, TD-TC-013483.step2.reversal.json<br>TC-013484 → TD-TC-013484.step1.purchase.json, TD-TC-013484.step2.timeout-reversal.json<br>TC-013485 → TD-TC-013485.step1.purchase.json, TD-TC-013485.step2.timeout-reversal.json, TD-TC-013485.step3.timeout-reversal.json<br>TC-013487 → TD-TC-013487.step1.purchase.json, TD-TC-013487.step2.timeout-reversal.json<br>TC-013488 → TD-TC-013488.step1.purchase.json, TD-TC-013488.step2.timeout-reversal.json<br>TC-013489 → TD-TC-013489.step1.purchase.json, TD-TC-013489.step2.timeout-reversal.json, TD-TC-013489.step3.timeout-reversal.json, TD-TC-013489.step4.timeout-reversal.json<br>TC-013490 → TD-TC-013490.step1.purchase.json, TD-TC-013490.step2.reversal.json, TD-TC-013490.step3.totals.json<br>TC-013516 → TD-TC-013516.step1.purchase.json, TD-TC-013516.step2.reversal.json<br>TC-013517 → TD-TC-013517.step1.purchase.json, TD-TC-013517.step2.timeout-reversal.json<br>TC-013518 → TD-TC-013518.step1.purchase.json, TD-TC-013518.step2.timeout-reversal.json, TD-TC-013518.step3.timeout-reversal.json<br>TC-013520 → TD-TC-013520.step1.purchase.json, TD-TC-013520.step2.timeout-reversal.json<br>TC-013521 → TD-TC-013521.step1.purchase.json, TD-TC-013521.step2.timeout-reversal.json<br>TC-013522 → TD-TC-013522.step1.purchase.json, TD-TC-013522.step2.timeout-reversal.json, TD-TC-013522.step3.timeout-reversal.json, TD-TC-013522.step4.timeout-reversal.json<br>TC-013523 → TD-TC-013523.step1.purchase.json, TD-TC-013523.step2.reversal.json, TD-TC-013523.step3.totals.json<br>TC-013550 → TD-TC-013550.step1.purchase.json, TD-TC-013550.step2.reversal.json<br>TC-013551 → TD-TC-013551.step1.purchase.json, TD-TC-013551.step2.timeout-reversal.json<br>TC-013552 → TD-TC-013552.step1.purchase.json, TD-TC-013552.step2.timeout-reversal.json, TD-TC-013552.step3.timeout-reversal.json<br>TC-013554 → TD-TC-013554.step1.purchase.json, TD-TC-013554.step2.timeout-reversal.json<br>TC-013555 → TD-TC-013555.step1.purchase.json, TD-TC-013555.step2.timeout-reversal.json<br>TC-013556 → TD-TC-013556.step1.purchase.json, TD-TC-013556.step2.timeout-reversal.json, TD-TC-013556.step3.timeout-reversal.json, TD-TC-013556.step4.timeout-reversal.json<br>TC-013557 → TD-TC-013557.step1.purchase.json, TD-TC-013557.step2.reversal.json, TD-TC-013557.step3.totals.json<br>TC-013565 → TD-TC-013565.step1.purchase.json, TD-TC-013565.step2.reversal.json<br>TC-013583 → TD-TC-013583.step1.purchase.json, TD-TC-013583.step2.reversal.json<br>TC-013584 → TD-TC-013584.step1.purchase.json, TD-TC-013584.step2.timeout-reversal.json<br>TC-013585 → TD-TC-013585.step1.purchase.json, TD-TC-013585.step2.timeout-reversal.json, TD-TC-013585.step3.timeout-reversal.json<br>TC-013587 → TD-TC-013587.step1.purchase.json, TD-TC-013587.step2.timeout-reversal.json<br>TC-013588 → TD-TC-013588.step1.purchase.json, TD-TC-013588.step2.timeout-reversal.json<br>TC-013589 → TD-TC-013589.step1.purchase.json, TD-TC-013589.step2.timeout-reversal.json, TD-TC-013589.step3.timeout-reversal.json, TD-TC-013589.step4.timeout-reversal.json<br>TC-013590 → TD-TC-013590.step1.purchase.json, TD-TC-013590.step2.reversal.json, TD-TC-013590.step3.totals.json<br>TC-013618 → TD-TC-013618.step1.purchase.json, TD-TC-013618.step2.reversal.json<br>TC-013619 → TD-TC-013619.step1.purchase.json, TD-TC-013619.step2.timeout-reversal.json<br>TC-013620 → TD-TC-013620.step1.purchase.json, TD-TC-013620.step2.timeout-reversal.json, TD-TC-013620.step3.timeout-reversal.json<br>TC-013622 → TD-TC-013622.step1.purchase.json, TD-TC-013622.step2.timeout-reversal.json<br>TC-013623 → TD-TC-013623.step1.purchase.json, TD-TC-013623.step2.timeout-reversal.json<br>TC-013624 → TD-TC-013624.step1.purchase.json, TD-TC-013624.step2.timeout-reversal.json, TD-TC-013624.step3.timeout-reversal.json, TD-TC-013624.step4.timeout-reversal.json<br>TC-013625 → TD-TC-013625.step1.purchase.json, TD-TC-013625.step2.reversal.json, TD-TC-013625.step3.totals.json<br>TC-013637 → TD-TC-013637.step1.auth-only.json, TD-TC-013637.step2.completion.json, TD-TC-013637.step3.reversal.json<br>TC-013638 → TD-TC-013638.step1.auth-only.json, TD-TC-013638.step2.completion.json, TD-TC-013638.step3.timeout-reversal.json<br>TC-013653 → TD-TC-013653.step1.auth-only.json, TD-TC-013653.step2.completion.json, TD-TC-013653.step3.reversal.json<br>TC-013654 → TD-TC-013654.step1.auth-only.json, TD-TC-013654.step2.completion.json, TD-TC-013654.step3.timeout-reversal.json<br>TC-013671 → TD-TC-013671.step1.auth-only.json, TD-TC-013671.step2.completion.json, TD-TC-013671.step3.reversal.json<br>TC-013672 → TD-TC-013672.step1.auth-only.json, TD-TC-013672.step2.completion.json, TD-TC-013672.step3.timeout-reversal.json<br>TC-013684 → TD-TC-013684.step1.auth-only.json, TD-TC-013684.step2.completion.json, TD-TC-013684.step3.reversal.json<br>TC-013685 → TD-TC-013685.step1.auth-only.json, TD-TC-013685.step2.completion.json, TD-TC-013685.step3.timeout-reversal.json<br>TC-013697 → TD-TC-013697.step1.auth-only.json, TD-TC-013697.step2.completion.json, TD-TC-013697.step3.reversal.json<br>TC-013698 → TD-TC-013698.step1.auth-only.json, TD-TC-013698.step2.completion.json, TD-TC-013698.step3.timeout-reversal.json<br>TC-013710 → TD-TC-013710.step1.auth-only.json, TD-TC-013710.step2.completion.json, TD-TC-013710.step3.reversal.json<br>TC-013711 → TD-TC-013711.step1.auth-only.json, TD-TC-013711.step2.completion.json, TD-TC-013711.step3.timeout-reversal.json<br>TC-013723 → TD-TC-013723.step1.auth-only.json, TD-TC-013723.step2.completion.json, TD-TC-013723.step3.reversal.json<br>TC-013724 → TD-TC-013724.step1.auth-only.json, TD-TC-013724.step2.completion.json, TD-TC-013724.step3.timeout-reversal.json<br>TC-013736 → TD-TC-013736.step1.auth-only.json, TD-TC-013736.step2.completion.json, TD-TC-013736.step3.reversal.json<br>TC-013737 → TD-TC-013737.step1.auth-only.json, TD-TC-013737.step2.completion.json, TD-TC-013737.step3.timeout-reversal.json<br>TC-013744 → TD-TC-013744.json<br>TC-013745 → TD-TC-013745.step1.return.json, TD-TC-013745.step2.totals.json<br>TC-013746 → TD-TC-013746.json<br>TC-013748 → TD-TC-013748.json<br>TC-013749 → TD-TC-013749.step1.return.json, TD-TC-013749.step2.totals.json<br>TC-013750 → TD-TC-013750.json<br>TC-013752 → TD-TC-013752.json<br>TC-013753 → TD-TC-013753.step1.return.json, TD-TC-013753.step2.totals.json<br>TC-013755 → TD-TC-013755.json<br>TC-013756 → TD-TC-013756.step1.return.json, TD-TC-013756.step2.totals.json<br>TC-013758 → TD-TC-013758.json<br>TC-013759 → TD-TC-013759.step1.return.json, TD-TC-013759.step2.totals.json<br>TC-013761 → TD-TC-013761.json<br>TC-013762 → TD-TC-013762.step1.return.json, TD-TC-013762.step2.totals.json<br>TC-013764 → TD-TC-013764.json<br>TC-013765 → TD-TC-013765.step1.return.json, TD-TC-013765.step2.totals.json<br>TC-013767 → TD-TC-013767.json<br>TC-013768 → TD-TC-013768.step1.return.json, TD-TC-013768.step2.totals.json<br>TC-013778 → TD-TC-013778.step1.purchase.json, TD-TC-013778.step2.reversal.json, TD-TC-013778.step3.reversal.json<br>TC-013781 → TD-TC-013781.step1.purchase.json, TD-TC-013781.step2.reversal.json, TD-TC-013781.step3.reversal.json<br>TC-013785 → TD-TC-013785.step1.purchase.json, TD-TC-013785.step2.reversal.json, TD-TC-013785.step3.reversal.json<br>TC-013788 → TD-TC-013788.step1.purchase.json, TD-TC-013788.step2.reversal.json, TD-TC-013788.step3.reversal.json<br>TC-013791 → TD-TC-013791.step1.purchase.json, TD-TC-013791.step2.reversal.json, TD-TC-013791.step3.reversal.json<br>TC-013794 → TD-TC-013794.step1.purchase.json, TD-TC-013794.step2.reversal.json, TD-TC-013794.step3.reversal.json<br>TC-013797 → TD-TC-013797.step1.purchase.json, TD-TC-013797.step2.reversal.json, TD-TC-013797.step3.reversal.json<br>TC-013820 → TD-TC-013820.json<br>TC-013821 → TD-TC-013821.json<br>TC-013822 → TD-TC-013822.json<br>TC-013823 → TD-TC-013823.json<br>TC-013824 → TD-TC-013824.json<br>TC-013825 → TD-TC-013825.json<br>TC-013826 → TD-TC-013826.json<br>TC-013910 → TD-TC-013910.json<br>TC-013911 → TD-TC-013911.json<br>TC-013924 → TD-TC-013924.json<br>TC-013925 → TD-TC-013925.json<br>TC-013935 → TD-TC-013935.json<br>TC-013936 → TD-TC-013936.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013461.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013369** (BR4_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-013369.step1.purchase.json`, `TD-TC-013369.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-013369.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560930235905030`**<br>• **Card Discretionary Block Data** = **`27102011586249759312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-013369.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5560930235905030`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133691`**<br>• **Approval Number** = **`OJFKG6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**55 TCs** (Main)<br>TC-013349 → TD-TC-013349.json<br>TC-013355 → TD-TC-013355.json<br>TC-013356 → TD-TC-013356.json<br>TC-013359 → TD-TC-013359.json<br>TC-013386 → TD-TC-013386.json<br>TC-013392 → TD-TC-013392.json<br>TC-013393 → TD-TC-013393.json<br>TC-013396 → TD-TC-013396.json<br>TC-013422 → TD-TC-013422.step1.purchase.json, TD-TC-013422.step2.reversal.json<br>TC-013424 → TD-TC-013424.json<br>TC-013430 → TD-TC-013430.json<br>TC-013431 → TD-TC-013431.json<br>TC-013459 → TD-TC-013459.json<br>TC-013460 → TD-TC-013460.json<br>TC-013462 → TD-TC-013462.json<br>TC-013464 → TD-TC-013464.json<br>TC-013470 → TD-TC-013470.json<br>TC-013471 → TD-TC-013471.json<br>TC-013497 → TD-TC-013497.json<br>TC-013503 → TD-TC-013503.json<br>TC-013504 → TD-TC-013504.json<br>TC-013531 → TD-TC-013531.json<br>TC-013537 → TD-TC-013537.json<br>TC-013538 → TD-TC-013538.json<br>TC-013565 → TD-TC-013565.step1.purchase.json, TD-TC-013565.step2.reversal.json<br>TC-013566 → TD-TC-013566.json<br>TC-013572 → TD-TC-013572.json<br>TC-013573 → TD-TC-013573.json<br>TC-013599 → TD-TC-013599.json<br>TC-013605 → TD-TC-013605.json<br>TC-013606 → TD-TC-013606.json<br>TC-013664 → TD-TC-013664.step1.auth-only.json, TD-TC-013664.step2.completion.json<br>TC-013876 → TD-TC-013876.json<br>TC-013877 → TD-TC-013877.json<br>TC-013878 → TD-TC-013878.json<br>TC-013879 → TD-TC-013879.json<br>TC-013880 → TD-TC-013880.json<br>TC-013881 → TD-TC-013881.json<br>TC-013882 → TD-TC-013882.json<br>TC-013883 → TD-TC-013883.json<br>TC-013884 → TD-TC-013884.json<br>TC-013886 → TD-TC-013886.json<br>TC-013889 → TD-TC-013889.json<br>TC-013890 → TD-TC-013890.json<br>TC-013892 → TD-TC-013892.json<br>TC-013893 → TD-TC-013893.json<br>TC-013894 → TD-TC-013894.json<br>TC-013896 → TD-TC-013896.json<br>TC-013897 → TD-TC-013897.json<br>TC-013899 → TD-TC-013899.json<br>TC-013900 → TD-TC-013900.json<br>TC-013901 → TD-TC-013901.json<br>TC-013902 → TD-TC-013902.json<br>TC-013903 → TD-TC-013903.json<br>TC-013904 → TD-TC-013904.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 15](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p15>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5532433406782846`**<br>• **Card Discretionary Block Data** = **`29122011918773546812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`133491`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 1](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L1>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-013431 → TD-TC-013431.json<br>TC-013471 → TD-TC-013471.json<br>TC-013504 → TD-TC-013504.json<br>TC-013538 → TD-TC-013538.json<br>TC-013573 → TD-TC-013573.json<br>TC-013606 → TD-TC-013606.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 16](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p16>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013431** (BR4_TS3_TC9)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-013431.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5567295678754243`**<br>• **Card Discretionary Block Data** = **`32101017058393581512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`134311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**The question.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Corrected version.** Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 82](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L82>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-013422 → TD-TC-013422.step1.purchase.json, TD-TC-013422.step2.reversal.json<br>TC-013664 → TD-TC-013664.step1.auth-only.json, TD-TC-013664.step2.completion.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.627 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-01`

</td>
<td align="left" valign="top">

**The quote cited for p.627 is not in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." for p.627. Not found in ATL105.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 17](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p17>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013422** (BR4_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-013422.step1.purchase.json`, `TD-TC-013422.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-013422.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5569672765611650`**<br>• **Card Discretionary Block Data** = **`31121018627361507712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`134221`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`036`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`221Y`**<br><br>**Step 2 file: `TD-TC-013422.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `080`<br>• **Account Number** = **`5569672765611650`**<br>• **Card Discretionary Block Data** = **`3112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`134221`**<br>• **Approval Number** = **`D5CW8O`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`054`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `072` **Transaction Link Identifier**: Length = **`022`**, Data = **`5GTJF7MQILJ4UAOJ3HYJ5E`**<br><br>**The question.** The test case quotes "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." for p.627. Not found in ATL105. ⚠️<br>• **Actual** = `spec_basis[0]` = p.627: "Send transaction link identifier for MasterCard/Maestro transactions. The value will be provided by MasterCard network in original transaction response (in Segment 112, table ID 038), and merchants should retain the Software Version: ATL105 value and send in request for subsequent transactions." ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 74](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L74>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-013899 → TD-TC-013899.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 18](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Sheet_Easy_Read.md#p18>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013899** (BR4_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-013899.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `080`<br>• **Account Number** = **`5560905151782068`**<br>• **Card Discretionary Block Data** = **`29072019119811269012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`138991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 518](<../../../../30_11_11_full_run/mastercard_fleet/test_cases/test_cases.jsonl#L518>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-013349`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): opened TD-TC-013349/350/351 and `code F 400`: a non-fuel product is in DS 102 without Table 078; whether these MasterCard fleet tests are Enhanced Fleet EMV (and so in scope) is not stated in the test data<br><br>**Action:** Table 078/14 measurement code for non-fuel products of MasterCard Enhanced Fleet EMV<br><br>**Recorded review:** `71eb1728`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 ProductCode 400 (general merchandise), no Table 078; card type 080 MasterCard fleet` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TD-TC-013349/350/351 and `code F 400`: a non-fuel product is in DS 102 without Table 078; whether these MasterCard fleet tests are Enhanced Fleet EMV (and so in scope) is not stated in the test data ⚠️<br><br>**Step 4: Action.** Table 078/14 measurement code for non-fuel products of MasterCard Enhanced Fleet EMV

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-013383`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d605fadf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013383** (BR4_TS1_TC40)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013383.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `TC-013383/419 send T049 '071Y'; TC-013422 step 1 sends T049 '221Y'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-013383`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `3359ba99`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013383** (BR4_TS1_TC40)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013383.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `TC-013383/419 send T049 '071Y'; TC-013422 step 1 sends T049 '221Y'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-013383`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `4625c478`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013383** (BR4_TS1_TC40)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013383.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `TC-013383/419 send T049 '071Y'; TC-013422 step 1 sends T049 '221Y'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-013383`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `9106243d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013383** (BR4_TS1_TC40)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013383.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `TC-013383/419 send T049 '071Y'; TC-013422 step 1 sends T049 '221Y'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-013383, TD-TC-013419, TD-TC-013422; Rule governs data returned in a response (K-table); cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-013422`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 112 K-038 (response) → Seg 111 Table 072.**<br><br>Worklist main A11 (30-11): opened TD-TC-013422, TD-TC-013664, TD-TC-013854 steps 1-2; Rule governs data returned in a response (K-table); cannot be certified from the request alone (whether K-038 was returned)<br><br>**Action:** TLID retained from the K-038 response<br><br>**Recorded review:** `cc92ad42`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-057<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013422** (BR4_TS3_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Transaction Link Identifier) → Purchase Reversal sending Table 072 Transaction Link Identifier<br>**File:** `TD-TC-013422.step1.purchase.json`, `TD-TC-013422.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 112 K-038 (response) → Seg 111 Table 072`<br><br>**Step 2: What the test data sends / setup.** `step 2 of TC-013422/664/854 sends T072 L=022 D=5GTJF7MQILJ4UAOJ3HYJ5E` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-013422, TD-TC-013664, TD-TC-013854 steps 1-2; Rule governs data returned in a response (K-table); cannot be certified from the request alone (whether K-038 was returned) ⚠️<br><br>**Step 4: Action.** TLID retained from the K-038 response

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-013902`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-013902.json; expiry-only card data on a chip test (precedent D-13: NEEDS_SME)<br><br>**Action:** track 2 equivalent data<br><br>**Recorded review:** `be4f0a8d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013902** (BR4_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined"*<br>**Goal:** Required field Variable Information Indicator sent empty<br>**File:** `TD-TC-013902.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0728 on EMV contact chip test` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-013902.json; expiry-only card data on a chip test (precedent D-13: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** track 2 equivalent data

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-013460`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C5 (30-11): opened TD-TC-013460.json and spec p.121: Section 10.6 refers fleet card processing to the Petroleum Industry Processing Specifications, so ATL105 alone does not decide whether the credit list 10.1.2 applies<br><br>**Action:** supported-transaction list for MasterCard fleet<br><br>**Recorded review:** `c96d64bc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013460** (BR4_TS3_TC35)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 MasterCard Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-013460.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on MasterCard Fleet card 080, expected decline` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-013460.json and spec p.121: Section 10.6 refers fleet card processing to the Petroleum Industry Processing Specifications, so ATL105 alone does not decide whether the credit list 10.1.2 applies ⚠️<br><br>**Step 4: Action.** supported-transaction list for MasterCard fleet

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-013461`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C10 (30-11): opened TC-013461 and TD-TC-013461.json; several acceptable codes without stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `ae1484e9`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013461** (BR4_TS3_TC36)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-013461.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 1`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TC-013461 and TD-TC-013461.json; several acceptable codes without stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-013595`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C11 (30-11): opened TD-TC-013595.json (Table 005 = 101); no rule found for the entry-mode-10 expiry format (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `bc00ddd8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013595** (BR4_TS7_TC28)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved"*<br>**Goal:** Response / oracle check: Purchase/Capture sending Merchant Supplementary Data → Merchant Advice Code returned<br>**File:** `TD-TC-013595.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0327` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-013595.json (Table 005 = 101); no rule found for the entry-mode-10 expiry format (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-013643`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C12 (30-11): opened TD-TC-013643.step2.completion.json: no Segment 130; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `e4b86253`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-013643.step2.completion.json: no Segment 130; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-013643`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C13 (30-11): opened TD-TC-013643.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `18b893c0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013643** (BR4_TS9_TC14)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-013643.step1.auth-only.json`, `TD-TC-013643.step2.completion.json`, `TD-TC-013643.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C13 (30-11): opened TD-TC-013643.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-013745`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C14 (30-11): opened TD-TC-013745 steps 1-2; negative net amount, ATL105 defines no sign for totals amounts (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `809bb273`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013745** (BR4_TS17_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-013745.step1.return.json`, `TD-TC-013745.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C14 (30-11): opened TD-TC-013745 steps 1-2; negative net amount, ATL105 defines no sign for totals amounts (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**26 TCs** (Main)<br>TC-013362 → TD-TC-013362.step1.purchase.json, TD-TC-013362.step2.reversal.json<br>TC-013364 → TD-TC-013364.step1.purchase.json, TD-TC-013364.step2.timeout-reversal.json<br>TC-013399 → TD-TC-013399.step1.purchase.json, TD-TC-013399.step2.reversal.json<br>TC-013401 → TD-TC-013401.step1.purchase.json, TD-TC-013401.step2.timeout-reversal.json<br>TC-013436 → TD-TC-013436.step1.purchase.json, TD-TC-013436.step2.reversal.json<br>TC-013438 → TD-TC-013438.step1.purchase.json, TD-TC-013438.step2.timeout-reversal.json<br>TC-013476 → TD-TC-013476.step1.purchase.json, TD-TC-013476.step2.reversal.json<br>TC-013478 → TD-TC-013478.step1.purchase.json, TD-TC-013478.step2.timeout-reversal.json<br>TC-013509 → TD-TC-013509.step1.purchase.json, TD-TC-013509.step2.reversal.json<br>TC-013511 → TD-TC-013511.step1.purchase.json, TD-TC-013511.step2.timeout-reversal.json<br>TC-013543 → TD-TC-013543.step1.purchase.json, TD-TC-013543.step2.reversal.json<br>TC-013545 → TD-TC-013545.step1.purchase.json, TD-TC-013545.step2.timeout-reversal.json<br>TC-013578 → TD-TC-013578.step1.purchase.json, TD-TC-013578.step2.reversal.json<br>TC-013580 → TD-TC-013580.step1.purchase.json, TD-TC-013580.step2.timeout-reversal.json<br>TC-013611 → TD-TC-013611.step1.purchase.json, TD-TC-013611.step2.reversal.json<br>TC-013613 → TD-TC-013613.step1.purchase.json, TD-TC-013613.step2.timeout-reversal.json<br>TC-013635 → TD-TC-013635.step1.auth-only.json, TD-TC-013635.step2.completion.json<br>TC-013651 → TD-TC-013651.step1.auth-only.json, TD-TC-013651.step2.completion.json<br>TC-013669 → TD-TC-013669.step1.auth-only.json, TD-TC-013669.step2.completion.json<br>TC-013682 → TD-TC-013682.step1.auth-only.json, TD-TC-013682.step2.completion.json<br>TC-013695 → TD-TC-013695.step1.auth-only.json, TD-TC-013695.step2.completion.json<br>TC-013708 → TD-TC-013708.step1.auth-only.json, TD-TC-013708.step2.completion.json<br>TC-013721 → TD-TC-013721.step1.auth-only.json, TD-TC-013721.step2.completion.json<br>TC-013734 → TD-TC-013734.step1.auth-only.json, TD-TC-013734.step2.completion.json<br>TC-013883 → TD-TC-013883.json<br>TC-013898 → TD-TC-013898.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013362** (BR4_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-013362.step1.purchase.json`, `TD-TC-013362.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-013362.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-013361`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-013361 steps 1-2 and Appendix E-2b on compendium p.275: card type 080 is the documented MasterCard fleet card type, so it is valid for this MasterCard Fleet test<br><br>**Conclusion:** validator expects card type 020<br><br>**Recorded review:** `4ed00a03`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013361** (BR4_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013361.step1.purchase.json`, `TD-TC-013361.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0080 / 8080 (card type 080)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-013361 steps 1-2 and Appendix E-2b on compendium p.275: card type 080 is the documented MasterCard fleet card type, so it is valid for this MasterCard Fleet test<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-013883`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test case marked 'ready' although its Terminal Identifier is a placeholder.**<br><br>Worklist main C6 (30-11): opened TD-TC-013883.json: the negative test deliberately sends a Terminal Identifier one byte over its maximum, so 'ready with placeholder' does not apply (precedent C-03)<br><br>**Conclusion:** n/a - TID deliberately malformed<br><br>**Recorded review:** `2d1379c6`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013883** (BR4_TS17_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Terminal Identifier one byte over its documented maximum length (22) → declined"*<br>**Goal:** Terminal Identifier one byte over its documented maximum length (22)<br>**File:** `TD-TC-013883.json`, status `ready`<br><br>**Step 1: What the TC carries.** `test case status / Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `ready; TID = 23 x 'A'` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-013883.json: the negative test deliberately sends a Terminal Identifier one byte over its maximum, so 'ready with placeholder' does not apply (precedent C-03)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - TID deliberately malformed

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-013349`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C7 (30-11): opened TD-TC-013349.json and Appendix E-2b on compendium p.275: 080 is the documented MasterCard fleet card type<br><br>**Conclusion:** validator expects card type 020<br><br>**Recorded review:** `0d1ac98e`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013349** (BR4_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013349.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0080 (card type 080)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-013349.json and Appendix E-2b on compendium p.275: 080 is the documented MasterCard fleet card type<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-013882`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C9 (30-11): opened TD-TC-013882.json: the negative test omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is TID omission<br><br>**Recorded review:** `7627a87c`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/mastercard_fleet/MasterCard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013882** (BR4_TS11_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-013882.json`, status `ready`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-013882.json: the negative test omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is TID omission

</td>
</tr>
</tbody>
</table>
