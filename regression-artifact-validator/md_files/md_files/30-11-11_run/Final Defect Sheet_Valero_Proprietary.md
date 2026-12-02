# Run Set 30-11-2026: Defect Sheet (Valero Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/valero_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/valero_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-9b7c8309f2`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `valero_proprietary:main:20261201-161023-9a5a41` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 372

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Valero_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Valero_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md>)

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

11-12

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

26-28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (12 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

26-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `valero_proprietary@20261201-161023-9a5a41`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-014429 → TD-TC-014429.step1.purchase.json, TD-TC-014429.step2.reversal.json<br>TC-014430 → TD-TC-014430.step1.purchase.json, TD-TC-014430.step2.reversal.json<br>TC-014431 → TD-TC-014431.step1.purchase.json, TD-TC-014431.step2.timeout-reversal.json<br>TC-014432 → TD-TC-014432.step1.purchase.json, TD-TC-014432.step2.timeout-reversal.json<br>TC-014437 → TD-TC-014437.step1.purchase.json, TD-TC-014437.step2.reversal.json<br>TC-014438 → TD-TC-014438.step1.purchase.json, TD-TC-014438.step2.timeout-reversal.json<br>TC-014439 → TD-TC-014439.step1.purchase.json, TD-TC-014439.step2.timeout-reversal.json, TD-TC-014439.step3.timeout-reversal.json<br>TC-014440 → TD-TC-014440.step1.purchase.json, TD-TC-014440.step2.timeout-reversal.json<br>TC-014441 → TD-TC-014441.step1.purchase.json, TD-TC-014441.step2.timeout-reversal.json<br>TC-014442 → TD-TC-014442.step1.purchase.json, TD-TC-014442.step2.timeout-reversal.json<br>TC-014443 → TD-TC-014443.step1.purchase.json, TD-TC-014443.step2.timeout-reversal.json, TD-TC-014443.step3.timeout-reversal.json, TD-TC-014443.step4.timeout-reversal.json<br>TC-014444 → TD-TC-014444.step1.purchase.json, TD-TC-014444.step2.reversal.json, TD-TC-014444.step3.totals.json<br>TC-014459 → TD-TC-014459.step1.purchase.json, TD-TC-014459.step2.reversal.json<br>TC-014460 → TD-TC-014460.step1.purchase.json, TD-TC-014460.step2.reversal.json<br>TC-014461 → TD-TC-014461.step1.purchase.json, TD-TC-014461.step2.timeout-reversal.json<br>TC-014462 → TD-TC-014462.step1.purchase.json, TD-TC-014462.step2.timeout-reversal.json<br>TC-014467 → TD-TC-014467.step1.purchase.json, TD-TC-014467.step2.reversal.json<br>TC-014468 → TD-TC-014468.step1.purchase.json, TD-TC-014468.step2.timeout-reversal.json<br>TC-014469 → TD-TC-014469.step1.purchase.json, TD-TC-014469.step2.timeout-reversal.json, TD-TC-014469.step3.timeout-reversal.json<br>TC-014470 → TD-TC-014470.step1.purchase.json, TD-TC-014470.step2.timeout-reversal.json<br>TC-014471 → TD-TC-014471.step1.purchase.json, TD-TC-014471.step2.timeout-reversal.json<br>TC-014472 → TD-TC-014472.step1.purchase.json, TD-TC-014472.step2.timeout-reversal.json<br>TC-014473 → TD-TC-014473.step1.purchase.json, TD-TC-014473.step2.timeout-reversal.json, TD-TC-014473.step3.timeout-reversal.json, TD-TC-014473.step4.timeout-reversal.json<br>TC-014474 → TD-TC-014474.step1.purchase.json, TD-TC-014474.step2.reversal.json, TD-TC-014474.step3.totals.json<br>TC-014489 → TD-TC-014489.step1.purchase.json, TD-TC-014489.step2.reversal.json<br>TC-014490 → TD-TC-014490.step1.purchase.json, TD-TC-014490.step2.reversal.json<br>TC-014491 → TD-TC-014491.step1.purchase.json, TD-TC-014491.step2.timeout-reversal.json<br>TC-014492 → TD-TC-014492.step1.purchase.json, TD-TC-014492.step2.timeout-reversal.json<br>TC-014495 → TD-TC-014495.step1.purchase.json, TD-TC-014495.step2.reversal.json<br>TC-014496 → TD-TC-014496.step1.purchase.json, TD-TC-014496.step2.timeout-reversal.json<br>TC-014497 → TD-TC-014497.step1.purchase.json, TD-TC-014497.step2.timeout-reversal.json, TD-TC-014497.step3.timeout-reversal.json<br>TC-014498 → TD-TC-014498.step1.purchase.json, TD-TC-014498.step2.timeout-reversal.json<br>TC-014499 → TD-TC-014499.step1.purchase.json, TD-TC-014499.step2.timeout-reversal.json<br>TC-014500 → TD-TC-014500.step1.purchase.json, TD-TC-014500.step2.timeout-reversal.json<br>TC-014501 → TD-TC-014501.step1.purchase.json, TD-TC-014501.step2.timeout-reversal.json, TD-TC-014501.step3.timeout-reversal.json, TD-TC-014501.step4.timeout-reversal.json<br>TC-014502 → TD-TC-014502.step1.purchase.json, TD-TC-014502.step2.reversal.json, TD-TC-014502.step3.totals.json<br>TC-014539 → TD-TC-014539.step1.moto-purchase.json, TD-TC-014539.step2.moto-reversal.json<br>TC-014541 → TD-TC-014541.step1.moto-purchase.json, TD-TC-014541.step2.moto-reversal.json<br>TC-014542 → TD-TC-014542.step1.moto-purchase.json, TD-TC-014542.step2.moto-reversal.json<br>TC-014543 → TD-TC-014543.step1.moto-purchase.json, TD-TC-014543.step2.timeout-reversal.json<br>TC-014544 → TD-TC-014544.step1.moto-purchase.json, TD-TC-014544.step2.timeout-reversal.json<br>TC-014546 → TD-TC-014546.step1.moto-purchase.json, TD-TC-014546.step2.moto-reversal.json<br>TC-014547 → TD-TC-014547.step1.moto-purchase.json, TD-TC-014547.step2.timeout-reversal.json<br>TC-014548 → TD-TC-014548.step1.moto-purchase.json, TD-TC-014548.step2.moto-reversal.json, TD-TC-014548.step3.moto-reversal.json<br>TC-014549 → TD-TC-014549.step1.moto-purchase.json, TD-TC-014549.step2.timeout-reversal.json, TD-TC-014549.step3.timeout-reversal.json<br>TC-014550 → TD-TC-014550.step1.moto-purchase.json, TD-TC-014550.step2.timeout-reversal.json<br>TC-014551 → TD-TC-014551.step1.moto-purchase.json, TD-TC-014551.step2.moto-reversal.json, TD-TC-014551.step3.totals.json<br>TC-014556 → TD-TC-014556.step1.moto-purchase.json, TD-TC-014556.step2.moto-reversal.json<br>TC-014557 → TD-TC-014557.step1.moto-purchase.json, TD-TC-014557.step2.moto-reversal.json<br>TC-014558 → TD-TC-014558.step1.moto-purchase.json, TD-TC-014558.step2.timeout-reversal.json<br>TC-014559 → TD-TC-014559.step1.moto-purchase.json, TD-TC-014559.step2.timeout-reversal.json<br>TC-014561 → TD-TC-014561.step1.moto-purchase.json, TD-TC-014561.step2.moto-reversal.json<br>TC-014562 → TD-TC-014562.step1.moto-purchase.json, TD-TC-014562.step2.timeout-reversal.json<br>TC-014563 → TD-TC-014563.step1.moto-purchase.json, TD-TC-014563.step2.moto-reversal.json, TD-TC-014563.step3.moto-reversal.json<br>TC-014564 → TD-TC-014564.step1.moto-purchase.json, TD-TC-014564.step2.timeout-reversal.json, TD-TC-014564.step3.timeout-reversal.json<br>TC-014565 → TD-TC-014565.step1.moto-purchase.json, TD-TC-014565.step2.timeout-reversal.json<br>TC-014566 → TD-TC-014566.step1.moto-purchase.json, TD-TC-014566.step2.moto-reversal.json, TD-TC-014566.step3.totals.json<br>TC-014600 → TD-TC-014600.step1.auth-only.json, TD-TC-014600.step2.completion.json, TD-TC-014600.step3.reversal.json<br>TC-014601 → TD-TC-014601.step1.auth-only.json, TD-TC-014601.step2.completion.json, TD-TC-014601.step3.timeout-reversal.json<br>TC-014613 → TD-TC-014613.step1.auth-only.json, TD-TC-014613.step2.completion.json, TD-TC-014613.step3.reversal.json<br>TC-014614 → TD-TC-014614.step1.auth-only.json, TD-TC-014614.step2.completion.json, TD-TC-014614.step3.timeout-reversal.json<br>TC-014626 → TD-TC-014626.step1.auth-only.json, TD-TC-014626.step2.completion.json, TD-TC-014626.step3.reversal.json<br>TC-014627 → TD-TC-014627.step1.auth-only.json, TD-TC-014627.step2.completion.json, TD-TC-014627.step3.timeout-reversal.json<br>TC-014688 → TD-TC-014688.step1.return.json, TD-TC-014688.step2.void-return.json<br>TC-014689 → TD-TC-014689.step1.return.json, TD-TC-014689.step2.void-return.json<br>TC-014690 → TD-TC-014690.step1.return.json, TD-TC-014690.step2.void-return.json<br>TC-014691 → TD-TC-014691.step1.return.json, TD-TC-014691.step2.void-return.json, TD-TC-014691.step3.void-return.json<br>TC-014692 → TD-TC-014692.step1.return.json, TD-TC-014692.step2.void-return.json, TD-TC-014692.step3.totals.json<br>TC-014697 → TD-TC-014697.step1.return.json, TD-TC-014697.step2.void-return.json<br>TC-014698 → TD-TC-014698.step1.return.json, TD-TC-014698.step2.void-return.json<br>TC-014699 → TD-TC-014699.step1.return.json, TD-TC-014699.step2.void-return.json<br>TC-014700 → TD-TC-014700.step1.return.json, TD-TC-014700.step2.void-return.json, TD-TC-014700.step3.void-return.json<br>TC-014701 → TD-TC-014701.step1.return.json, TD-TC-014701.step2.void-return.json, TD-TC-014701.step3.totals.json<br>TC-014706 → TD-TC-014706.step1.return.json, TD-TC-014706.step2.void-return.json<br>TC-014707 → TD-TC-014707.step1.return.json, TD-TC-014707.step2.void-return.json<br>TC-014708 → TD-TC-014708.step1.return.json, TD-TC-014708.step2.void-return.json<br>TC-014709 → TD-TC-014709.step1.return.json, TD-TC-014709.step2.void-return.json, TD-TC-014709.step3.void-return.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014757 → TD-TC-014757.step1.purchase.json, TD-TC-014757.step2.reversal.json, TD-TC-014757.step3.reversal.json<br>TC-014760 → TD-TC-014760.step1.purchase.json, TD-TC-014760.step2.reversal.json, TD-TC-014760.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-014429.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0828' (August 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2808'; the file repeats '0828', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2808 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014429** (BR7_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014429.step1.purchase.json`, `TD-TC-014429.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014429.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567128162478906`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`144291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014429.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567128162478906`**<br>• **Card Discretionary Block Data** = **`0828`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`20PYAS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-014429.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0828' (August 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2808'; the file repeats '0828', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0828` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2808` - the expiry as YYMM (the original's MMYY `0828` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2808 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-014429.step2.reversal.json line 15](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014429.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-014578 → TD-TC-014578.step1.auth-only.json, TD-TC-014578.step2.completion.json, TD-TC-014578.step3.totals.json<br>TC-014579 → TD-TC-014579.step1.auth-only.json, TD-TC-014579.step2.totals.json<br>TC-014591 → TD-TC-014591.step1.auth-only.json, TD-TC-014591.step2.completion.json, TD-TC-014591.step3.totals.json<br>TC-014592 → TD-TC-014592.step1.auth-only.json, TD-TC-014592.step2.totals.json<br>TC-014604 → TD-TC-014604.step1.auth-only.json, TD-TC-014604.step2.completion.json, TD-TC-014604.step3.totals.json<br>TC-014605 → TD-TC-014605.step1.auth-only.json, TD-TC-014605.step2.totals.json<br>TC-014617 → TD-TC-014617.step1.auth-only.json, TD-TC-014617.step2.completion.json, TD-TC-014617.step3.totals.json<br>TC-014618 → TD-TC-014618.step1.auth-only.json, TD-TC-014618.step2.totals.json<br>TC-014630 → TD-TC-014630.step1.auth-only.json, TD-TC-014630.step2.completion.json, TD-TC-014630.step3.totals.json<br>TC-014631 → TD-TC-014631.step1.auth-only.json, TD-TC-014631.step2.totals.json<br>TC-014642 → TD-TC-014642.step1.auth-only.json, TD-TC-014642.step2.completion.json, TD-TC-014642.step3.totals.json<br>TC-014643 → TD-TC-014643.step1.auth-only.json, TD-TC-014643.step2.totals.json<br>TC-014651 → TD-TC-014651.step1.moto-auth-only.json, TD-TC-014651.step2.completion.json, TD-TC-014651.step3.totals.json<br>TC-014652 → TD-TC-014652.step1.moto-auth-only.json, TD-TC-014652.step2.totals.json<br>TC-014664 → TD-TC-014664.step1.moto-auth-only.json, TD-TC-014664.step2.completion.json, TD-TC-014664.step3.totals.json<br>TC-014665 → TD-TC-014665.step1.moto-auth-only.json, TD-TC-014665.step2.totals.json<br>TC-014674 → TD-TC-014674.step1.return.json, TD-TC-014674.step2.void-return.json, TD-TC-014674.step3.totals.json<br>TC-014683 → TD-TC-014683.step1.return.json, TD-TC-014683.step2.void-return.json, TD-TC-014683.step3.totals.json<br>TC-014692 → TD-TC-014692.step1.return.json, TD-TC-014692.step2.void-return.json, TD-TC-014692.step3.totals.json<br>TC-014701 → TD-TC-014701.step1.return.json, TD-TC-014701.step2.void-return.json, TD-TC-014701.step3.totals.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014718 → TD-TC-014718.step1.return.json, TD-TC-014718.step2.void-return.json, TD-TC-014718.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014578** (BR7_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014578.step1.auth-only.json`, `TD-TC-014578.step2.completion.json`, `TD-TC-014578.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014578.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5560933908794269`**<br>• **Card Discretionary Block Data** = **`27081017679310148810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`145781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014578.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560933908794269`**<br>• **Card Discretionary Block Data** = **`2708`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`145781`**<br>• **Approval Number** = **`CH2SAW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-014578.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`A41R72A9`**<br>• **Software Version** = **`6OG1TO1D`**<br>• **Firmware Version** = **`3IXWWI1C`**<br>• **Sequence Number** = **`145782`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-014578.step3.totals.json line 5](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014578.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-014368 → TD-TC-014368.step1.purchase.json, TD-TC-014368.step2.reversal.json<br>TC-014369 → TD-TC-014369.step1.purchase.json, TD-TC-014369.step2.timeout-reversal.json<br>TC-014370 → TD-TC-014370.step1.purchase.json, TD-TC-014370.step2.timeout-reversal.json<br>TC-014377 → TD-TC-014377.step1.purchase.json, TD-TC-014377.step2.timeout-reversal.json, TD-TC-014377.step3.timeout-reversal.json<br>TC-014378 → TD-TC-014378.step1.purchase.json, TD-TC-014378.step2.timeout-reversal.json<br>TC-014388 → TD-TC-014388.json<br>TC-014399 → TD-TC-014399.step1.purchase.json, TD-TC-014399.step2.reversal.json<br>TC-014400 → TD-TC-014400.step1.purchase.json, TD-TC-014400.step2.reversal.json<br>TC-014401 → TD-TC-014401.step1.purchase.json, TD-TC-014401.step2.timeout-reversal.json<br>TC-014402 → TD-TC-014402.step1.purchase.json, TD-TC-014402.step2.timeout-reversal.json<br>TC-014409 → TD-TC-014409.step1.purchase.json, TD-TC-014409.step2.timeout-reversal.json, TD-TC-014409.step3.timeout-reversal.json<br>TC-014410 → TD-TC-014410.step1.purchase.json, TD-TC-014410.step2.timeout-reversal.json<br>TC-014429 → TD-TC-014429.step1.purchase.json, TD-TC-014429.step2.reversal.json<br>TC-014430 → TD-TC-014430.step1.purchase.json, TD-TC-014430.step2.reversal.json<br>TC-014431 → TD-TC-014431.step1.purchase.json, TD-TC-014431.step2.timeout-reversal.json<br>TC-014432 → TD-TC-014432.step1.purchase.json, TD-TC-014432.step2.timeout-reversal.json<br>TC-014439 → TD-TC-014439.step1.purchase.json, TD-TC-014439.step2.timeout-reversal.json, TD-TC-014439.step3.timeout-reversal.json<br>TC-014440 → TD-TC-014440.step1.purchase.json, TD-TC-014440.step2.timeout-reversal.json<br>TC-014459 → TD-TC-014459.step1.purchase.json, TD-TC-014459.step2.reversal.json<br>TC-014460 → TD-TC-014460.step1.purchase.json, TD-TC-014460.step2.reversal.json<br>TC-014461 → TD-TC-014461.step1.purchase.json, TD-TC-014461.step2.timeout-reversal.json<br>TC-014462 → TD-TC-014462.step1.purchase.json, TD-TC-014462.step2.timeout-reversal.json<br>TC-014469 → TD-TC-014469.step1.purchase.json, TD-TC-014469.step2.timeout-reversal.json, TD-TC-014469.step3.timeout-reversal.json<br>TC-014470 → TD-TC-014470.step1.purchase.json, TD-TC-014470.step2.timeout-reversal.json<br>TC-014489 → TD-TC-014489.step1.purchase.json, TD-TC-014489.step2.reversal.json<br>TC-014490 → TD-TC-014490.step1.purchase.json, TD-TC-014490.step2.reversal.json<br>TC-014491 → TD-TC-014491.step1.purchase.json, TD-TC-014491.step2.timeout-reversal.json<br>TC-014492 → TD-TC-014492.step1.purchase.json, TD-TC-014492.step2.timeout-reversal.json<br>TC-014497 → TD-TC-014497.step1.purchase.json, TD-TC-014497.step2.timeout-reversal.json, TD-TC-014497.step3.timeout-reversal.json<br>TC-014498 → TD-TC-014498.step1.purchase.json, TD-TC-014498.step2.timeout-reversal.json<br>TC-014519 → TD-TC-014519.step1.purchase.json, TD-TC-014519.step2.reversal.json<br>TC-014520 → TD-TC-014520.step1.purchase.json, TD-TC-014520.step2.reversal.json<br>TC-014521 → TD-TC-014521.step1.purchase.json, TD-TC-014521.step2.timeout-reversal.json<br>TC-014522 → TD-TC-014522.step1.purchase.json, TD-TC-014522.step2.timeout-reversal.json<br>TC-014529 → TD-TC-014529.step1.purchase.json, TD-TC-014529.step2.timeout-reversal.json, TD-TC-014529.step3.timeout-reversal.json<br>TC-014530 → TD-TC-014530.step1.purchase.json, TD-TC-014530.step2.timeout-reversal.json<br>TC-014541 → TD-TC-014541.step1.moto-purchase.json, TD-TC-014541.step2.moto-reversal.json<br>TC-014542 → TD-TC-014542.step1.moto-purchase.json, TD-TC-014542.step2.moto-reversal.json<br>TC-014543 → TD-TC-014543.step1.moto-purchase.json, TD-TC-014543.step2.timeout-reversal.json<br>TC-014544 → TD-TC-014544.step1.moto-purchase.json, TD-TC-014544.step2.timeout-reversal.json<br>TC-014548 → TD-TC-014548.step1.moto-purchase.json, TD-TC-014548.step2.moto-reversal.json, TD-TC-014548.step3.moto-reversal.json<br>TC-014549 → TD-TC-014549.step1.moto-purchase.json, TD-TC-014549.step2.timeout-reversal.json, TD-TC-014549.step3.timeout-reversal.json<br>TC-014556 → TD-TC-014556.step1.moto-purchase.json, TD-TC-014556.step2.moto-reversal.json<br>TC-014557 → TD-TC-014557.step1.moto-purchase.json, TD-TC-014557.step2.moto-reversal.json<br>TC-014558 → TD-TC-014558.step1.moto-purchase.json, TD-TC-014558.step2.timeout-reversal.json<br>TC-014559 → TD-TC-014559.step1.moto-purchase.json, TD-TC-014559.step2.timeout-reversal.json<br>TC-014563 → TD-TC-014563.step1.moto-purchase.json, TD-TC-014563.step2.moto-reversal.json, TD-TC-014563.step3.moto-reversal.json<br>TC-014564 → TD-TC-014564.step1.moto-purchase.json, TD-TC-014564.step2.timeout-reversal.json, TD-TC-014564.step3.timeout-reversal.json<br>TC-014571 → TD-TC-014571.step1.auth-only.json, TD-TC-014571.step2.completion.json<br>TC-014572 → TD-TC-014572.step1.auth-only.json, TD-TC-014572.step2.completion.json<br>TC-014581 → TD-TC-014581.step1.auth-only.json, TD-TC-014581.step2.completion.json<br>TC-014584 → TD-TC-014584.step1.auth-only.json, TD-TC-014584.step2.completion.json<br>TC-014585 → TD-TC-014585.step1.auth-only.json, TD-TC-014585.step2.completion.json<br>TC-014594 → TD-TC-014594.step1.auth-only.json, TD-TC-014594.step2.completion.json<br>TC-014597 → TD-TC-014597.step1.auth-only.json, TD-TC-014597.step2.completion.json<br>TC-014598 → TD-TC-014598.step1.auth-only.json, TD-TC-014598.step2.completion.json<br>TC-014607 → TD-TC-014607.step1.auth-only.json, TD-TC-014607.step2.completion.json<br>TC-014610 → TD-TC-014610.step1.auth-only.json, TD-TC-014610.step2.completion.json<br>TC-014611 → TD-TC-014611.step1.auth-only.json, TD-TC-014611.step2.completion.json<br>TC-014620 → TD-TC-014620.step1.auth-only.json, TD-TC-014620.step2.completion.json<br>TC-014623 → TD-TC-014623.step1.auth-only.json, TD-TC-014623.step2.completion.json<br>TC-014624 → TD-TC-014624.step1.auth-only.json, TD-TC-014624.step2.completion.json<br>TC-014632 → TD-TC-014632.step1.auth-only.json, TD-TC-014632.step2.completion.json<br>TC-014635 → TD-TC-014635.step1.auth-only.json, TD-TC-014635.step2.completion.json<br>TC-014636 → TD-TC-014636.step1.auth-only.json, TD-TC-014636.step2.completion.json<br>TC-014645 → TD-TC-014645.step1.auth-only.json, TD-TC-014645.step2.completion.json<br>TC-014648 → TD-TC-014648.step1.moto-auth-only.json, TD-TC-014648.step2.completion.json<br>TC-014649 → TD-TC-014649.step1.moto-auth-only.json, TD-TC-014649.step2.completion.json<br>TC-014654 → TD-TC-014654.step1.moto-auth-only.json, TD-TC-014654.step2.completion.json<br>TC-014656 → TD-TC-014656.json<br>TC-014657 → TD-TC-014657.json<br>TC-014658 → TD-TC-014658.json<br>TC-014659 → TD-TC-014659.json<br>TC-014661 → TD-TC-014661.step1.moto-auth-only.json, TD-TC-014661.step2.completion.json<br>TC-014662 → TD-TC-014662.step1.moto-auth-only.json, TD-TC-014662.step2.completion.json<br>TC-014666 → TD-TC-014666.step1.moto-auth-only.json, TD-TC-014666.step2.completion.json<br>TC-014670 → TD-TC-014670.step1.return.json, TD-TC-014670.step2.void-return.json<br>TC-014671 → TD-TC-014671.step1.return.json, TD-TC-014671.step2.void-return.json<br>TC-014673 → TD-TC-014673.step1.return.json, TD-TC-014673.step2.void-return.json, TD-TC-014673.step3.void-return.json<br>TC-014679 → TD-TC-014679.step1.return.json, TD-TC-014679.step2.void-return.json<br>TC-014680 → TD-TC-014680.step1.return.json, TD-TC-014680.step2.void-return.json<br>TC-014682 → TD-TC-014682.step1.return.json, TD-TC-014682.step2.void-return.json, TD-TC-014682.step3.void-return.json<br>TC-014688 → TD-TC-014688.step1.return.json, TD-TC-014688.step2.void-return.json<br>TC-014689 → TD-TC-014689.step1.return.json, TD-TC-014689.step2.void-return.json<br>TC-014691 → TD-TC-014691.step1.return.json, TD-TC-014691.step2.void-return.json, TD-TC-014691.step3.void-return.json<br>TC-014697 → TD-TC-014697.step1.return.json, TD-TC-014697.step2.void-return.json<br>TC-014698 → TD-TC-014698.step1.return.json, TD-TC-014698.step2.void-return.json<br>TC-014700 → TD-TC-014700.step1.return.json, TD-TC-014700.step2.void-return.json, TD-TC-014700.step3.void-return.json<br>TC-014706 → TD-TC-014706.step1.return.json, TD-TC-014706.step2.void-return.json<br>TC-014707 → TD-TC-014707.step1.return.json, TD-TC-014707.step2.void-return.json<br>TC-014709 → TD-TC-014709.step1.return.json, TD-TC-014709.step2.void-return.json, TD-TC-014709.step3.void-return.json<br>TC-014714 → TD-TC-014714.step1.return.json, TD-TC-014714.step2.void-return.json<br>TC-014715 → TD-TC-014715.step1.return.json, TD-TC-014715.step2.void-return.json<br>TC-014717 → TD-TC-014717.step1.return.json, TD-TC-014717.step2.void-return.json, TD-TC-014717.step3.void-return.json<br>TC-014751 → TD-TC-014751.step1.purchase.json, TD-TC-014751.step2.reversal.json, TD-TC-014751.step3.reversal.json<br>TC-014754 → TD-TC-014754.step1.purchase.json, TD-TC-014754.step2.reversal.json, TD-TC-014754.step3.reversal.json<br>TC-014757 → TD-TC-014757.step1.purchase.json, TD-TC-014757.step2.reversal.json, TD-TC-014757.step3.reversal.json<br>TC-014760 → TD-TC-014760.step1.purchase.json, TD-TC-014760.step2.reversal.json, TD-TC-014760.step3.reversal.json<br>TC-014763 → TD-TC-014763.step1.purchase.json, TD-TC-014763.step2.reversal.json, TD-TC-014763.step3.reversal.json<br>TC-014780 → TD-TC-014780.json<br>TC-014781 → TD-TC-014781.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-014367.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014368** (BR7_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-014368.step1.purchase.json`, `TD-TC-014368.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014368.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5532898523241761`**<br>• **Card Discretionary Block Data** = **`27071010449901152210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143681`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014368.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532898523241761`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143681`**<br>• **Approval Number** = **`71SA75`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-014368.step1.purchase.json line 10](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014368.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-014489 → TD-TC-014489.step1.purchase.json, TD-TC-014489.step2.reversal.json<br>TC-014490 → TD-TC-014490.step1.purchase.json, TD-TC-014490.step2.reversal.json<br>TC-014491 → TD-TC-014491.step1.purchase.json, TD-TC-014491.step2.timeout-reversal.json<br>TC-014492 → TD-TC-014492.step1.purchase.json, TD-TC-014492.step2.timeout-reversal.json<br>TC-014497 → TD-TC-014497.step1.purchase.json, TD-TC-014497.step2.timeout-reversal.json, TD-TC-014497.step3.timeout-reversal.json<br>TC-014498 → TD-TC-014498.step1.purchase.json, TD-TC-014498.step2.timeout-reversal.json<br>TC-014556 → TD-TC-014556.step1.moto-purchase.json, TD-TC-014556.step2.moto-reversal.json<br>TC-014557 → TD-TC-014557.step1.moto-purchase.json, TD-TC-014557.step2.moto-reversal.json<br>TC-014558 → TD-TC-014558.step1.moto-purchase.json, TD-TC-014558.step2.timeout-reversal.json<br>TC-014559 → TD-TC-014559.step1.moto-purchase.json, TD-TC-014559.step2.timeout-reversal.json<br>TC-014563 → TD-TC-014563.step1.moto-purchase.json, TD-TC-014563.step2.moto-reversal.json, TD-TC-014563.step3.moto-reversal.json<br>TC-014564 → TD-TC-014564.step1.moto-purchase.json, TD-TC-014564.step2.timeout-reversal.json, TD-TC-014564.step3.timeout-reversal.json<br>TC-014623 → TD-TC-014623.step1.auth-only.json, TD-TC-014623.step2.completion.json<br>TC-014624 → TD-TC-014624.step1.auth-only.json, TD-TC-014624.step2.completion.json<br>TC-014632 → TD-TC-014632.step1.auth-only.json, TD-TC-014632.step2.completion.json<br>TC-014661 → TD-TC-014661.step1.moto-auth-only.json, TD-TC-014661.step2.completion.json<br>TC-014662 → TD-TC-014662.step1.moto-auth-only.json, TD-TC-014662.step2.completion.json<br>TC-014666 → TD-TC-014666.step1.moto-auth-only.json, TD-TC-014666.step2.completion.json<br>TC-014706 → TD-TC-014706.step1.return.json, TD-TC-014706.step2.void-return.json<br>TC-014707 → TD-TC-014707.step1.return.json, TD-TC-014707.step2.void-return.json<br>TC-014709 → TD-TC-014709.step1.return.json, TD-TC-014709.step2.void-return.json, TD-TC-014709.step3.void-return.json<br>TC-014780 → TD-TC-014780.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014489** (BR7_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014489.step1.purchase.json`, `TD-TC-014489.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014489.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533496496106761`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`144891`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-014489.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533496496106761`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`1IUOME`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-014489.step1.purchase.json line 27](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014489.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-014780 → TD-TC-014780.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014780** (BR7_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-014780.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5532470423548479`**<br>• **Card Discretionary Block Data** = **`1229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-014780.json line 27](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014780.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-014782 → TD-TC-014782.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014782** (BR7_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-014782.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5560900087476232`**<br>• **Card Discretionary Block Data** = **`29051011805323089610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`147821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-014782.json line 24](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014782.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-014357 → TD-TC-014357.json<br>TC-014358 → TD-TC-014358.json<br>TC-014359 → TD-TC-014359.json<br>TC-014360 → TD-TC-014360.json<br>TC-014361 → TD-TC-014361.json<br>TC-014363 → TD-TC-014363.json<br>TC-014364 → TD-TC-014364.json<br>TC-014365 → TD-TC-014365.json<br>TC-014366 → TD-TC-014366.json<br>TC-014371 → TD-TC-014371.json<br>TC-014373 → TD-TC-014373.json<br>TC-014374 → TD-TC-014374.json<br>TC-014375 → TD-TC-014375.step1.purchase.json, TD-TC-014375.step2.reversal.json<br>TC-014376 → TD-TC-014376.step1.purchase.json, TD-TC-014376.step2.timeout-reversal.json<br>TC-014379 → TD-TC-014379.step1.purchase.json, TD-TC-014379.step2.timeout-reversal.json<br>TC-014380 → TD-TC-014380.step1.purchase.json, TD-TC-014380.step2.timeout-reversal.json<br>TC-014381 → TD-TC-014381.step1.purchase.json, TD-TC-014381.step2.timeout-reversal.json, TD-TC-014381.step3.timeout-reversal.json, TD-TC-014381.step4.timeout-reversal.json<br>TC-014382 → TD-TC-014382.step1.purchase.json, TD-TC-014382.step2.reversal.json, TD-TC-014382.step3.totals.json<br>TC-014383 → TD-TC-014383.step1.purchase.json, TD-TC-014383.step2.totals.json<br>TC-014384 → TD-TC-014384.json<br>TC-014385 → TD-TC-014385.json<br>TC-014387 → TD-TC-014387.json<br>TC-014389 → TD-TC-014389.json<br>TC-014390 → TD-TC-014390.json<br>TC-014391 → TD-TC-014391.json<br>TC-014392 → TD-TC-014392.json<br>TC-014393 → TD-TC-014393.json<br>TC-014395 → TD-TC-014395.json<br>TC-014396 → TD-TC-014396.json<br>TC-014397 → TD-TC-014397.json<br>TC-014398 → TD-TC-014398.json<br>TC-014403 → TD-TC-014403.json<br>TC-014405 → TD-TC-014405.json<br>TC-014406 → TD-TC-014406.json<br>TC-014407 → TD-TC-014407.step1.purchase.json, TD-TC-014407.step2.reversal.json<br>TC-014408 → TD-TC-014408.step1.purchase.json, TD-TC-014408.step2.timeout-reversal.json<br>TC-014411 → TD-TC-014411.step1.purchase.json, TD-TC-014411.step2.timeout-reversal.json<br>TC-014412 → TD-TC-014412.step1.purchase.json, TD-TC-014412.step2.timeout-reversal.json<br>TC-014413 → TD-TC-014413.step1.purchase.json, TD-TC-014413.step2.timeout-reversal.json, TD-TC-014413.step3.timeout-reversal.json, TD-TC-014413.step4.timeout-reversal.json<br>TC-014414 → TD-TC-014414.step1.purchase.json, TD-TC-014414.step2.reversal.json, TD-TC-014414.step3.totals.json<br>TC-014415 → TD-TC-014415.step1.purchase.json, TD-TC-014415.step2.totals.json<br>TC-014416 → TD-TC-014416.json<br>TC-014417 → TD-TC-014417.json<br>TC-014419 → TD-TC-014419.json<br>TC-014420 → TD-TC-014420.json<br>TC-014421 → TD-TC-014421.json<br>TC-014422 → TD-TC-014422.json<br>TC-014423 → TD-TC-014423.json<br>TC-014425 → TD-TC-014425.json<br>TC-014426 → TD-TC-014426.json<br>TC-014427 → TD-TC-014427.json<br>TC-014428 → TD-TC-014428.json<br>TC-014433 → TD-TC-014433.json<br>TC-014435 → TD-TC-014435.json<br>TC-014436 → TD-TC-014436.json<br>TC-014437 → TD-TC-014437.step1.purchase.json, TD-TC-014437.step2.reversal.json<br>TC-014438 → TD-TC-014438.step1.purchase.json, TD-TC-014438.step2.timeout-reversal.json<br>TC-014441 → TD-TC-014441.step1.purchase.json, TD-TC-014441.step2.timeout-reversal.json<br>TC-014442 → TD-TC-014442.step1.purchase.json, TD-TC-014442.step2.timeout-reversal.json<br>TC-014443 → TD-TC-014443.step1.purchase.json, TD-TC-014443.step2.timeout-reversal.json, TD-TC-014443.step3.timeout-reversal.json, TD-TC-014443.step4.timeout-reversal.json<br>TC-014444 → TD-TC-014444.step1.purchase.json, TD-TC-014444.step2.reversal.json, TD-TC-014444.step3.totals.json<br>TC-014445 → TD-TC-014445.step1.purchase.json, TD-TC-014445.step2.totals.json<br>TC-014446 → TD-TC-014446.json<br>TC-014447 → TD-TC-014447.json<br>TC-014449 → TD-TC-014449.json<br>TC-014450 → TD-TC-014450.json<br>TC-014451 → TD-TC-014451.json<br>TC-014452 → TD-TC-014452.json<br>TC-014453 → TD-TC-014453.json<br>TC-014455 → TD-TC-014455.json<br>TC-014456 → TD-TC-014456.json<br>TC-014457 → TD-TC-014457.json<br>TC-014458 → TD-TC-014458.json<br>TC-014463 → TD-TC-014463.json<br>TC-014465 → TD-TC-014465.json<br>TC-014466 → TD-TC-014466.json<br>TC-014467 → TD-TC-014467.step1.purchase.json, TD-TC-014467.step2.reversal.json<br>TC-014468 → TD-TC-014468.step1.purchase.json, TD-TC-014468.step2.timeout-reversal.json<br>TC-014471 → TD-TC-014471.step1.purchase.json, TD-TC-014471.step2.timeout-reversal.json<br>TC-014472 → TD-TC-014472.step1.purchase.json, TD-TC-014472.step2.timeout-reversal.json<br>TC-014473 → TD-TC-014473.step1.purchase.json, TD-TC-014473.step2.timeout-reversal.json, TD-TC-014473.step3.timeout-reversal.json, TD-TC-014473.step4.timeout-reversal.json<br>TC-014474 → TD-TC-014474.step1.purchase.json, TD-TC-014474.step2.reversal.json, TD-TC-014474.step3.totals.json<br>TC-014475 → TD-TC-014475.step1.purchase.json, TD-TC-014475.step2.totals.json<br>TC-014476 → TD-TC-014476.json<br>TC-014477 → TD-TC-014477.json<br>TC-014479 → TD-TC-014479.json<br>TC-014480 → TD-TC-014480.json<br>TC-014481 → TD-TC-014481.json<br>TC-014482 → TD-TC-014482.json<br>TC-014483 → TD-TC-014483.json<br>TC-014485 → TD-TC-014485.json<br>TC-014486 → TD-TC-014486.json<br>TC-014487 → TD-TC-014487.json<br>TC-014488 → TD-TC-014488.json<br>TC-014493 → TD-TC-014493.json<br>TC-014494 → TD-TC-014494.json<br>TC-014495 → TD-TC-014495.step1.purchase.json, TD-TC-014495.step2.reversal.json<br>TC-014496 → TD-TC-014496.step1.purchase.json, TD-TC-014496.step2.timeout-reversal.json<br>TC-014499 → TD-TC-014499.step1.purchase.json, TD-TC-014499.step2.timeout-reversal.json<br>TC-014500 → TD-TC-014500.step1.purchase.json, TD-TC-014500.step2.timeout-reversal.json<br>TC-014501 → TD-TC-014501.step1.purchase.json, TD-TC-014501.step2.timeout-reversal.json, TD-TC-014501.step3.timeout-reversal.json, TD-TC-014501.step4.timeout-reversal.json<br>TC-014502 → TD-TC-014502.step1.purchase.json, TD-TC-014502.step2.reversal.json, TD-TC-014502.step3.totals.json<br>TC-014503 → TD-TC-014503.step1.purchase.json, TD-TC-014503.step2.totals.json<br>TC-014504 → TD-TC-014504.json<br>TC-014505 → TD-TC-014505.json<br>TC-014508 → TD-TC-014508.json<br>TC-014509 → TD-TC-014509.json<br>TC-014510 → TD-TC-014510.json<br>TC-014511 → TD-TC-014511.json<br>TC-014512 → TD-TC-014512.json<br>TC-014513 → TD-TC-014513.json<br>TC-014515 → TD-TC-014515.json<br>TC-014516 → TD-TC-014516.json<br>TC-014517 → TD-TC-014517.json<br>TC-014518 → TD-TC-014518.json<br>TC-014523 → TD-TC-014523.json<br>TC-014525 → TD-TC-014525.json<br>TC-014526 → TD-TC-014526.json<br>TC-014527 → TD-TC-014527.step1.purchase.json, TD-TC-014527.step2.reversal.json<br>TC-014528 → TD-TC-014528.step1.purchase.json, TD-TC-014528.step2.timeout-reversal.json<br>TC-014531 → TD-TC-014531.step1.purchase.json, TD-TC-014531.step2.timeout-reversal.json<br>TC-014532 → TD-TC-014532.step1.purchase.json, TD-TC-014532.step2.timeout-reversal.json<br>TC-014533 → TD-TC-014533.step1.purchase.json, TD-TC-014533.step2.timeout-reversal.json, TD-TC-014533.step3.timeout-reversal.json, TD-TC-014533.step4.timeout-reversal.json<br>TC-014534 → TD-TC-014534.step1.purchase.json, TD-TC-014534.step2.reversal.json, TD-TC-014534.step3.totals.json<br>TC-014535 → TD-TC-014535.step1.purchase.json, TD-TC-014535.step2.totals.json<br>TC-014536 → TD-TC-014536.json<br>TC-014537 → TD-TC-014537.json<br>TC-014539 → TD-TC-014539.step1.moto-purchase.json, TD-TC-014539.step2.moto-reversal.json<br>TC-014540 → TD-TC-014540.json<br>TC-014545 → TD-TC-014545.json<br>TC-014546 → TD-TC-014546.step1.moto-purchase.json, TD-TC-014546.step2.moto-reversal.json<br>TC-014547 → TD-TC-014547.step1.moto-purchase.json, TD-TC-014547.step2.timeout-reversal.json<br>TC-014550 → TD-TC-014550.step1.moto-purchase.json, TD-TC-014550.step2.timeout-reversal.json<br>TC-014551 → TD-TC-014551.step1.moto-purchase.json, TD-TC-014551.step2.moto-reversal.json, TD-TC-014551.step3.totals.json<br>TC-014552 → TD-TC-014552.step1.moto-purchase.json, TD-TC-014552.step2.totals.json<br>TC-014555 → TD-TC-014555.json<br>TC-014560 → TD-TC-014560.json<br>TC-014561 → TD-TC-014561.step1.moto-purchase.json, TD-TC-014561.step2.moto-reversal.json<br>TC-014562 → TD-TC-014562.step1.moto-purchase.json, TD-TC-014562.step2.timeout-reversal.json<br>TC-014565 → TD-TC-014565.step1.moto-purchase.json, TD-TC-014565.step2.timeout-reversal.json<br>TC-014566 → TD-TC-014566.step1.moto-purchase.json, TD-TC-014566.step2.moto-reversal.json, TD-TC-014566.step3.totals.json<br>TC-014567 → TD-TC-014567.step1.moto-purchase.json, TD-TC-014567.step2.totals.json<br>TC-014569 → TD-TC-014569.step1.auth-only.json, TD-TC-014569.step2.completion.json<br>TC-014570 → TD-TC-014570.json<br>TC-014573 → TD-TC-014573.step1.auth-only.json, TD-TC-014573.step2.completion.json<br>TC-014574 → TD-TC-014574.step1.auth-only.json, TD-TC-014574.step2.completion.json, TD-TC-014574.step3.reversal.json<br>TC-014575 → TD-TC-014575.step1.auth-only.json, TD-TC-014575.step2.completion.json, TD-TC-014575.step3.timeout-reversal.json<br>TC-014576 → TD-TC-014576.step1.auth-only.json, TD-TC-014576.step2.completion.json<br>TC-014577 → TD-TC-014577.step1.auth-only.json, TD-TC-014577.step2.completion.json<br>TC-014578 → TD-TC-014578.step1.auth-only.json, TD-TC-014578.step2.completion.json, TD-TC-014578.step3.totals.json<br>TC-014579 → TD-TC-014579.step1.auth-only.json, TD-TC-014579.step2.totals.json<br>TC-014583 → TD-TC-014583.json<br>TC-014586 → TD-TC-014586.step1.auth-only.json, TD-TC-014586.step2.completion.json<br>TC-014587 → TD-TC-014587.step1.auth-only.json, TD-TC-014587.step2.completion.json, TD-TC-014587.step3.reversal.json<br>TC-014588 → TD-TC-014588.step1.auth-only.json, TD-TC-014588.step2.completion.json, TD-TC-014588.step3.timeout-reversal.json<br>TC-014589 → TD-TC-014589.step1.auth-only.json, TD-TC-014589.step2.completion.json<br>TC-014590 → TD-TC-014590.step1.auth-only.json, TD-TC-014590.step2.completion.json<br>TC-014591 → TD-TC-014591.step1.auth-only.json, TD-TC-014591.step2.completion.json, TD-TC-014591.step3.totals.json<br>TC-014592 → TD-TC-014592.step1.auth-only.json, TD-TC-014592.step2.totals.json<br>TC-014596 → TD-TC-014596.json<br>TC-014599 → TD-TC-014599.step1.auth-only.json, TD-TC-014599.step2.completion.json<br>TC-014600 → TD-TC-014600.step1.auth-only.json, TD-TC-014600.step2.completion.json, TD-TC-014600.step3.reversal.json<br>TC-014601 → TD-TC-014601.step1.auth-only.json, TD-TC-014601.step2.completion.json, TD-TC-014601.step3.timeout-reversal.json<br>TC-014602 → TD-TC-014602.step1.auth-only.json, TD-TC-014602.step2.completion.json<br>TC-014603 → TD-TC-014603.step1.auth-only.json, TD-TC-014603.step2.completion.json<br>TC-014604 → TD-TC-014604.step1.auth-only.json, TD-TC-014604.step2.completion.json, TD-TC-014604.step3.totals.json<br>TC-014605 → TD-TC-014605.step1.auth-only.json, TD-TC-014605.step2.totals.json<br>TC-014609 → TD-TC-014609.json<br>TC-014612 → TD-TC-014612.step1.auth-only.json, TD-TC-014612.step2.completion.json<br>TC-014613 → TD-TC-014613.step1.auth-only.json, TD-TC-014613.step2.completion.json, TD-TC-014613.step3.reversal.json<br>TC-014614 → TD-TC-014614.step1.auth-only.json, TD-TC-014614.step2.completion.json, TD-TC-014614.step3.timeout-reversal.json<br>TC-014615 → TD-TC-014615.step1.auth-only.json, TD-TC-014615.step2.completion.json<br>TC-014616 → TD-TC-014616.step1.auth-only.json, TD-TC-014616.step2.completion.json<br>TC-014617 → TD-TC-014617.step1.auth-only.json, TD-TC-014617.step2.completion.json, TD-TC-014617.step3.totals.json<br>TC-014618 → TD-TC-014618.step1.auth-only.json, TD-TC-014618.step2.totals.json<br>TC-014622 → TD-TC-014622.json<br>TC-014625 → TD-TC-014625.step1.auth-only.json, TD-TC-014625.step2.completion.json<br>TC-014626 → TD-TC-014626.step1.auth-only.json, TD-TC-014626.step2.completion.json, TD-TC-014626.step3.reversal.json<br>TC-014627 → TD-TC-014627.step1.auth-only.json, TD-TC-014627.step2.completion.json, TD-TC-014627.step3.timeout-reversal.json<br>TC-014628 → TD-TC-014628.step1.auth-only.json, TD-TC-014628.step2.completion.json<br>TC-014629 → TD-TC-014629.step1.auth-only.json, TD-TC-014629.step2.completion.json<br>TC-014630 → TD-TC-014630.step1.auth-only.json, TD-TC-014630.step2.completion.json, TD-TC-014630.step3.totals.json<br>TC-014631 → TD-TC-014631.step1.auth-only.json, TD-TC-014631.step2.totals.json<br>TC-014634 → TD-TC-014634.json<br>TC-014637 → TD-TC-014637.step1.auth-only.json, TD-TC-014637.step2.completion.json<br>TC-014638 → TD-TC-014638.step1.auth-only.json, TD-TC-014638.step2.completion.json, TD-TC-014638.step3.reversal.json<br>TC-014639 → TD-TC-014639.step1.auth-only.json, TD-TC-014639.step2.completion.json, TD-TC-014639.step3.timeout-reversal.json<br>TC-014640 → TD-TC-014640.step1.auth-only.json, TD-TC-014640.step2.completion.json<br>TC-014641 → TD-TC-014641.step1.auth-only.json, TD-TC-014641.step2.completion.json<br>TC-014642 → TD-TC-014642.step1.auth-only.json, TD-TC-014642.step2.completion.json, TD-TC-014642.step3.totals.json<br>TC-014643 → TD-TC-014643.step1.auth-only.json, TD-TC-014643.step2.totals.json<br>TC-014647 → TD-TC-014647.json<br>TC-014650 → TD-TC-014650.step1.moto-auth-only.json, TD-TC-014650.step2.completion.json<br>TC-014651 → TD-TC-014651.step1.moto-auth-only.json, TD-TC-014651.step2.completion.json, TD-TC-014651.step3.totals.json<br>TC-014652 → TD-TC-014652.step1.moto-auth-only.json, TD-TC-014652.step2.totals.json<br>TC-014660 → TD-TC-014660.json<br>TC-014663 → TD-TC-014663.step1.moto-auth-only.json, TD-TC-014663.step2.completion.json<br>TC-014664 → TD-TC-014664.step1.moto-auth-only.json, TD-TC-014664.step2.completion.json, TD-TC-014664.step3.totals.json<br>TC-014665 → TD-TC-014665.step1.moto-auth-only.json, TD-TC-014665.step2.totals.json<br>TC-014668 → TD-TC-014668.step1.return.json, TD-TC-014668.step2.void-return.json<br>TC-014669 → TD-TC-014669.json<br>TC-014672 → TD-TC-014672.step1.return.json, TD-TC-014672.step2.void-return.json<br>TC-014674 → TD-TC-014674.step1.return.json, TD-TC-014674.step2.void-return.json, TD-TC-014674.step3.totals.json<br>TC-014675 → TD-TC-014675.step1.return.json, TD-TC-014675.step2.totals.json<br>TC-014678 → TD-TC-014678.json<br>TC-014681 → TD-TC-014681.step1.return.json, TD-TC-014681.step2.void-return.json<br>TC-014683 → TD-TC-014683.step1.return.json, TD-TC-014683.step2.void-return.json, TD-TC-014683.step3.totals.json<br>TC-014684 → TD-TC-014684.step1.return.json, TD-TC-014684.step2.totals.json<br>TC-014687 → TD-TC-014687.json<br>TC-014690 → TD-TC-014690.step1.return.json, TD-TC-014690.step2.void-return.json<br>TC-014692 → TD-TC-014692.step1.return.json, TD-TC-014692.step2.void-return.json, TD-TC-014692.step3.totals.json<br>TC-014693 → TD-TC-014693.step1.return.json, TD-TC-014693.step2.totals.json<br>TC-014696 → TD-TC-014696.json<br>TC-014699 → TD-TC-014699.step1.return.json, TD-TC-014699.step2.void-return.json<br>TC-014701 → TD-TC-014701.step1.return.json, TD-TC-014701.step2.void-return.json, TD-TC-014701.step3.totals.json<br>TC-014702 → TD-TC-014702.step1.return.json, TD-TC-014702.step2.totals.json<br>TC-014705 → TD-TC-014705.json<br>TC-014708 → TD-TC-014708.step1.return.json, TD-TC-014708.step2.void-return.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014711 → TD-TC-014711.step1.return.json, TD-TC-014711.step2.totals.json<br>TC-014713 → TD-TC-014713.json<br>TC-014716 → TD-TC-014716.step1.return.json, TD-TC-014716.step2.void-return.json<br>TC-014718 → TD-TC-014718.step1.return.json, TD-TC-014718.step2.void-return.json, TD-TC-014718.step3.totals.json<br>TC-014719 → TD-TC-014719.step1.return.json, TD-TC-014719.step2.totals.json<br>TC-014722 → TD-TC-014722.json<br>TC-014723 → TD-TC-014723.step1.account-verification.json, TD-TC-014723.step2.totals.json<br>TC-014726 → TD-TC-014726.json<br>TC-014727 → TD-TC-014727.step1.account-verification.json, TD-TC-014727.step2.totals.json<br>TC-014730 → TD-TC-014730.json<br>TC-014731 → TD-TC-014731.step1.account-verification.json, TD-TC-014731.step2.totals.json<br>TC-014734 → TD-TC-014734.json<br>TC-014735 → TD-TC-014735.step1.account-verification.json, TD-TC-014735.step2.totals.json<br>TC-014738 → TD-TC-014738.json<br>TC-014739 → TD-TC-014739.step1.account-verification.json, TD-TC-014739.step2.totals.json<br>TC-014741 → TD-TC-014741.json<br>TC-014742 → TD-TC-014742.step1.account-verification.json, TD-TC-014742.step2.totals.json<br>TC-014745 → TD-TC-014745.json<br>TC-014746 → TD-TC-014746.json<br>TC-014747 → TD-TC-014747.json<br>TC-014748 → TD-TC-014748.json<br>TC-014749 → TD-TC-014749.json<br>TC-014750 → TD-TC-014750.json<br>TC-014753 → TD-TC-014753.json<br>TC-014756 → TD-TC-014756.json<br>TC-014759 → TD-TC-014759.json<br>TC-014762 → TD-TC-014762.json<br>TC-014765 → TD-TC-014765.json<br>TC-014767 → TD-TC-014767.json<br>TC-014769 → TD-TC-014769.json<br>TC-014771 → TD-TC-014771.json<br>TC-014773 → TD-TC-014773.json<br>TC-014775 → TD-TC-014775.json<br>TC-014776 → TD-TC-014776.json<br>TC-014777 → TD-TC-014777.json<br>TC-014778 → TD-TC-014778.json<br>TC-014779 → TD-TC-014779.json<br>TC-014786 → TD-TC-014786.json<br>TC-014787 → TD-TC-014787.json<br>TC-014788 → TD-TC-014788.json<br>TC-014789 → TD-TC-014789.json<br>TC-014790 → TD-TC-014790.json<br>TC-014791 → TD-TC-014791.json<br>TC-014792 → TD-TC-014792.json<br>TC-014793 → TD-TC-014793.json<br>TC-014794 → TD-TC-014794.json<br>TC-014795 → TD-TC-014795.json<br>TC-014796 → TD-TC-014796.json<br>TC-014797 → TD-TC-014797.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-014356.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014357** (BR7_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014357.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5533127908951680`**<br>• **Card Discretionary Block Data** = **`27011010877551213510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-014357.json line 10](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014357.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-014479 → TD-TC-014479.json<br>TC-014480 → TD-TC-014480.json<br>TC-014481 → TD-TC-014481.json<br>TC-014482 → TD-TC-014482.json<br>TC-014483 → TD-TC-014483.json<br>TC-014485 → TD-TC-014485.json<br>TC-014486 → TD-TC-014486.json<br>TC-014487 → TD-TC-014487.json<br>TC-014488 → TD-TC-014488.json<br>TC-014493 → TD-TC-014493.json<br>TC-014494 → TD-TC-014494.json<br>TC-014495 → TD-TC-014495.step1.purchase.json, TD-TC-014495.step2.reversal.json<br>TC-014496 → TD-TC-014496.step1.purchase.json, TD-TC-014496.step2.timeout-reversal.json<br>TC-014499 → TD-TC-014499.step1.purchase.json, TD-TC-014499.step2.timeout-reversal.json<br>TC-014500 → TD-TC-014500.step1.purchase.json, TD-TC-014500.step2.timeout-reversal.json<br>TC-014501 → TD-TC-014501.step1.purchase.json, TD-TC-014501.step2.timeout-reversal.json, TD-TC-014501.step3.timeout-reversal.json, TD-TC-014501.step4.timeout-reversal.json<br>TC-014502 → TD-TC-014502.step1.purchase.json, TD-TC-014502.step2.reversal.json, TD-TC-014502.step3.totals.json<br>TC-014503 → TD-TC-014503.step1.purchase.json, TD-TC-014503.step2.totals.json<br>TC-014504 → TD-TC-014504.json<br>TC-014505 → TD-TC-014505.json<br>TC-014508 → TD-TC-014508.json<br>TC-014555 → TD-TC-014555.json<br>TC-014560 → TD-TC-014560.json<br>TC-014561 → TD-TC-014561.step1.moto-purchase.json, TD-TC-014561.step2.moto-reversal.json<br>TC-014562 → TD-TC-014562.step1.moto-purchase.json, TD-TC-014562.step2.timeout-reversal.json<br>TC-014565 → TD-TC-014565.step1.moto-purchase.json, TD-TC-014565.step2.timeout-reversal.json<br>TC-014566 → TD-TC-014566.step1.moto-purchase.json, TD-TC-014566.step2.moto-reversal.json, TD-TC-014566.step3.totals.json<br>TC-014567 → TD-TC-014567.step1.moto-purchase.json, TD-TC-014567.step2.totals.json<br>TC-014622 → TD-TC-014622.json<br>TC-014625 → TD-TC-014625.step1.auth-only.json, TD-TC-014625.step2.completion.json<br>TC-014626 → TD-TC-014626.step1.auth-only.json, TD-TC-014626.step2.completion.json, TD-TC-014626.step3.reversal.json<br>TC-014627 → TD-TC-014627.step1.auth-only.json, TD-TC-014627.step2.completion.json, TD-TC-014627.step3.timeout-reversal.json<br>TC-014628 → TD-TC-014628.step1.auth-only.json, TD-TC-014628.step2.completion.json<br>TC-014629 → TD-TC-014629.step1.auth-only.json, TD-TC-014629.step2.completion.json<br>TC-014630 → TD-TC-014630.step1.auth-only.json, TD-TC-014630.step2.completion.json, TD-TC-014630.step3.totals.json<br>TC-014631 → TD-TC-014631.step1.auth-only.json, TD-TC-014631.step2.totals.json<br>TC-014660 → TD-TC-014660.json<br>TC-014663 → TD-TC-014663.step1.moto-auth-only.json, TD-TC-014663.step2.completion.json<br>TC-014664 → TD-TC-014664.step1.moto-auth-only.json, TD-TC-014664.step2.completion.json, TD-TC-014664.step3.totals.json<br>TC-014665 → TD-TC-014665.step1.moto-auth-only.json, TD-TC-014665.step2.totals.json<br>TC-014705 → TD-TC-014705.json<br>TC-014708 → TD-TC-014708.step1.return.json, TD-TC-014708.step2.void-return.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014711 → TD-TC-014711.step1.return.json, TD-TC-014711.step2.totals.json<br>TC-014738 → TD-TC-014738.json<br>TC-014739 → TD-TC-014739.step1.account-verification.json, TD-TC-014739.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569330954842947`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`144791`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-014479.json line 27](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014479.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-014383 → TD-TC-014383.step1.purchase.json, TD-TC-014383.step2.totals.json<br>TC-014415 → TD-TC-014415.step1.purchase.json, TD-TC-014415.step2.totals.json<br>TC-014445 → TD-TC-014445.step1.purchase.json, TD-TC-014445.step2.totals.json<br>TC-014475 → TD-TC-014475.step1.purchase.json, TD-TC-014475.step2.totals.json<br>TC-014503 → TD-TC-014503.step1.purchase.json, TD-TC-014503.step2.totals.json<br>TC-014535 → TD-TC-014535.step1.purchase.json, TD-TC-014535.step2.totals.json<br>TC-014552 → TD-TC-014552.step1.moto-purchase.json, TD-TC-014552.step2.totals.json<br>TC-014567 → TD-TC-014567.step1.moto-purchase.json, TD-TC-014567.step2.totals.json<br>TC-014578 → TD-TC-014578.step1.auth-only.json, TD-TC-014578.step2.completion.json, TD-TC-014578.step3.totals.json<br>TC-014579 → TD-TC-014579.step1.auth-only.json, TD-TC-014579.step2.totals.json<br>TC-014591 → TD-TC-014591.step1.auth-only.json, TD-TC-014591.step2.completion.json, TD-TC-014591.step3.totals.json<br>TC-014592 → TD-TC-014592.step1.auth-only.json, TD-TC-014592.step2.totals.json<br>TC-014604 → TD-TC-014604.step1.auth-only.json, TD-TC-014604.step2.completion.json, TD-TC-014604.step3.totals.json<br>TC-014605 → TD-TC-014605.step1.auth-only.json, TD-TC-014605.step2.totals.json<br>TC-014617 → TD-TC-014617.step1.auth-only.json, TD-TC-014617.step2.completion.json, TD-TC-014617.step3.totals.json<br>TC-014618 → TD-TC-014618.step1.auth-only.json, TD-TC-014618.step2.totals.json<br>TC-014630 → TD-TC-014630.step1.auth-only.json, TD-TC-014630.step2.completion.json, TD-TC-014630.step3.totals.json<br>TC-014631 → TD-TC-014631.step1.auth-only.json, TD-TC-014631.step2.totals.json<br>TC-014642 → TD-TC-014642.step1.auth-only.json, TD-TC-014642.step2.completion.json, TD-TC-014642.step3.totals.json<br>TC-014643 → TD-TC-014643.step1.auth-only.json, TD-TC-014643.step2.totals.json<br>TC-014651 → TD-TC-014651.step1.moto-auth-only.json, TD-TC-014651.step2.completion.json, TD-TC-014651.step3.totals.json<br>TC-014652 → TD-TC-014652.step1.moto-auth-only.json, TD-TC-014652.step2.totals.json<br>TC-014664 → TD-TC-014664.step1.moto-auth-only.json, TD-TC-014664.step2.completion.json, TD-TC-014664.step3.totals.json<br>TC-014665 → TD-TC-014665.step1.moto-auth-only.json, TD-TC-014665.step2.totals.json<br>TC-014674 → TD-TC-014674.step1.return.json, TD-TC-014674.step2.void-return.json, TD-TC-014674.step3.totals.json<br>TC-014675 → TD-TC-014675.step1.return.json, TD-TC-014675.step2.totals.json<br>TC-014683 → TD-TC-014683.step1.return.json, TD-TC-014683.step2.void-return.json, TD-TC-014683.step3.totals.json<br>TC-014684 → TD-TC-014684.step1.return.json, TD-TC-014684.step2.totals.json<br>TC-014692 → TD-TC-014692.step1.return.json, TD-TC-014692.step2.void-return.json, TD-TC-014692.step3.totals.json<br>TC-014693 → TD-TC-014693.step1.return.json, TD-TC-014693.step2.totals.json<br>TC-014701 → TD-TC-014701.step1.return.json, TD-TC-014701.step2.void-return.json, TD-TC-014701.step3.totals.json<br>TC-014702 → TD-TC-014702.step1.return.json, TD-TC-014702.step2.totals.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014711 → TD-TC-014711.step1.return.json, TD-TC-014711.step2.totals.json<br>TC-014718 → TD-TC-014718.step1.return.json, TD-TC-014718.step2.void-return.json, TD-TC-014718.step3.totals.json<br>TC-014719 → TD-TC-014719.step1.return.json, TD-TC-014719.step2.totals.json<br>TC-014723 → TD-TC-014723.step1.account-verification.json, TD-TC-014723.step2.totals.json<br>TC-014727 → TD-TC-014727.step1.account-verification.json, TD-TC-014727.step2.totals.json<br>TC-014731 → TD-TC-014731.step1.account-verification.json, TD-TC-014731.step2.totals.json<br>TC-014735 → TD-TC-014735.step1.account-verification.json, TD-TC-014735.step2.totals.json<br>TC-014739 → TD-TC-014739.step1.account-verification.json, TD-TC-014739.step2.totals.json<br>TC-014742 → TD-TC-014742.step1.account-verification.json, TD-TC-014742.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'PR  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014383** (BR7_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-014383.step1.purchase.json`, `TD-TC-014383.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014383.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568389035139302`**<br>• **Card Discretionary Block Data** = **`28041019737300445310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143831`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014383.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ILZI7WQ5`**<br>• **Software Version** = **`BJ9U3HWE`**<br>• **Firmware Version** = **`R4XMSBJ1`**<br>• **Sequence Number** = **`143832`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-014383.step2.totals.json line 20](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014383.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-014387 → TD-TC-014387.json<br>TC-014787 → TD-TC-014787.json<br>TC-014793 → TD-TC-014793.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014387** (BR7_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-014387.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5564736275889893`**<br>• **Card Discretionary Block Data** = **`3101`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-014387.json line 23](<../../../../30_11_11_full_run/valero_proprietary/test_data/TD-TC-014387.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-014375 → TD-TC-014375.step1.purchase.json, TD-TC-014375.step2.reversal.json<br>TC-014376 → TD-TC-014376.step1.purchase.json, TD-TC-014376.step2.timeout-reversal.json<br>TC-014377 → TD-TC-014377.step1.purchase.json, TD-TC-014377.step2.timeout-reversal.json, TD-TC-014377.step3.timeout-reversal.json<br>TC-014379 → TD-TC-014379.step1.purchase.json, TD-TC-014379.step2.timeout-reversal.json<br>TC-014380 → TD-TC-014380.step1.purchase.json, TD-TC-014380.step2.timeout-reversal.json<br>TC-014381 → TD-TC-014381.step1.purchase.json, TD-TC-014381.step2.timeout-reversal.json, TD-TC-014381.step3.timeout-reversal.json, TD-TC-014381.step4.timeout-reversal.json<br>TC-014382 → TD-TC-014382.step1.purchase.json, TD-TC-014382.step2.reversal.json, TD-TC-014382.step3.totals.json<br>TC-014387 → TD-TC-014387.json<br>TC-014407 → TD-TC-014407.step1.purchase.json, TD-TC-014407.step2.reversal.json<br>TC-014408 → TD-TC-014408.step1.purchase.json, TD-TC-014408.step2.timeout-reversal.json<br>TC-014409 → TD-TC-014409.step1.purchase.json, TD-TC-014409.step2.timeout-reversal.json, TD-TC-014409.step3.timeout-reversal.json<br>TC-014411 → TD-TC-014411.step1.purchase.json, TD-TC-014411.step2.timeout-reversal.json<br>TC-014412 → TD-TC-014412.step1.purchase.json, TD-TC-014412.step2.timeout-reversal.json<br>TC-014413 → TD-TC-014413.step1.purchase.json, TD-TC-014413.step2.timeout-reversal.json, TD-TC-014413.step3.timeout-reversal.json, TD-TC-014413.step4.timeout-reversal.json<br>TC-014414 → TD-TC-014414.step1.purchase.json, TD-TC-014414.step2.reversal.json, TD-TC-014414.step3.totals.json<br>TC-014437 → TD-TC-014437.step1.purchase.json, TD-TC-014437.step2.reversal.json<br>TC-014438 → TD-TC-014438.step1.purchase.json, TD-TC-014438.step2.timeout-reversal.json<br>TC-014439 → TD-TC-014439.step1.purchase.json, TD-TC-014439.step2.timeout-reversal.json, TD-TC-014439.step3.timeout-reversal.json<br>TC-014441 → TD-TC-014441.step1.purchase.json, TD-TC-014441.step2.timeout-reversal.json<br>TC-014442 → TD-TC-014442.step1.purchase.json, TD-TC-014442.step2.timeout-reversal.json<br>TC-014443 → TD-TC-014443.step1.purchase.json, TD-TC-014443.step2.timeout-reversal.json, TD-TC-014443.step3.timeout-reversal.json, TD-TC-014443.step4.timeout-reversal.json<br>TC-014444 → TD-TC-014444.step1.purchase.json, TD-TC-014444.step2.reversal.json, TD-TC-014444.step3.totals.json<br>TC-014467 → TD-TC-014467.step1.purchase.json, TD-TC-014467.step2.reversal.json<br>TC-014468 → TD-TC-014468.step1.purchase.json, TD-TC-014468.step2.timeout-reversal.json<br>TC-014469 → TD-TC-014469.step1.purchase.json, TD-TC-014469.step2.timeout-reversal.json, TD-TC-014469.step3.timeout-reversal.json<br>TC-014471 → TD-TC-014471.step1.purchase.json, TD-TC-014471.step2.timeout-reversal.json<br>TC-014472 → TD-TC-014472.step1.purchase.json, TD-TC-014472.step2.timeout-reversal.json<br>TC-014473 → TD-TC-014473.step1.purchase.json, TD-TC-014473.step2.timeout-reversal.json, TD-TC-014473.step3.timeout-reversal.json, TD-TC-014473.step4.timeout-reversal.json<br>TC-014474 → TD-TC-014474.step1.purchase.json, TD-TC-014474.step2.reversal.json, TD-TC-014474.step3.totals.json<br>TC-014495 → TD-TC-014495.step1.purchase.json, TD-TC-014495.step2.reversal.json<br>TC-014496 → TD-TC-014496.step1.purchase.json, TD-TC-014496.step2.timeout-reversal.json<br>TC-014497 → TD-TC-014497.step1.purchase.json, TD-TC-014497.step2.timeout-reversal.json, TD-TC-014497.step3.timeout-reversal.json<br>TC-014499 → TD-TC-014499.step1.purchase.json, TD-TC-014499.step2.timeout-reversal.json<br>TC-014500 → TD-TC-014500.step1.purchase.json, TD-TC-014500.step2.timeout-reversal.json<br>TC-014501 → TD-TC-014501.step1.purchase.json, TD-TC-014501.step2.timeout-reversal.json, TD-TC-014501.step3.timeout-reversal.json, TD-TC-014501.step4.timeout-reversal.json<br>TC-014502 → TD-TC-014502.step1.purchase.json, TD-TC-014502.step2.reversal.json, TD-TC-014502.step3.totals.json<br>TC-014527 → TD-TC-014527.step1.purchase.json, TD-TC-014527.step2.reversal.json<br>TC-014528 → TD-TC-014528.step1.purchase.json, TD-TC-014528.step2.timeout-reversal.json<br>TC-014529 → TD-TC-014529.step1.purchase.json, TD-TC-014529.step2.timeout-reversal.json, TD-TC-014529.step3.timeout-reversal.json<br>TC-014531 → TD-TC-014531.step1.purchase.json, TD-TC-014531.step2.timeout-reversal.json<br>TC-014532 → TD-TC-014532.step1.purchase.json, TD-TC-014532.step2.timeout-reversal.json<br>TC-014533 → TD-TC-014533.step1.purchase.json, TD-TC-014533.step2.timeout-reversal.json, TD-TC-014533.step3.timeout-reversal.json, TD-TC-014533.step4.timeout-reversal.json<br>TC-014534 → TD-TC-014534.step1.purchase.json, TD-TC-014534.step2.reversal.json, TD-TC-014534.step3.totals.json<br>TC-014539 → TD-TC-014539.step1.moto-purchase.json, TD-TC-014539.step2.moto-reversal.json<br>TC-014546 → TD-TC-014546.step1.moto-purchase.json, TD-TC-014546.step2.moto-reversal.json<br>TC-014547 → TD-TC-014547.step1.moto-purchase.json, TD-TC-014547.step2.timeout-reversal.json<br>TC-014548 → TD-TC-014548.step1.moto-purchase.json, TD-TC-014548.step2.moto-reversal.json, TD-TC-014548.step3.moto-reversal.json<br>TC-014549 → TD-TC-014549.step1.moto-purchase.json, TD-TC-014549.step2.timeout-reversal.json, TD-TC-014549.step3.timeout-reversal.json<br>TC-014550 → TD-TC-014550.step1.moto-purchase.json, TD-TC-014550.step2.timeout-reversal.json<br>TC-014551 → TD-TC-014551.step1.moto-purchase.json, TD-TC-014551.step2.moto-reversal.json, TD-TC-014551.step3.totals.json<br>TC-014561 → TD-TC-014561.step1.moto-purchase.json, TD-TC-014561.step2.moto-reversal.json<br>TC-014562 → TD-TC-014562.step1.moto-purchase.json, TD-TC-014562.step2.timeout-reversal.json<br>TC-014563 → TD-TC-014563.step1.moto-purchase.json, TD-TC-014563.step2.moto-reversal.json, TD-TC-014563.step3.moto-reversal.json<br>TC-014564 → TD-TC-014564.step1.moto-purchase.json, TD-TC-014564.step2.timeout-reversal.json, TD-TC-014564.step3.timeout-reversal.json<br>TC-014565 → TD-TC-014565.step1.moto-purchase.json, TD-TC-014565.step2.timeout-reversal.json<br>TC-014566 → TD-TC-014566.step1.moto-purchase.json, TD-TC-014566.step2.moto-reversal.json, TD-TC-014566.step3.totals.json<br>TC-014574 → TD-TC-014574.step1.auth-only.json, TD-TC-014574.step2.completion.json, TD-TC-014574.step3.reversal.json<br>TC-014575 → TD-TC-014575.step1.auth-only.json, TD-TC-014575.step2.completion.json, TD-TC-014575.step3.timeout-reversal.json<br>TC-014587 → TD-TC-014587.step1.auth-only.json, TD-TC-014587.step2.completion.json, TD-TC-014587.step3.reversal.json<br>TC-014588 → TD-TC-014588.step1.auth-only.json, TD-TC-014588.step2.completion.json, TD-TC-014588.step3.timeout-reversal.json<br>TC-014600 → TD-TC-014600.step1.auth-only.json, TD-TC-014600.step2.completion.json, TD-TC-014600.step3.reversal.json<br>TC-014601 → TD-TC-014601.step1.auth-only.json, TD-TC-014601.step2.completion.json, TD-TC-014601.step3.timeout-reversal.json<br>TC-014613 → TD-TC-014613.step1.auth-only.json, TD-TC-014613.step2.completion.json, TD-TC-014613.step3.reversal.json<br>TC-014614 → TD-TC-014614.step1.auth-only.json, TD-TC-014614.step2.completion.json, TD-TC-014614.step3.timeout-reversal.json<br>TC-014626 → TD-TC-014626.step1.auth-only.json, TD-TC-014626.step2.completion.json, TD-TC-014626.step3.reversal.json<br>TC-014627 → TD-TC-014627.step1.auth-only.json, TD-TC-014627.step2.completion.json, TD-TC-014627.step3.timeout-reversal.json<br>TC-014638 → TD-TC-014638.step1.auth-only.json, TD-TC-014638.step2.completion.json, TD-TC-014638.step3.reversal.json<br>TC-014639 → TD-TC-014639.step1.auth-only.json, TD-TC-014639.step2.completion.json, TD-TC-014639.step3.timeout-reversal.json<br>TC-014668 → TD-TC-014668.step1.return.json, TD-TC-014668.step2.void-return.json<br>TC-014669 → TD-TC-014669.json<br>TC-014670 → TD-TC-014670.step1.return.json, TD-TC-014670.step2.void-return.json<br>TC-014671 → TD-TC-014671.step1.return.json, TD-TC-014671.step2.void-return.json<br>TC-014672 → TD-TC-014672.step1.return.json, TD-TC-014672.step2.void-return.json<br>TC-014673 → TD-TC-014673.step1.return.json, TD-TC-014673.step2.void-return.json, TD-TC-014673.step3.void-return.json<br>TC-014674 → TD-TC-014674.step1.return.json, TD-TC-014674.step2.void-return.json, TD-TC-014674.step3.totals.json<br>TC-014675 → TD-TC-014675.step1.return.json, TD-TC-014675.step2.totals.json<br>TC-014678 → TD-TC-014678.json<br>TC-014679 → TD-TC-014679.step1.return.json, TD-TC-014679.step2.void-return.json<br>TC-014680 → TD-TC-014680.step1.return.json, TD-TC-014680.step2.void-return.json<br>TC-014681 → TD-TC-014681.step1.return.json, TD-TC-014681.step2.void-return.json<br>TC-014682 → TD-TC-014682.step1.return.json, TD-TC-014682.step2.void-return.json, TD-TC-014682.step3.void-return.json<br>TC-014683 → TD-TC-014683.step1.return.json, TD-TC-014683.step2.void-return.json, TD-TC-014683.step3.totals.json<br>TC-014684 → TD-TC-014684.step1.return.json, TD-TC-014684.step2.totals.json<br>TC-014687 → TD-TC-014687.json<br>TC-014688 → TD-TC-014688.step1.return.json, TD-TC-014688.step2.void-return.json<br>TC-014689 → TD-TC-014689.step1.return.json, TD-TC-014689.step2.void-return.json<br>TC-014690 → TD-TC-014690.step1.return.json, TD-TC-014690.step2.void-return.json<br>TC-014691 → TD-TC-014691.step1.return.json, TD-TC-014691.step2.void-return.json, TD-TC-014691.step3.void-return.json<br>TC-014692 → TD-TC-014692.step1.return.json, TD-TC-014692.step2.void-return.json, TD-TC-014692.step3.totals.json<br>TC-014693 → TD-TC-014693.step1.return.json, TD-TC-014693.step2.totals.json<br>TC-014696 → TD-TC-014696.json<br>TC-014697 → TD-TC-014697.step1.return.json, TD-TC-014697.step2.void-return.json<br>TC-014698 → TD-TC-014698.step1.return.json, TD-TC-014698.step2.void-return.json<br>TC-014699 → TD-TC-014699.step1.return.json, TD-TC-014699.step2.void-return.json<br>TC-014700 → TD-TC-014700.step1.return.json, TD-TC-014700.step2.void-return.json, TD-TC-014700.step3.void-return.json<br>TC-014701 → TD-TC-014701.step1.return.json, TD-TC-014701.step2.void-return.json, TD-TC-014701.step3.totals.json<br>TC-014702 → TD-TC-014702.step1.return.json, TD-TC-014702.step2.totals.json<br>TC-014705 → TD-TC-014705.json<br>TC-014706 → TD-TC-014706.step1.return.json, TD-TC-014706.step2.void-return.json<br>TC-014707 → TD-TC-014707.step1.return.json, TD-TC-014707.step2.void-return.json<br>TC-014708 → TD-TC-014708.step1.return.json, TD-TC-014708.step2.void-return.json<br>TC-014709 → TD-TC-014709.step1.return.json, TD-TC-014709.step2.void-return.json, TD-TC-014709.step3.void-return.json<br>TC-014710 → TD-TC-014710.step1.return.json, TD-TC-014710.step2.void-return.json, TD-TC-014710.step3.totals.json<br>TC-014711 → TD-TC-014711.step1.return.json, TD-TC-014711.step2.totals.json<br>TC-014713 → TD-TC-014713.json<br>TC-014714 → TD-TC-014714.step1.return.json, TD-TC-014714.step2.void-return.json<br>TC-014715 → TD-TC-014715.step1.return.json, TD-TC-014715.step2.void-return.json<br>TC-014716 → TD-TC-014716.step1.return.json, TD-TC-014716.step2.void-return.json<br>TC-014717 → TD-TC-014717.step1.return.json, TD-TC-014717.step2.void-return.json, TD-TC-014717.step3.void-return.json<br>TC-014718 → TD-TC-014718.step1.return.json, TD-TC-014718.step2.void-return.json, TD-TC-014718.step3.totals.json<br>TC-014719 → TD-TC-014719.step1.return.json, TD-TC-014719.step2.totals.json<br>TC-014722 → TD-TC-014722.json<br>TC-014723 → TD-TC-014723.step1.account-verification.json, TD-TC-014723.step2.totals.json<br>TC-014726 → TD-TC-014726.json<br>TC-014727 → TD-TC-014727.step1.account-verification.json, TD-TC-014727.step2.totals.json<br>TC-014730 → TD-TC-014730.json<br>TC-014731 → TD-TC-014731.step1.account-verification.json, TD-TC-014731.step2.totals.json<br>TC-014734 → TD-TC-014734.json<br>TC-014735 → TD-TC-014735.step1.account-verification.json, TD-TC-014735.step2.totals.json<br>TC-014738 → TD-TC-014738.json<br>TC-014739 → TD-TC-014739.step1.account-verification.json, TD-TC-014739.step2.totals.json<br>TC-014741 → TD-TC-014741.json<br>TC-014742 → TD-TC-014742.step1.account-verification.json, TD-TC-014742.step2.totals.json<br>TC-014751 → TD-TC-014751.step1.purchase.json, TD-TC-014751.step2.reversal.json, TD-TC-014751.step3.reversal.json<br>TC-014754 → TD-TC-014754.step1.purchase.json, TD-TC-014754.step2.reversal.json, TD-TC-014754.step3.reversal.json<br>TC-014757 → TD-TC-014757.step1.purchase.json, TD-TC-014757.step2.reversal.json, TD-TC-014757.step3.reversal.json<br>TC-014760 → TD-TC-014760.step1.purchase.json, TD-TC-014760.step2.reversal.json, TD-TC-014760.step3.reversal.json<br>TC-014763 → TD-TC-014763.step1.purchase.json, TD-TC-014763.step2.reversal.json, TD-TC-014763.step3.reversal.json<br>TC-014775 → TD-TC-014775.json<br>TC-014776 → TD-TC-014776.json<br>TC-014777 → TD-TC-014777.json<br>TC-014778 → TD-TC-014778.json<br>TC-014779 → TD-TC-014779.json<br>TC-014787 → TD-TC-014787.json<br>TC-014793 → TD-TC-014793.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-014356.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014375** (BR7_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-014375.step1.purchase.json`, `TD-TC-014375.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014375.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561995231002974`**<br>• **Card Discretionary Block Data** = **`29071013602187520810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014375.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5561995231002974`**<br>• **Card Discretionary Block Data** = **`2907`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143751`**<br>• **Approval Number** = **`K3PHIS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/valero_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-014357 → TD-TC-014357.json<br>TC-014363 → TD-TC-014363.json<br>TC-014371 → TD-TC-014371.json<br>TC-014389 → TD-TC-014389.json<br>TC-014395 → TD-TC-014395.json<br>TC-014403 → TD-TC-014403.json<br>TC-014419 → TD-TC-014419.json<br>TC-014425 → TD-TC-014425.json<br>TC-014433 → TD-TC-014433.json<br>TC-014449 → TD-TC-014449.json<br>TC-014455 → TD-TC-014455.json<br>TC-014463 → TD-TC-014463.json<br>TC-014479 → TD-TC-014479.json<br>TC-014485 → TD-TC-014485.json<br>TC-014493 → TD-TC-014493.json<br>TC-014509 → TD-TC-014509.json<br>TC-014515 → TD-TC-014515.json<br>TC-014523 → TD-TC-014523.json<br>TC-014780 → TD-TC-014780.json<br>TC-014781 → TD-TC-014781.json<br>TC-014782 → TD-TC-014782.json<br>TC-014783 → TD-TC-014783.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014357** (BR7_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014357.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533127908951680`**<br>• **Card Discretionary Block Data** = **`27011010877551213510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/valero_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 034.**<br><br>Worklist main A7 (30-11): opened TD-TC-014479/80/81; the rule is about data returned in the response, which a request cannot certify (request has no I-049/18) - NEEDS_SME.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3<br><br>**Recorded review:** `d00055af`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 034`<br><br>**Step 2: What the test data sends / setup.** `Request T049 L=004 D=021C (sub-table 02 only); no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-014479/80/81; the rule is about data returned in the response, which a request cannot certify (request has no I-049/18) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 038.**<br><br>Worklist main A8 (30-11): opened TD-TC-014479/80/81; response-side rule (K-table), cannot be certified from the request - NEEDS_SME.<br><br>**Action:** Table 038 returned for MasterCard/Maestro with I-049/22 = Y, otherwise absent<br><br>**Recorded review:** `371c94b4`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 038`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/22; card type 050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-014479/80/81; response-side rule (K-table), cannot be certified from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 038 returned for MasterCard/Maestro with I-049/22 = Y, otherwise absent

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 039.**<br><br>Worklist main A9 (30-11): opened TD-TC-014479/80/81; rule governs response content (K-table), not certifiable from the request - NEEDS_SME.<br><br>**Action:** Table 039 only when request had I-049/26<br><br>**Recorded review:** `f9086512`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 039`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-014479/80/81; rule governs response content (K-table), not certifiable from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 039 only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 044.**<br><br>Worklist main A10 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `c98ad082`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 044`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 045.**<br><br>Worklist main A11 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `2a8e5039`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 045`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 046.**<br><br>Worklist main A12 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `bbd70a42`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 046`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Info → Table 047.**<br><br>Worklist main A13 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME.<br><br>**Action:** Table 047 returned only for Visa with I-049/30 in request<br><br>**Recorded review:** `c245dcf9`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Info → Table 047`<br><br>**Step 2: What the test data sends / setup.** `Request T049 D=021C, no I-049/30; card type 050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-014479/80/81; response-side rule, cannot be certified from the request - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30 in request

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-014648`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened both steps; Appendix G gives B = Mail/Phone Authorization Only and 6 = Mail/Phone Purchase but no rule states how a B authorization is completed, and the test case itself flags it as an SME question.<br><br>**Action:** Completion code of a Mail/Phone Authorization Only - to confirm with BUYPASS<br><br>**Recorded review:** `ddcfa192`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014648** (BR7_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014648.step1.moto-auth-only.json`, `TD-TC-014648.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014648.step2.completion.json → Segment 100 → PromptCode.TransactionType`<br><br>**Step 2: What the test data sends / setup.** `6 (after step 1 Transaction Type B)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps; Appendix G gives B = Mail/Phone Authorization Only and 6 = Mail/Phone Purchase but no rule states how a B authorization is completed, and the test case itself flags it as an SME question. ⚠️<br><br>**Step 4: Action.** Completion code of a Mail/Phone Authorization Only - to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-014356`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened test case line 1; the reversal step accepts several codes with no stated host setup - per precedent NEEDS_SME.<br><br>**Action:** One stated Response Code<br><br>**Recorded review:** `2e6d784d`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014356** (BR7_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-014356.step1.purchase.json`, `TD-TC-014356.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `null / any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened test case line 1; the reversal step accepts several codes with no stated host setup - per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** One stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-014479`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-014479 and sidecar; Element 12 rules give MMYY only for manually keyed cards and no rule states the format for stored credentials (entry mode 10) - NEEDS_SME.<br><br>**Action:** Expiry format for stored credentials - to confirm<br><br>**Recorded review:** `7488dcc4`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014479** (BR7_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014479.json → Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0627 with Table 005 entry mode 101 (COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-014479 and sidecar; Element 12 rules give MMYY only for manually keyed cards and no rule states the format for stored credentials (entry mode 10) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Expiry format for stored credentials - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-014578`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened the three steps; CODE-RULE-053 only excludes AO from the grand total and does not say whether a completed AO still appears in an AO bucket - NEEDS_SME.<br><br>**Action:** Whether an AO bucket is sent after the AO is completed - to confirm<br><br>**Recorded review:** `065f015c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014578** (BR7_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014578.step1.auth-only.json`, `TD-TC-014578.step2.completion.json`, `TD-TC-014578.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014578.step3.totals.json → Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `PR only, no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the three steps; CODE-RULE-053 only excludes AO from the grand total and does not say whether a completed AO still appears in an AO bucket - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Whether an AO bucket is sent after the AO is completed - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-014675`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened both steps and the sidecar; CODE-RULE-052 gives Merchandise Return +count/-amount but no rule defines a sign for a negative totals amount - NEEDS_SME.<br><br>**Action:** Negative net amount whose representation ATL105 does not state<br><br>**Recorded review:** `fa85c51a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014675** (BR7_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-014675.step1.return.json`, `TD-TC-014675.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014675.step2.totals.json → Segment 105`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both steps and the sidecar; CODE-RULE-052 gives Merchandise Return +count/-amount but no rule defines a sign for a negative totals amount - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Negative net amount whose representation ATL105 does not state

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-014370 → TD-TC-014370.step1.purchase.json, TD-TC-014370.step2.timeout-reversal.json<br>TC-014400 → TD-TC-014400.step1.purchase.json, TD-TC-014400.step2.reversal.json<br>TC-014402 → TD-TC-014402.step1.purchase.json, TD-TC-014402.step2.timeout-reversal.json<br>TC-014430 → TD-TC-014430.step1.purchase.json, TD-TC-014430.step2.reversal.json<br>TC-014432 → TD-TC-014432.step1.purchase.json, TD-TC-014432.step2.timeout-reversal.json<br>TC-014460 → TD-TC-014460.step1.purchase.json, TD-TC-014460.step2.reversal.json<br>TC-014462 → TD-TC-014462.step1.purchase.json, TD-TC-014462.step2.timeout-reversal.json<br>TC-014490 → TD-TC-014490.step1.purchase.json, TD-TC-014490.step2.reversal.json<br>TC-014492 → TD-TC-014492.step1.purchase.json, TD-TC-014492.step2.timeout-reversal.json<br>TC-014520 → TD-TC-014520.step1.purchase.json, TD-TC-014520.step2.reversal.json<br>TC-014522 → TD-TC-014522.step1.purchase.json, TD-TC-014522.step2.timeout-reversal.json<br>TC-014542 → TD-TC-014542.step1.moto-purchase.json, TD-TC-014542.step2.moto-reversal.json<br>TC-014544 → TD-TC-014544.step1.moto-purchase.json, TD-TC-014544.step2.timeout-reversal.json<br>TC-014557 → TD-TC-014557.step1.moto-purchase.json, TD-TC-014557.step2.moto-reversal.json<br>TC-014559 → TD-TC-014559.step1.moto-purchase.json, TD-TC-014559.step2.timeout-reversal.json<br>TC-014572 → TD-TC-014572.step1.auth-only.json, TD-TC-014572.step2.completion.json<br>TC-014585 → TD-TC-014585.step1.auth-only.json, TD-TC-014585.step2.completion.json<br>TC-014598 → TD-TC-014598.step1.auth-only.json, TD-TC-014598.step2.completion.json<br>TC-014611 → TD-TC-014611.step1.auth-only.json, TD-TC-014611.step2.completion.json<br>TC-014624 → TD-TC-014624.step1.auth-only.json, TD-TC-014624.step2.completion.json<br>TC-014636 → TD-TC-014636.step1.auth-only.json, TD-TC-014636.step2.completion.json<br>TC-014649 → TD-TC-014649.step1.moto-auth-only.json, TD-TC-014649.step2.completion.json<br>TC-014662 → TD-TC-014662.step1.moto-auth-only.json, TD-TC-014662.step2.completion.json<br>TC-014671 → TD-TC-014671.step1.return.json, TD-TC-014671.step2.void-return.json<br>TC-014680 → TD-TC-014680.step1.return.json, TD-TC-014680.step2.void-return.json<br>TC-014689 → TD-TC-014689.step1.return.json, TD-TC-014689.step2.void-return.json<br>TC-014698 → TD-TC-014698.step1.return.json, TD-TC-014698.step2.void-return.json<br>TC-014707 → TD-TC-014707.step1.return.json, TD-TC-014707.step2.void-return.json<br>TC-014715 → TD-TC-014715.step1.return.json, TD-TC-014715.step2.void-return.json<br>TC-014781 → TD-TC-014781.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014370** (BR7_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-014370.step1.purchase.json`, `TD-TC-014370.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014370.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-014367`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both steps; Appendix E 2b (compendium p.274) lists 050 Valero Energy Corporation Proprietary, so Prompt Code 0050 is valid for this Valero proprietary BR; the 'not 020 Credit' finding is a false positive.<br><br>**Conclusion:** Transaction Type 0 + Card Type 050 (Valero Energy Corporation Proprietary)<br><br>**Recorded review:** `e1df7863`; **REJECTED**; confidence `high`; rules read: CODE-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014367** (BR7_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014367.step1.purchase.json`, `TD-TC-014367.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014367.step1.purchase.json → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both steps; Appendix E 2b (compendium p.274) lists 050 Valero Energy Corporation Proprietary, so Prompt Code 0050 is valid for this Valero proprietary BR; the 'not 020 Credit' finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type 0 + Card Type 050 (Valero Energy Corporation Proprietary)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-014356`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened both steps; Appendix E 2b (compendium p.274) lists 050 Valero Energy Corporation Proprietary, a valid Prompt Code card type for this BR, so the finding that it is not 020 Credit is a false positive.<br><br>**Conclusion:** Transaction Type 0 + Card Type 050 (Valero Energy Corporation Proprietary)<br><br>**Recorded review:** `ab14dc48`; **REJECTED**; confidence `high`; rules read: CODE-RULE-003<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014356** (BR7_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-014356.step1.purchase.json`, `TD-TC-014356.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014356.step1.purchase.json → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened both steps; Appendix E 2b (compendium p.274) lists 050 Valero Energy Corporation Proprietary, a valid Prompt Code card type for this BR, so the finding that it is not 020 Credit is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type 0 + Card Type 050 (Valero Energy Corporation Proprietary)

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-014368`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened both steps; the objective is a reversal from a different terminal and step 2 deliberately differs from step 1; per the recorded decision C-07 the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** A terminal different from the original<br><br>**Recorded review:** `40e5b2d5`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_proprietary/Valero_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014368** (BR7_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-014368.step1.purchase.json`, `TD-TC-014368.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-014368.step2.reversal.json → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both steps; the objective is a reversal from a different terminal and step 2 deliberately differs from step 1; per the recorded decision C-07 the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** A terminal different from the original

</td>
</tr>
</tbody>
</table>
