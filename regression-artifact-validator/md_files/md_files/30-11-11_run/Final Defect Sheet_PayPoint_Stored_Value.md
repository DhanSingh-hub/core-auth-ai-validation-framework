# Run Set 30-11-2026: Defect Sheet (PayPoint Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/paypoint_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/paypoint_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-2dbee37928`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `paypoint_stored_value:main:20261201-154745-22dca7` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 541 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [PayPoint_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

11-13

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

14-28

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

29-30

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

§ Main: all 13 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-13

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

29-30

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `paypoint_stored_value@20261201-154745-22dca7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-032551 → TD-TC-032551.step1.purchase.json, TD-TC-032551.step2.reversal.json<br>TC-032552 → TD-TC-032552.step1.purchase.json, TD-TC-032552.step2.reversal.json<br>TC-032553 → TD-TC-032553.step1.purchase.json, TD-TC-032553.step2.timeout-reversal.json<br>TC-032554 → TD-TC-032554.step1.purchase.json, TD-TC-032554.step2.timeout-reversal.json<br>TC-032556 → TD-TC-032556.step1.purchase.json, TD-TC-032556.step2.reversal.json<br>TC-032557 → TD-TC-032557.step1.purchase.json, TD-TC-032557.step2.timeout-reversal.json<br>TC-032558 → TD-TC-032558.step1.purchase.json, TD-TC-032558.step2.timeout-reversal.json, TD-TC-032558.step3.timeout-reversal.json<br>TC-032559 → TD-TC-032559.step1.purchase.json, TD-TC-032559.step2.timeout-reversal.json<br>TC-032560 → TD-TC-032560.step1.purchase.json, TD-TC-032560.step2.timeout-reversal.json<br>TC-032561 → TD-TC-032561.step1.purchase.json, TD-TC-032561.step2.timeout-reversal.json<br>TC-032562 → TD-TC-032562.step1.purchase.json, TD-TC-032562.step2.timeout-reversal.json, TD-TC-032562.step3.timeout-reversal.json, TD-TC-032562.step4.timeout-reversal.json<br>TC-032563 → TD-TC-032563.step1.purchase.json, TD-TC-032563.step2.reversal.json, TD-TC-032563.step3.totals.json<br>TC-032567 → TD-TC-032567.step1.purchase.json, TD-TC-032567.step2.reversal.json<br>TC-032568 → TD-TC-032568.step1.purchase.json, TD-TC-032568.step2.reversal.json<br>TC-032569 → TD-TC-032569.step1.purchase.json, TD-TC-032569.step2.timeout-reversal.json<br>TC-032570 → TD-TC-032570.step1.purchase.json, TD-TC-032570.step2.timeout-reversal.json<br>TC-032572 → TD-TC-032572.step1.purchase.json, TD-TC-032572.step2.reversal.json<br>TC-032573 → TD-TC-032573.step1.purchase.json, TD-TC-032573.step2.timeout-reversal.json<br>TC-032574 → TD-TC-032574.step1.purchase.json, TD-TC-032574.step2.timeout-reversal.json, TD-TC-032574.step3.timeout-reversal.json<br>TC-032575 → TD-TC-032575.step1.purchase.json, TD-TC-032575.step2.timeout-reversal.json<br>TC-032576 → TD-TC-032576.step1.purchase.json, TD-TC-032576.step2.timeout-reversal.json<br>TC-032577 → TD-TC-032577.step1.purchase.json, TD-TC-032577.step2.timeout-reversal.json<br>TC-032578 → TD-TC-032578.step1.purchase.json, TD-TC-032578.step2.timeout-reversal.json, TD-TC-032578.step3.timeout-reversal.json, TD-TC-032578.step4.timeout-reversal.json<br>TC-032579 → TD-TC-032579.step1.purchase.json, TD-TC-032579.step2.reversal.json, TD-TC-032579.step3.totals.json<br>TC-032583 → TD-TC-032583.step1.purchase.json, TD-TC-032583.step2.reversal.json<br>TC-032584 → TD-TC-032584.step1.purchase.json, TD-TC-032584.step2.reversal.json<br>TC-032585 → TD-TC-032585.step1.purchase.json, TD-TC-032585.step2.timeout-reversal.json<br>TC-032586 → TD-TC-032586.step1.purchase.json, TD-TC-032586.step2.timeout-reversal.json<br>TC-032588 → TD-TC-032588.step1.purchase.json, TD-TC-032588.step2.reversal.json<br>TC-032589 → TD-TC-032589.step1.purchase.json, TD-TC-032589.step2.timeout-reversal.json<br>TC-032590 → TD-TC-032590.step1.purchase.json, TD-TC-032590.step2.timeout-reversal.json, TD-TC-032590.step3.timeout-reversal.json<br>TC-032591 → TD-TC-032591.step1.purchase.json, TD-TC-032591.step2.timeout-reversal.json<br>TC-032592 → TD-TC-032592.step1.purchase.json, TD-TC-032592.step2.timeout-reversal.json<br>TC-032593 → TD-TC-032593.step1.purchase.json, TD-TC-032593.step2.timeout-reversal.json<br>TC-032594 → TD-TC-032594.step1.purchase.json, TD-TC-032594.step2.timeout-reversal.json, TD-TC-032594.step3.timeout-reversal.json, TD-TC-032594.step4.timeout-reversal.json<br>TC-032595 → TD-TC-032595.step1.purchase.json, TD-TC-032595.step2.reversal.json, TD-TC-032595.step3.totals.json<br>TC-032775 → TD-TC-032775.step1.auth-only.json, TD-TC-032775.step2.cancellation.json<br>TC-032776 → TD-TC-032776.step1.auth-only.json, TD-TC-032776.step2.cancellation.json<br>TC-032781 → TD-TC-032781.step1.auth-only.json, TD-TC-032781.step2.cancellation.json<br>TC-032783 → TD-TC-032783.step1.auth-only.json, TD-TC-032783.step2.completion.json, TD-TC-032783.step3.reversal.json<br>TC-032784 → TD-TC-032784.step1.auth-only.json, TD-TC-032784.step2.completion.json, TD-TC-032784.step3.timeout-reversal.json<br>TC-032787 → TD-TC-032787.step1.auth-only.json, TD-TC-032787.step2.cancellation.json, TD-TC-032787.step3.cancellation.json<br>TC-032788 → TD-TC-032788.step1.auth-only.json, TD-TC-032788.step2.cancellation.json, TD-TC-032788.step3.totals.json<br>TC-032808 → TD-TC-032808.step1.auth-only.json, TD-TC-032808.step2.cancellation.json<br>TC-032809 → TD-TC-032809.step1.auth-only.json, TD-TC-032809.step2.cancellation.json<br>TC-032814 → TD-TC-032814.step1.auth-only.json, TD-TC-032814.step2.cancellation.json<br>TC-032816 → TD-TC-032816.step1.auth-only.json, TD-TC-032816.step2.completion.json, TD-TC-032816.step3.reversal.json<br>TC-032817 → TD-TC-032817.step1.auth-only.json, TD-TC-032817.step2.completion.json, TD-TC-032817.step3.timeout-reversal.json<br>TC-032820 → TD-TC-032820.step1.auth-only.json, TD-TC-032820.step2.cancellation.json, TD-TC-032820.step3.cancellation.json<br>TC-032821 → TD-TC-032821.step1.auth-only.json, TD-TC-032821.step2.cancellation.json, TD-TC-032821.step3.totals.json<br>TC-032841 → TD-TC-032841.step1.auth-only.json, TD-TC-032841.step2.cancellation.json<br>TC-032842 → TD-TC-032842.step1.auth-only.json, TD-TC-032842.step2.cancellation.json<br>TC-032846 → TD-TC-032846.step1.auth-only.json, TD-TC-032846.step2.cancellation.json<br>TC-032848 → TD-TC-032848.step1.auth-only.json, TD-TC-032848.step2.completion.json, TD-TC-032848.step3.reversal.json<br>TC-032849 → TD-TC-032849.step1.auth-only.json, TD-TC-032849.step2.completion.json, TD-TC-032849.step3.timeout-reversal.json<br>TC-032852 → TD-TC-032852.step1.auth-only.json, TD-TC-032852.step2.cancellation.json, TD-TC-032852.step3.cancellation.json<br>TC-032853 → TD-TC-032853.step1.auth-only.json, TD-TC-032853.step2.cancellation.json, TD-TC-032853.step3.totals.json<br>TC-033071 → TD-TC-033071.step1.purchase.json, TD-TC-033071.step2.reversal.json, TD-TC-033071.step3.reversal.json<br>TC-033073 → TD-TC-033073.step1.purchase.json, TD-TC-033073.step2.reversal.json, TD-TC-033073.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-032551.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0828' (August 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2808'; the file repeats '0828', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2808)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032551** (BR52_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032551.step1.purchase.json`, `TD-TC-032551.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032551.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563622268789467`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`325511`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-032551.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563622268789467`**<br>• **Card Discretionary Block Data** = **`0828`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`B5NY30`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-032551.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0828' (August 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2808'; the file repeats '0828', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0828` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2808` - the expiry as YYMM (the original's MMYY `0828` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2808)<br><br>**Check by hand:** step 2, [TD-TC-032551.step2.reversal.json line 15](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032551.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-032496 → TD-TC-032496.step1.purchase.json, TD-TC-032496.step2.reversal.json, TD-TC-032496.step3.totals.json<br>TC-032497 → TD-TC-032497.step1.purchase.json, TD-TC-032497.step2.totals.json<br>TC-032513 → TD-TC-032513.step1.purchase.json, TD-TC-032513.step2.reversal.json, TD-TC-032513.step3.totals.json<br>TC-032514 → TD-TC-032514.step1.purchase.json, TD-TC-032514.step2.totals.json<br>TC-032531 → TD-TC-032531.step1.purchase.json, TD-TC-032531.step2.reversal.json, TD-TC-032531.step3.totals.json<br>TC-032532 → TD-TC-032532.step1.purchase.json, TD-TC-032532.step2.totals.json<br>TC-032547 → TD-TC-032547.step1.purchase.json, TD-TC-032547.step2.reversal.json, TD-TC-032547.step3.totals.json<br>TC-032548 → TD-TC-032548.step1.purchase.json, TD-TC-032548.step2.totals.json<br>TC-032563 → TD-TC-032563.step1.purchase.json, TD-TC-032563.step2.reversal.json, TD-TC-032563.step3.totals.json<br>TC-032564 → TD-TC-032564.step1.purchase.json, TD-TC-032564.step2.totals.json<br>TC-032579 → TD-TC-032579.step1.purchase.json, TD-TC-032579.step2.reversal.json, TD-TC-032579.step3.totals.json<br>TC-032580 → TD-TC-032580.step1.purchase.json, TD-TC-032580.step2.totals.json<br>TC-032595 → TD-TC-032595.step1.purchase.json, TD-TC-032595.step2.reversal.json, TD-TC-032595.step3.totals.json<br>TC-032596 → TD-TC-032596.step1.purchase.json, TD-TC-032596.step2.totals.json<br>TC-032611 → TD-TC-032611.step1.purchase.json, TD-TC-032611.step2.reversal.json, TD-TC-032611.step3.totals.json<br>TC-032612 → TD-TC-032612.step1.purchase.json, TD-TC-032612.step2.totals.json<br>TC-032642 → TD-TC-032642.step1.auth-only.json, TD-TC-032642.step2.completion.json, TD-TC-032642.step3.totals.json<br>TC-032643 → TD-TC-032643.step1.auth-only.json, TD-TC-032643.step2.totals.json<br>TC-032682 → TD-TC-032682.step1.auth-only.json, TD-TC-032682.step2.completion.json, TD-TC-032682.step3.totals.json<br>TC-032683 → TD-TC-032683.step1.auth-only.json, TD-TC-032683.step2.totals.json<br>TC-032718 → TD-TC-032718.step1.auth-only.json, TD-TC-032718.step2.completion.json, TD-TC-032718.step3.totals.json<br>TC-032719 → TD-TC-032719.step1.auth-only.json, TD-TC-032719.step2.totals.json<br>TC-032756 → TD-TC-032756.step1.auth-only.json, TD-TC-032756.step2.completion.json, TD-TC-032756.step3.totals.json<br>TC-032757 → TD-TC-032757.step1.auth-only.json, TD-TC-032757.step2.totals.json<br>TC-032789 → TD-TC-032789.step1.auth-only.json, TD-TC-032789.step2.completion.json, TD-TC-032789.step3.totals.json<br>TC-032790 → TD-TC-032790.step1.auth-only.json, TD-TC-032790.step2.totals.json<br>TC-032822 → TD-TC-032822.step1.auth-only.json, TD-TC-032822.step2.completion.json, TD-TC-032822.step3.totals.json<br>TC-032823 → TD-TC-032823.step1.auth-only.json, TD-TC-032823.step2.totals.json<br>TC-032854 → TD-TC-032854.step1.auth-only.json, TD-TC-032854.step2.completion.json, TD-TC-032854.step3.totals.json<br>TC-032855 → TD-TC-032855.step1.auth-only.json, TD-TC-032855.step2.totals.json<br>TC-032888 → TD-TC-032888.step1.auth-only.json, TD-TC-032888.step2.completion.json, TD-TC-032888.step3.totals.json<br>TC-032889 → TD-TC-032889.step1.auth-only.json, TD-TC-032889.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no CC bucket (purchase reversed: net count 0, amount 0), grand total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Reversal −count/−amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032496** (BR52_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-032496.step1.purchase.json`, `TD-TC-032496.step2.reversal.json`, `TD-TC-032496.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032496.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564480152238821`**<br>• **Card Discretionary Block Data** = **`31072016687007467510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324961`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032496.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564480152238821`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324961`**<br>• **Approval Number** = **`WRPC6R`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-032496.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`T5C5T24P`**<br>• **Software Version** = **`K0NI40Z3`**<br>• **Firmware Version** = **`SDV41UNS`**<br>• **Sequence Number** = **`324962`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** no CC bucket (purchase reversed: net count 0, amount 0), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-032496.step3.totals.json line 5](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032496.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033118 → TD-TC-033118.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-033118.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5569944680040707' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Account Number of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033118** (BR52_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-033118.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569944680040707`** ❌<br>• **Card Discretionary Block Data** = **`32012016463458220110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-033118.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5569944680040707' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5569944680040707` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Account Number of exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-033118.json line 14](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-033118.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-032485 → TD-TC-032485.step1.purchase.json, TD-TC-032485.step2.reversal.json<br>TC-032486 → TD-TC-032486.step1.purchase.json, TD-TC-032486.step2.timeout-reversal.json<br>TC-032487 → TD-TC-032487.step1.purchase.json, TD-TC-032487.step2.timeout-reversal.json<br>TC-032491 → TD-TC-032491.step1.purchase.json, TD-TC-032491.step2.timeout-reversal.json, TD-TC-032491.step3.timeout-reversal.json<br>TC-032492 → TD-TC-032492.step1.purchase.json, TD-TC-032492.step2.timeout-reversal.json<br>TC-032501 → TD-TC-032501.step1.purchase.json, TD-TC-032501.step2.reversal.json<br>TC-032502 → TD-TC-032502.step1.purchase.json, TD-TC-032502.step2.reversal.json<br>TC-032503 → TD-TC-032503.step1.purchase.json, TD-TC-032503.step2.timeout-reversal.json<br>TC-032504 → TD-TC-032504.step1.purchase.json, TD-TC-032504.step2.timeout-reversal.json<br>TC-032508 → TD-TC-032508.step1.purchase.json, TD-TC-032508.step2.timeout-reversal.json, TD-TC-032508.step3.timeout-reversal.json<br>TC-032509 → TD-TC-032509.step1.purchase.json, TD-TC-032509.step2.timeout-reversal.json<br>TC-032519 → TD-TC-032519.step1.purchase.json, TD-TC-032519.step2.reversal.json<br>TC-032520 → TD-TC-032520.step1.purchase.json, TD-TC-032520.step2.reversal.json<br>TC-032521 → TD-TC-032521.step1.purchase.json, TD-TC-032521.step2.timeout-reversal.json<br>TC-032522 → TD-TC-032522.step1.purchase.json, TD-TC-032522.step2.timeout-reversal.json<br>TC-032526 → TD-TC-032526.step1.purchase.json, TD-TC-032526.step2.timeout-reversal.json, TD-TC-032526.step3.timeout-reversal.json<br>TC-032527 → TD-TC-032527.step1.purchase.json, TD-TC-032527.step2.timeout-reversal.json<br>TC-032535 → TD-TC-032535.step1.purchase.json, TD-TC-032535.step2.reversal.json<br>TC-032536 → TD-TC-032536.step1.purchase.json, TD-TC-032536.step2.reversal.json<br>TC-032537 → TD-TC-032537.step1.purchase.json, TD-TC-032537.step2.timeout-reversal.json<br>TC-032538 → TD-TC-032538.step1.purchase.json, TD-TC-032538.step2.timeout-reversal.json<br>TC-032542 → TD-TC-032542.step1.purchase.json, TD-TC-032542.step2.timeout-reversal.json, TD-TC-032542.step3.timeout-reversal.json<br>TC-032543 → TD-TC-032543.step1.purchase.json, TD-TC-032543.step2.timeout-reversal.json<br>TC-032551 → TD-TC-032551.step1.purchase.json, TD-TC-032551.step2.reversal.json<br>TC-032552 → TD-TC-032552.step1.purchase.json, TD-TC-032552.step2.reversal.json<br>TC-032553 → TD-TC-032553.step1.purchase.json, TD-TC-032553.step2.timeout-reversal.json<br>TC-032554 → TD-TC-032554.step1.purchase.json, TD-TC-032554.step2.timeout-reversal.json<br>TC-032558 → TD-TC-032558.step1.purchase.json, TD-TC-032558.step2.timeout-reversal.json, TD-TC-032558.step3.timeout-reversal.json<br>TC-032559 → TD-TC-032559.step1.purchase.json, TD-TC-032559.step2.timeout-reversal.json<br>TC-032567 → TD-TC-032567.step1.purchase.json, TD-TC-032567.step2.reversal.json<br>TC-032568 → TD-TC-032568.step1.purchase.json, TD-TC-032568.step2.reversal.json<br>TC-032569 → TD-TC-032569.step1.purchase.json, TD-TC-032569.step2.timeout-reversal.json<br>TC-032570 → TD-TC-032570.step1.purchase.json, TD-TC-032570.step2.timeout-reversal.json<br>TC-032574 → TD-TC-032574.step1.purchase.json, TD-TC-032574.step2.timeout-reversal.json, TD-TC-032574.step3.timeout-reversal.json<br>TC-032575 → TD-TC-032575.step1.purchase.json, TD-TC-032575.step2.timeout-reversal.json<br>TC-032583 → TD-TC-032583.step1.purchase.json, TD-TC-032583.step2.reversal.json<br>TC-032584 → TD-TC-032584.step1.purchase.json, TD-TC-032584.step2.reversal.json<br>TC-032585 → TD-TC-032585.step1.purchase.json, TD-TC-032585.step2.timeout-reversal.json<br>TC-032586 → TD-TC-032586.step1.purchase.json, TD-TC-032586.step2.timeout-reversal.json<br>TC-032590 → TD-TC-032590.step1.purchase.json, TD-TC-032590.step2.timeout-reversal.json, TD-TC-032590.step3.timeout-reversal.json<br>TC-032591 → TD-TC-032591.step1.purchase.json, TD-TC-032591.step2.timeout-reversal.json<br>TC-032599 → TD-TC-032599.step1.purchase.json, TD-TC-032599.step2.reversal.json<br>TC-032600 → TD-TC-032600.step1.purchase.json, TD-TC-032600.step2.reversal.json<br>TC-032601 → TD-TC-032601.step1.purchase.json, TD-TC-032601.step2.timeout-reversal.json<br>TC-032602 → TD-TC-032602.step1.purchase.json, TD-TC-032602.step2.timeout-reversal.json<br>TC-032606 → TD-TC-032606.step1.purchase.json, TD-TC-032606.step2.timeout-reversal.json, TD-TC-032606.step3.timeout-reversal.json<br>TC-032607 → TD-TC-032607.step1.purchase.json, TD-TC-032607.step2.timeout-reversal.json<br>TC-032626 → TD-TC-032626.step1.auth-only.json, TD-TC-032626.step2.cancellation.json<br>TC-032627 → TD-TC-032627.step1.auth-only.json, TD-TC-032627.step2.cancellation.json<br>TC-032628 → TD-TC-032628.step1.auth-only.json, TD-TC-032628.step2.completion.json<br>TC-032629 → TD-TC-032629.step1.auth-only.json, TD-TC-032629.step2.completion.json<br>TC-032640 → TD-TC-032640.step1.auth-only.json, TD-TC-032640.step2.cancellation.json, TD-TC-032640.step3.cancellation.json<br>TC-032648 → TD-TC-032648.step1.auth-only.json, TD-TC-032648.step2.completion.json<br>TC-032665 → TD-TC-032665.step1.auth-only.json, TD-TC-032665.step2.cancellation.json<br>TC-032666 → TD-TC-032666.step1.auth-only.json, TD-TC-032666.step2.cancellation.json<br>TC-032667 → TD-TC-032667.step1.auth-only.json, TD-TC-032667.step2.completion.json<br>TC-032668 → TD-TC-032668.step1.auth-only.json, TD-TC-032668.step2.completion.json<br>TC-032680 → TD-TC-032680.step1.auth-only.json, TD-TC-032680.step2.cancellation.json, TD-TC-032680.step3.cancellation.json<br>TC-032686 → TD-TC-032686.step1.auth-only.json, TD-TC-032686.step2.completion.json<br>TC-032704 → TD-TC-032704.step1.auth-only.json, TD-TC-032704.step2.cancellation.json<br>TC-032705 → TD-TC-032705.step1.auth-only.json, TD-TC-032705.step2.cancellation.json<br>TC-032706 → TD-TC-032706.step1.auth-only.json, TD-TC-032706.step2.completion.json<br>TC-032707 → TD-TC-032707.step1.auth-only.json, TD-TC-032707.step2.completion.json<br>TC-032716 → TD-TC-032716.step1.auth-only.json, TD-TC-032716.step2.cancellation.json, TD-TC-032716.step3.cancellation.json<br>TC-032721 → TD-TC-032721.step1.auth-only.json, TD-TC-032721.step2.completion.json<br>TC-032728 → TD-TC-032728.json<br>TC-032729 → TD-TC-032729.json<br>TC-032742 → TD-TC-032742.step1.auth-only.json, TD-TC-032742.step2.cancellation.json<br>TC-032743 → TD-TC-032743.step1.auth-only.json, TD-TC-032743.step2.cancellation.json<br>TC-032744 → TD-TC-032744.step1.auth-only.json, TD-TC-032744.step2.completion.json<br>TC-032745 → TD-TC-032745.step1.auth-only.json, TD-TC-032745.step2.completion.json<br>TC-032754 → TD-TC-032754.step1.auth-only.json, TD-TC-032754.step2.cancellation.json, TD-TC-032754.step3.cancellation.json<br>TC-032759 → TD-TC-032759.step1.auth-only.json, TD-TC-032759.step2.completion.json<br>TC-032775 → TD-TC-032775.step1.auth-only.json, TD-TC-032775.step2.cancellation.json<br>TC-032776 → TD-TC-032776.step1.auth-only.json, TD-TC-032776.step2.cancellation.json<br>TC-032777 → TD-TC-032777.step1.auth-only.json, TD-TC-032777.step2.completion.json<br>TC-032778 → TD-TC-032778.step1.auth-only.json, TD-TC-032778.step2.completion.json<br>TC-032787 → TD-TC-032787.step1.auth-only.json, TD-TC-032787.step2.cancellation.json, TD-TC-032787.step3.cancellation.json<br>TC-032792 → TD-TC-032792.step1.auth-only.json, TD-TC-032792.step2.completion.json<br>TC-032808 → TD-TC-032808.step1.auth-only.json, TD-TC-032808.step2.cancellation.json<br>TC-032809 → TD-TC-032809.step1.auth-only.json, TD-TC-032809.step2.cancellation.json<br>TC-032810 → TD-TC-032810.step1.auth-only.json, TD-TC-032810.step2.completion.json<br>TC-032811 → TD-TC-032811.step1.auth-only.json, TD-TC-032811.step2.completion.json<br>TC-032820 → TD-TC-032820.step1.auth-only.json, TD-TC-032820.step2.cancellation.json, TD-TC-032820.step3.cancellation.json<br>TC-032825 → TD-TC-032825.step1.auth-only.json, TD-TC-032825.step2.completion.json<br>TC-032841 → TD-TC-032841.step1.auth-only.json, TD-TC-032841.step2.cancellation.json<br>TC-032842 → TD-TC-032842.step1.auth-only.json, TD-TC-032842.step2.cancellation.json<br>TC-032843 → TD-TC-032843.step1.auth-only.json, TD-TC-032843.step2.completion.json<br>TC-032844 → TD-TC-032844.step1.auth-only.json, TD-TC-032844.step2.completion.json<br>TC-032852 → TD-TC-032852.step1.auth-only.json, TD-TC-032852.step2.cancellation.json, TD-TC-032852.step3.cancellation.json<br>TC-032856 → TD-TC-032856.step1.auth-only.json, TD-TC-032856.step2.completion.json<br>TC-032874 → TD-TC-032874.step1.auth-only.json, TD-TC-032874.step2.cancellation.json<br>TC-032875 → TD-TC-032875.step1.auth-only.json, TD-TC-032875.step2.cancellation.json<br>TC-032876 → TD-TC-032876.step1.auth-only.json, TD-TC-032876.step2.completion.json<br>TC-032877 → TD-TC-032877.step1.auth-only.json, TD-TC-032877.step2.completion.json<br>TC-032886 → TD-TC-032886.step1.auth-only.json, TD-TC-032886.step2.cancellation.json, TD-TC-032886.step3.cancellation.json<br>TC-032891 → TD-TC-032891.step1.auth-only.json, TD-TC-032891.step2.completion.json<br>TC-032951 → TD-TC-032951.json<br>TC-032952 → TD-TC-032952.json<br>TC-032971 → TD-TC-032971.json<br>TC-032972 → TD-TC-032972.json<br>TC-032991 → TD-TC-032991.json<br>TC-032992 → TD-TC-032992.json<br>TC-033011 → TD-TC-033011.json<br>TC-033012 → TD-TC-033012.json<br>TC-033031 → TD-TC-033031.json<br>TC-033032 → TD-TC-033032.json<br>TC-033063 → TD-TC-033063.step1.purchase.json, TD-TC-033063.step2.reversal.json, TD-TC-033063.step3.reversal.json<br>TC-033065 → TD-TC-033065.step1.purchase.json, TD-TC-033065.step2.reversal.json, TD-TC-033065.step3.reversal.json<br>TC-033067 → TD-TC-033067.step1.purchase.json, TD-TC-033067.step2.reversal.json, TD-TC-033067.step3.reversal.json<br>TC-033069 → TD-TC-033069.step1.purchase.json, TD-TC-033069.step2.reversal.json, TD-TC-033069.step3.reversal.json<br>TC-033071 → TD-TC-033071.step1.purchase.json, TD-TC-033071.step2.reversal.json, TD-TC-033071.step3.reversal.json<br>TC-033073 → TD-TC-033073.step1.purchase.json, TD-TC-033073.step2.reversal.json, TD-TC-033073.step3.reversal.json<br>TC-033075 → TD-TC-033075.step1.purchase.json, TD-TC-033075.step2.reversal.json, TD-TC-033075.step3.reversal.json<br>TC-033106 → TD-TC-033106.json<br>TC-033107 → TD-TC-033107.json<br>TC-033108 → TD-TC-033108.json<br>TC-033109 → TD-TC-033109.json<br>TC-033110 → TD-TC-033110.json<br>TC-033111 → TD-TC-033111.json<br>TC-033113 → TD-TC-033113.json<br>TC-033114 → TD-TC-033114.json<br>TC-033116 → TD-TC-033116.json<br>TC-033117 → TD-TC-033117.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032484.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032485** (BR52_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-032485.step1.purchase.json`, `TD-TC-032485.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032485.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5532484148177175`**<br>• **Card Discretionary Block Data** = **`27072017523169267810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324851`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032485.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5532484148177175`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324851`**<br>• **Approval Number** = **`L2F6U8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-032485.step1.purchase.json line 10](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032485.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-032583 → TD-TC-032583.step1.purchase.json, TD-TC-032583.step2.reversal.json<br>TC-032584 → TD-TC-032584.step1.purchase.json, TD-TC-032584.step2.reversal.json<br>TC-032585 → TD-TC-032585.step1.purchase.json, TD-TC-032585.step2.timeout-reversal.json<br>TC-032586 → TD-TC-032586.step1.purchase.json, TD-TC-032586.step2.timeout-reversal.json<br>TC-032590 → TD-TC-032590.step1.purchase.json, TD-TC-032590.step2.timeout-reversal.json, TD-TC-032590.step3.timeout-reversal.json<br>TC-032591 → TD-TC-032591.step1.purchase.json, TD-TC-032591.step2.timeout-reversal.json<br>TC-032841 → TD-TC-032841.step1.auth-only.json, TD-TC-032841.step2.cancellation.json<br>TC-032842 → TD-TC-032842.step1.auth-only.json, TD-TC-032842.step2.cancellation.json<br>TC-032843 → TD-TC-032843.step1.auth-only.json, TD-TC-032843.step2.completion.json<br>TC-032844 → TD-TC-032844.step1.auth-only.json, TD-TC-032844.step2.completion.json<br>TC-032852 → TD-TC-032852.step1.auth-only.json, TD-TC-032852.step2.cancellation.json, TD-TC-032852.step3.cancellation.json<br>TC-032856 → TD-TC-032856.step1.auth-only.json, TD-TC-032856.step2.completion.json<br>TC-033108 → TD-TC-033108.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032583** (BR52_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032583.step1.purchase.json`, `TD-TC-032583.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032583.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560961358900292`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`325831`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-032583.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560961358900292`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8WQBHL`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-032583.step1.purchase.json line 27](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032583.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033108 → TD-TC-033108.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033108** (BR52_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-033108.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5568840314320997`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Sequence Number** = **`331081`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-033108.json line 27](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-033108.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033117 → TD-TC-033117.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033117** (BR52_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-033117.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`331171`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-033117.json line 15](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-033117.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-032488 → TD-TC-032488.json<br>TC-032489 → TD-TC-032489.step1.purchase.json, TD-TC-032489.step2.reversal.json<br>TC-032490 → TD-TC-032490.step1.purchase.json, TD-TC-032490.step2.timeout-reversal.json<br>TC-032493 → TD-TC-032493.step1.purchase.json, TD-TC-032493.step2.timeout-reversal.json<br>TC-032494 → TD-TC-032494.step1.purchase.json, TD-TC-032494.step2.timeout-reversal.json<br>TC-032495 → TD-TC-032495.step1.purchase.json, TD-TC-032495.step2.timeout-reversal.json, TD-TC-032495.step3.timeout-reversal.json, TD-TC-032495.step4.timeout-reversal.json<br>TC-032496 → TD-TC-032496.step1.purchase.json, TD-TC-032496.step2.reversal.json, TD-TC-032496.step3.totals.json<br>TC-032497 → TD-TC-032497.step1.purchase.json, TD-TC-032497.step2.totals.json<br>TC-032498 → TD-TC-032498.json<br>TC-032500 → TD-TC-032500.json<br>TC-032505 → TD-TC-032505.json<br>TC-032506 → TD-TC-032506.step1.purchase.json, TD-TC-032506.step2.reversal.json<br>TC-032507 → TD-TC-032507.step1.purchase.json, TD-TC-032507.step2.timeout-reversal.json<br>TC-032510 → TD-TC-032510.step1.purchase.json, TD-TC-032510.step2.timeout-reversal.json<br>TC-032511 → TD-TC-032511.step1.purchase.json, TD-TC-032511.step2.timeout-reversal.json<br>TC-032512 → TD-TC-032512.step1.purchase.json, TD-TC-032512.step2.timeout-reversal.json, TD-TC-032512.step3.timeout-reversal.json, TD-TC-032512.step4.timeout-reversal.json<br>TC-032513 → TD-TC-032513.step1.purchase.json, TD-TC-032513.step2.reversal.json, TD-TC-032513.step3.totals.json<br>TC-032514 → TD-TC-032514.step1.purchase.json, TD-TC-032514.step2.totals.json<br>TC-032515 → TD-TC-032515.json<br>TC-032517 → TD-TC-032517.step1.purchase.json, TD-TC-032517.step2.reversal.json<br>TC-032518 → TD-TC-032518.json<br>TC-032523 → TD-TC-032523.json<br>TC-032524 → TD-TC-032524.step1.purchase.json, TD-TC-032524.step2.reversal.json<br>TC-032525 → TD-TC-032525.step1.purchase.json, TD-TC-032525.step2.timeout-reversal.json<br>TC-032528 → TD-TC-032528.step1.purchase.json, TD-TC-032528.step2.timeout-reversal.json<br>TC-032529 → TD-TC-032529.step1.purchase.json, TD-TC-032529.step2.timeout-reversal.json<br>TC-032530 → TD-TC-032530.step1.purchase.json, TD-TC-032530.step2.timeout-reversal.json, TD-TC-032530.step3.timeout-reversal.json, TD-TC-032530.step4.timeout-reversal.json<br>TC-032531 → TD-TC-032531.step1.purchase.json, TD-TC-032531.step2.reversal.json, TD-TC-032531.step3.totals.json<br>TC-032532 → TD-TC-032532.step1.purchase.json, TD-TC-032532.step2.totals.json<br>TC-032534 → TD-TC-032534.json<br>TC-032539 → TD-TC-032539.json<br>TC-032540 → TD-TC-032540.step1.purchase.json, TD-TC-032540.step2.reversal.json<br>TC-032541 → TD-TC-032541.step1.purchase.json, TD-TC-032541.step2.timeout-reversal.json<br>TC-032544 → TD-TC-032544.step1.purchase.json, TD-TC-032544.step2.timeout-reversal.json<br>TC-032545 → TD-TC-032545.step1.purchase.json, TD-TC-032545.step2.timeout-reversal.json<br>TC-032546 → TD-TC-032546.step1.purchase.json, TD-TC-032546.step2.timeout-reversal.json, TD-TC-032546.step3.timeout-reversal.json, TD-TC-032546.step4.timeout-reversal.json<br>TC-032547 → TD-TC-032547.step1.purchase.json, TD-TC-032547.step2.reversal.json, TD-TC-032547.step3.totals.json<br>TC-032548 → TD-TC-032548.step1.purchase.json, TD-TC-032548.step2.totals.json<br>TC-032550 → TD-TC-032550.json<br>TC-032555 → TD-TC-032555.json<br>TC-032556 → TD-TC-032556.step1.purchase.json, TD-TC-032556.step2.reversal.json<br>TC-032557 → TD-TC-032557.step1.purchase.json, TD-TC-032557.step2.timeout-reversal.json<br>TC-032560 → TD-TC-032560.step1.purchase.json, TD-TC-032560.step2.timeout-reversal.json<br>TC-032561 → TD-TC-032561.step1.purchase.json, TD-TC-032561.step2.timeout-reversal.json<br>TC-032562 → TD-TC-032562.step1.purchase.json, TD-TC-032562.step2.timeout-reversal.json, TD-TC-032562.step3.timeout-reversal.json, TD-TC-032562.step4.timeout-reversal.json<br>TC-032563 → TD-TC-032563.step1.purchase.json, TD-TC-032563.step2.reversal.json, TD-TC-032563.step3.totals.json<br>TC-032564 → TD-TC-032564.step1.purchase.json, TD-TC-032564.step2.totals.json<br>TC-032566 → TD-TC-032566.json<br>TC-032571 → TD-TC-032571.json<br>TC-032572 → TD-TC-032572.step1.purchase.json, TD-TC-032572.step2.reversal.json<br>TC-032573 → TD-TC-032573.step1.purchase.json, TD-TC-032573.step2.timeout-reversal.json<br>TC-032576 → TD-TC-032576.step1.purchase.json, TD-TC-032576.step2.timeout-reversal.json<br>TC-032577 → TD-TC-032577.step1.purchase.json, TD-TC-032577.step2.timeout-reversal.json<br>TC-032578 → TD-TC-032578.step1.purchase.json, TD-TC-032578.step2.timeout-reversal.json, TD-TC-032578.step3.timeout-reversal.json, TD-TC-032578.step4.timeout-reversal.json<br>TC-032579 → TD-TC-032579.step1.purchase.json, TD-TC-032579.step2.reversal.json, TD-TC-032579.step3.totals.json<br>TC-032580 → TD-TC-032580.step1.purchase.json, TD-TC-032580.step2.totals.json<br>TC-032582 → TD-TC-032582.json<br>TC-032587 → TD-TC-032587.json<br>TC-032588 → TD-TC-032588.step1.purchase.json, TD-TC-032588.step2.reversal.json<br>TC-032589 → TD-TC-032589.step1.purchase.json, TD-TC-032589.step2.timeout-reversal.json<br>TC-032592 → TD-TC-032592.step1.purchase.json, TD-TC-032592.step2.timeout-reversal.json<br>TC-032593 → TD-TC-032593.step1.purchase.json, TD-TC-032593.step2.timeout-reversal.json<br>TC-032594 → TD-TC-032594.step1.purchase.json, TD-TC-032594.step2.timeout-reversal.json, TD-TC-032594.step3.timeout-reversal.json, TD-TC-032594.step4.timeout-reversal.json<br>TC-032595 → TD-TC-032595.step1.purchase.json, TD-TC-032595.step2.reversal.json, TD-TC-032595.step3.totals.json<br>TC-032596 → TD-TC-032596.step1.purchase.json, TD-TC-032596.step2.totals.json<br>TC-032598 → TD-TC-032598.json<br>TC-032603 → TD-TC-032603.json<br>TC-032604 → TD-TC-032604.step1.purchase.json, TD-TC-032604.step2.reversal.json<br>TC-032605 → TD-TC-032605.step1.purchase.json, TD-TC-032605.step2.timeout-reversal.json<br>TC-032608 → TD-TC-032608.step1.purchase.json, TD-TC-032608.step2.timeout-reversal.json<br>TC-032609 → TD-TC-032609.step1.purchase.json, TD-TC-032609.step2.timeout-reversal.json<br>TC-032610 → TD-TC-032610.step1.purchase.json, TD-TC-032610.step2.timeout-reversal.json, TD-TC-032610.step3.timeout-reversal.json, TD-TC-032610.step4.timeout-reversal.json<br>TC-032611 → TD-TC-032611.step1.purchase.json, TD-TC-032611.step2.reversal.json, TD-TC-032611.step3.totals.json<br>TC-032612 → TD-TC-032612.step1.purchase.json, TD-TC-032612.step2.totals.json<br>TC-032614 → TD-TC-032614.json<br>TC-032615 → TD-TC-032615.json<br>TC-032616 → TD-TC-032616.json<br>TC-032617 → TD-TC-032617.json<br>TC-032618 → TD-TC-032618.json<br>TC-032619 → TD-TC-032619.json<br>TC-032620 → TD-TC-032620.json<br>TC-032621 → TD-TC-032621.json<br>TC-032622 → TD-TC-032622.json<br>TC-032623 → TD-TC-032623.json<br>TC-032624 → TD-TC-032624.json<br>TC-032625 → TD-TC-032625.json<br>TC-032630 → TD-TC-032630.json<br>TC-032631 → TD-TC-032631.json<br>TC-032632 → TD-TC-032632.step1.auth-only.json, TD-TC-032632.step2.cancellation.json<br>TC-032633 → TD-TC-032633.step1.auth-only.json, TD-TC-032633.step2.completion.json<br>TC-032634 → TD-TC-032634.step1.auth-only.json, TD-TC-032634.step2.completion.json, TD-TC-032634.step3.reversal.json<br>TC-032635 → TD-TC-032635.step1.auth-only.json, TD-TC-032635.step2.completion.json, TD-TC-032635.step3.timeout-reversal.json<br>TC-032636 → TD-TC-032636.step1.auth-only.json, TD-TC-032636.step2.completion.json<br>TC-032637 → TD-TC-032637.step1.auth-only.json, TD-TC-032637.step2.completion.json<br>TC-032638 → TD-TC-032638.step1.auth-only.json, TD-TC-032638.step2.completion.json<br>TC-032639 → TD-TC-032639.step1.auth-only.json, TD-TC-032639.step2.completion.json<br>TC-032641 → TD-TC-032641.step1.auth-only.json, TD-TC-032641.step2.cancellation.json, TD-TC-032641.step3.totals.json<br>TC-032642 → TD-TC-032642.step1.auth-only.json, TD-TC-032642.step2.completion.json, TD-TC-032642.step3.totals.json<br>TC-032643 → TD-TC-032643.step1.auth-only.json, TD-TC-032643.step2.totals.json<br>TC-032644 → TD-TC-032644.json<br>TC-032645 → TD-TC-032645.json<br>TC-032646 → TD-TC-032646.json<br>TC-032647 → TD-TC-032647.json<br>TC-032649 → TD-TC-032649.json<br>TC-032650 → TD-TC-032650.json<br>TC-032652 → TD-TC-032652.json<br>TC-032653 → TD-TC-032653.json<br>TC-032654 → TD-TC-032654.json<br>TC-032655 → TD-TC-032655.json<br>TC-032656 → TD-TC-032656.json<br>TC-032657 → TD-TC-032657.json<br>TC-032658 → TD-TC-032658.json<br>TC-032659 → TD-TC-032659.json<br>TC-032660 → TD-TC-032660.json<br>TC-032661 → TD-TC-032661.json<br>TC-032662 → TD-TC-032662.json<br>TC-032663 → TD-TC-032663.json<br>TC-032664 → TD-TC-032664.json<br>TC-032669 → TD-TC-032669.json<br>TC-032670 → TD-TC-032670.json<br>TC-032671 → TD-TC-032671.json<br>TC-032672 → TD-TC-032672.step1.auth-only.json, TD-TC-032672.step2.cancellation.json<br>TC-032673 → TD-TC-032673.step1.auth-only.json, TD-TC-032673.step2.completion.json<br>TC-032674 → TD-TC-032674.step1.auth-only.json, TD-TC-032674.step2.completion.json, TD-TC-032674.step3.reversal.json<br>TC-032675 → TD-TC-032675.step1.auth-only.json, TD-TC-032675.step2.completion.json, TD-TC-032675.step3.timeout-reversal.json<br>TC-032676 → TD-TC-032676.step1.auth-only.json, TD-TC-032676.step2.completion.json<br>TC-032677 → TD-TC-032677.step1.auth-only.json, TD-TC-032677.step2.completion.json<br>TC-032678 → TD-TC-032678.step1.auth-only.json, TD-TC-032678.step2.completion.json<br>TC-032679 → TD-TC-032679.step1.auth-only.json, TD-TC-032679.step2.completion.json<br>TC-032681 → TD-TC-032681.step1.auth-only.json, TD-TC-032681.step2.cancellation.json, TD-TC-032681.step3.totals.json<br>TC-032682 → TD-TC-032682.step1.auth-only.json, TD-TC-032682.step2.completion.json, TD-TC-032682.step3.totals.json<br>TC-032683 → TD-TC-032683.step1.auth-only.json, TD-TC-032683.step2.totals.json<br>TC-032684 → TD-TC-032684.json<br>TC-032685 → TD-TC-032685.json<br>TC-032687 → TD-TC-032687.json<br>TC-032688 → TD-TC-032688.json<br>TC-032690 → TD-TC-032690.json<br>TC-032691 → TD-TC-032691.step1.auth-only.json, TD-TC-032691.step2.cancellation.json<br>TC-032692 → TD-TC-032692.step1.auth-only.json, TD-TC-032692.step2.completion.json<br>TC-032693 → TD-TC-032693.json<br>TC-032695 → TD-TC-032695.json<br>TC-032696 → TD-TC-032696.json<br>TC-032697 → TD-TC-032697.json<br>TC-032698 → TD-TC-032698.json<br>TC-032700 → TD-TC-032700.json<br>TC-032701 → TD-TC-032701.json<br>TC-032702 → TD-TC-032702.json<br>TC-032703 → TD-TC-032703.json<br>TC-032708 → TD-TC-032708.json<br>TC-032710 → TD-TC-032710.step1.auth-only.json, TD-TC-032710.step2.cancellation.json<br>TC-032711 → TD-TC-032711.step1.auth-only.json, TD-TC-032711.step2.completion.json<br>TC-032712 → TD-TC-032712.step1.auth-only.json, TD-TC-032712.step2.completion.json, TD-TC-032712.step3.reversal.json<br>TC-032713 → TD-TC-032713.step1.auth-only.json, TD-TC-032713.step2.completion.json, TD-TC-032713.step3.timeout-reversal.json<br>TC-032714 → TD-TC-032714.step1.auth-only.json, TD-TC-032714.step2.completion.json<br>TC-032715 → TD-TC-032715.step1.auth-only.json, TD-TC-032715.step2.completion.json<br>TC-032717 → TD-TC-032717.step1.auth-only.json, TD-TC-032717.step2.cancellation.json, TD-TC-032717.step3.totals.json<br>TC-032718 → TD-TC-032718.step1.auth-only.json, TD-TC-032718.step2.completion.json, TD-TC-032718.step3.totals.json<br>TC-032719 → TD-TC-032719.step1.auth-only.json, TD-TC-032719.step2.totals.json<br>TC-032720 → TD-TC-032720.json<br>TC-032722 → TD-TC-032722.json<br>TC-032723 → TD-TC-032723.json<br>TC-032726 → TD-TC-032726.json<br>TC-032727 → TD-TC-032727.json<br>TC-032730 → TD-TC-032730.json<br>TC-032731 → TD-TC-032731.json<br>TC-032733 → TD-TC-032733.json<br>TC-032734 → TD-TC-032734.json<br>TC-032735 → TD-TC-032735.json<br>TC-032736 → TD-TC-032736.json<br>TC-032738 → TD-TC-032738.json<br>TC-032739 → TD-TC-032739.json<br>TC-032740 → TD-TC-032740.json<br>TC-032741 → TD-TC-032741.json<br>TC-032746 → TD-TC-032746.json<br>TC-032748 → TD-TC-032748.step1.auth-only.json, TD-TC-032748.step2.cancellation.json<br>TC-032749 → TD-TC-032749.step1.auth-only.json, TD-TC-032749.step2.completion.json<br>TC-032750 → TD-TC-032750.step1.auth-only.json, TD-TC-032750.step2.completion.json, TD-TC-032750.step3.reversal.json<br>TC-032751 → TD-TC-032751.step1.auth-only.json, TD-TC-032751.step2.completion.json, TD-TC-032751.step3.timeout-reversal.json<br>TC-032752 → TD-TC-032752.step1.auth-only.json, TD-TC-032752.step2.completion.json<br>TC-032753 → TD-TC-032753.step1.auth-only.json, TD-TC-032753.step2.completion.json<br>TC-032755 → TD-TC-032755.step1.auth-only.json, TD-TC-032755.step2.cancellation.json, TD-TC-032755.step3.totals.json<br>TC-032756 → TD-TC-032756.step1.auth-only.json, TD-TC-032756.step2.completion.json, TD-TC-032756.step3.totals.json<br>TC-032757 → TD-TC-032757.step1.auth-only.json, TD-TC-032757.step2.totals.json<br>TC-032758 → TD-TC-032758.json<br>TC-032760 → TD-TC-032760.json<br>TC-032761 → TD-TC-032761.json<br>TC-032764 → TD-TC-032764.json<br>TC-032766 → TD-TC-032766.json<br>TC-032767 → TD-TC-032767.json<br>TC-032768 → TD-TC-032768.json<br>TC-032769 → TD-TC-032769.json<br>TC-032771 → TD-TC-032771.json<br>TC-032772 → TD-TC-032772.json<br>TC-032773 → TD-TC-032773.json<br>TC-032774 → TD-TC-032774.json<br>TC-032779 → TD-TC-032779.json<br>TC-032781 → TD-TC-032781.step1.auth-only.json, TD-TC-032781.step2.cancellation.json<br>TC-032782 → TD-TC-032782.step1.auth-only.json, TD-TC-032782.step2.completion.json<br>TC-032783 → TD-TC-032783.step1.auth-only.json, TD-TC-032783.step2.completion.json, TD-TC-032783.step3.reversal.json<br>TC-032784 → TD-TC-032784.step1.auth-only.json, TD-TC-032784.step2.completion.json, TD-TC-032784.step3.timeout-reversal.json<br>TC-032785 → TD-TC-032785.step1.auth-only.json, TD-TC-032785.step2.completion.json<br>TC-032786 → TD-TC-032786.step1.auth-only.json, TD-TC-032786.step2.completion.json<br>TC-032788 → TD-TC-032788.step1.auth-only.json, TD-TC-032788.step2.cancellation.json, TD-TC-032788.step3.totals.json<br>TC-032789 → TD-TC-032789.step1.auth-only.json, TD-TC-032789.step2.completion.json, TD-TC-032789.step3.totals.json<br>TC-032790 → TD-TC-032790.step1.auth-only.json, TD-TC-032790.step2.totals.json<br>TC-032791 → TD-TC-032791.json<br>TC-032793 → TD-TC-032793.json<br>TC-032794 → TD-TC-032794.json<br>TC-032797 → TD-TC-032797.json<br>TC-032799 → TD-TC-032799.json<br>TC-032800 → TD-TC-032800.json<br>TC-032801 → TD-TC-032801.json<br>TC-032802 → TD-TC-032802.json<br>TC-032804 → TD-TC-032804.json<br>TC-032805 → TD-TC-032805.json<br>TC-032806 → TD-TC-032806.json<br>TC-032807 → TD-TC-032807.json<br>TC-032812 → TD-TC-032812.json<br>TC-032814 → TD-TC-032814.step1.auth-only.json, TD-TC-032814.step2.cancellation.json<br>TC-032815 → TD-TC-032815.step1.auth-only.json, TD-TC-032815.step2.completion.json<br>TC-032816 → TD-TC-032816.step1.auth-only.json, TD-TC-032816.step2.completion.json, TD-TC-032816.step3.reversal.json<br>TC-032817 → TD-TC-032817.step1.auth-only.json, TD-TC-032817.step2.completion.json, TD-TC-032817.step3.timeout-reversal.json<br>TC-032818 → TD-TC-032818.step1.auth-only.json, TD-TC-032818.step2.completion.json<br>TC-032819 → TD-TC-032819.step1.auth-only.json, TD-TC-032819.step2.completion.json<br>TC-032821 → TD-TC-032821.step1.auth-only.json, TD-TC-032821.step2.cancellation.json, TD-TC-032821.step3.totals.json<br>TC-032822 → TD-TC-032822.step1.auth-only.json, TD-TC-032822.step2.completion.json, TD-TC-032822.step3.totals.json<br>TC-032823 → TD-TC-032823.step1.auth-only.json, TD-TC-032823.step2.totals.json<br>TC-032824 → TD-TC-032824.json<br>TC-032826 → TD-TC-032826.json<br>TC-032827 → TD-TC-032827.json<br>TC-032830 → TD-TC-032830.json<br>TC-032832 → TD-TC-032832.json<br>TC-032833 → TD-TC-032833.json<br>TC-032834 → TD-TC-032834.json<br>TC-032835 → TD-TC-032835.json<br>TC-032837 → TD-TC-032837.json<br>TC-032838 → TD-TC-032838.json<br>TC-032839 → TD-TC-032839.json<br>TC-032840 → TD-TC-032840.json<br>TC-032845 → TD-TC-032845.json<br>TC-032846 → TD-TC-032846.step1.auth-only.json, TD-TC-032846.step2.cancellation.json<br>TC-032847 → TD-TC-032847.step1.auth-only.json, TD-TC-032847.step2.completion.json<br>TC-032848 → TD-TC-032848.step1.auth-only.json, TD-TC-032848.step2.completion.json, TD-TC-032848.step3.reversal.json<br>TC-032849 → TD-TC-032849.step1.auth-only.json, TD-TC-032849.step2.completion.json, TD-TC-032849.step3.timeout-reversal.json<br>TC-032850 → TD-TC-032850.step1.auth-only.json, TD-TC-032850.step2.completion.json<br>TC-032851 → TD-TC-032851.step1.auth-only.json, TD-TC-032851.step2.completion.json<br>TC-032853 → TD-TC-032853.step1.auth-only.json, TD-TC-032853.step2.cancellation.json, TD-TC-032853.step3.totals.json<br>TC-032854 → TD-TC-032854.step1.auth-only.json, TD-TC-032854.step2.completion.json, TD-TC-032854.step3.totals.json<br>TC-032855 → TD-TC-032855.step1.auth-only.json, TD-TC-032855.step2.totals.json<br>TC-032857 → TD-TC-032857.json<br>TC-032858 → TD-TC-032858.json<br>TC-032862 → TD-TC-032862.json<br>TC-032863 → TD-TC-032863.json<br>TC-032865 → TD-TC-032865.json<br>TC-032866 → TD-TC-032866.json<br>TC-032867 → TD-TC-032867.json<br>TC-032868 → TD-TC-032868.json<br>TC-032870 → TD-TC-032870.json<br>TC-032871 → TD-TC-032871.json<br>TC-032872 → TD-TC-032872.json<br>TC-032873 → TD-TC-032873.json<br>TC-032878 → TD-TC-032878.json<br>TC-032880 → TD-TC-032880.step1.auth-only.json, TD-TC-032880.step2.cancellation.json<br>TC-032881 → TD-TC-032881.step1.auth-only.json, TD-TC-032881.step2.completion.json<br>TC-032882 → TD-TC-032882.step1.auth-only.json, TD-TC-032882.step2.completion.json, TD-TC-032882.step3.reversal.json<br>TC-032883 → TD-TC-032883.step1.auth-only.json, TD-TC-032883.step2.completion.json, TD-TC-032883.step3.timeout-reversal.json<br>TC-032884 → TD-TC-032884.step1.auth-only.json, TD-TC-032884.step2.completion.json<br>TC-032885 → TD-TC-032885.step1.auth-only.json, TD-TC-032885.step2.completion.json<br>TC-032887 → TD-TC-032887.step1.auth-only.json, TD-TC-032887.step2.cancellation.json, TD-TC-032887.step3.totals.json<br>TC-032888 → TD-TC-032888.step1.auth-only.json, TD-TC-032888.step2.completion.json, TD-TC-032888.step3.totals.json<br>TC-032889 → TD-TC-032889.step1.auth-only.json, TD-TC-032889.step2.totals.json<br>TC-032890 → TD-TC-032890.json<br>TC-032892 → TD-TC-032892.json<br>TC-032893 → TD-TC-032893.json<br>TC-032896 → TD-TC-032896.json<br>TC-032897 → TD-TC-032897.step1.return.json, TD-TC-032897.step2.totals.json<br>TC-032898 → TD-TC-032898.json<br>TC-032900 → TD-TC-032900.json<br>TC-032901 → TD-TC-032901.step1.return.json, TD-TC-032901.step2.totals.json<br>TC-032902 → TD-TC-032902.json<br>TC-032904 → TD-TC-032904.json<br>TC-032905 → TD-TC-032905.step1.return.json, TD-TC-032905.step2.totals.json<br>TC-032907 → TD-TC-032907.json<br>TC-032908 → TD-TC-032908.step1.return.json, TD-TC-032908.step2.totals.json<br>TC-032910 → TD-TC-032910.json<br>TC-032911 → TD-TC-032911.step1.return.json, TD-TC-032911.step2.totals.json<br>TC-032913 → TD-TC-032913.json<br>TC-032914 → TD-TC-032914.step1.return.json, TD-TC-032914.step2.totals.json<br>TC-032916 → TD-TC-032916.json<br>TC-032917 → TD-TC-032917.step1.return.json, TD-TC-032917.step2.totals.json<br>TC-032919 → TD-TC-032919.json<br>TC-032920 → TD-TC-032920.step1.return.json, TD-TC-032920.step2.totals.json<br>TC-032922 → TD-TC-032922.json<br>TC-032923 → TD-TC-032923.step1.balance-inquiry.json, TD-TC-032923.step2.totals.json<br>TC-032924 → TD-TC-032924.json<br>TC-032926 → TD-TC-032926.json<br>TC-032927 → TD-TC-032927.step1.balance-inquiry.json, TD-TC-032927.step2.totals.json<br>TC-032928 → TD-TC-032928.json<br>TC-032930 → TD-TC-032930.json<br>TC-032931 → TD-TC-032931.step1.balance-inquiry.json, TD-TC-032931.step2.totals.json<br>TC-032933 → TD-TC-032933.json<br>TC-032934 → TD-TC-032934.step1.balance-inquiry.json, TD-TC-032934.step2.totals.json<br>TC-032936 → TD-TC-032936.json<br>TC-032937 → TD-TC-032937.step1.balance-inquiry.json, TD-TC-032937.step2.totals.json<br>TC-032939 → TD-TC-032939.json<br>TC-032940 → TD-TC-032940.step1.balance-inquiry.json, TD-TC-032940.step2.totals.json<br>TC-032942 → TD-TC-032942.json<br>TC-032943 → TD-TC-032943.step1.balance-inquiry.json, TD-TC-032943.step2.totals.json<br>TC-032945 → TD-TC-032945.json<br>TC-032946 → TD-TC-032946.step1.balance-inquiry.json, TD-TC-032946.step2.totals.json<br>TC-032948 → TD-TC-032948.json<br>TC-032949 → TD-TC-032949.step1.sv-activation.json, TD-TC-032949.step2.totals.json<br>TC-032953 → TD-TC-032953.json<br>TC-032954 → TD-TC-032954.step1.sv-activation.json, TD-TC-032954.step2.totals.json<br>TC-032956 → TD-TC-032956.json<br>TC-032957 → TD-TC-032957.step1.sv-activation.json, TD-TC-032957.step2.totals.json<br>TC-032959 → TD-TC-032959.json<br>TC-032960 → TD-TC-032960.step1.sv-activation.json, TD-TC-032960.step2.totals.json<br>TC-032962 → TD-TC-032962.json<br>TC-032963 → TD-TC-032963.step1.sv-activation.json, TD-TC-032963.step2.totals.json<br>TC-032965 → TD-TC-032965.json<br>TC-032966 → TD-TC-032966.step1.sv-activation.json, TD-TC-032966.step2.totals.json<br>TC-032968 → TD-TC-032968.json<br>TC-032969 → TD-TC-032969.step1.sv-deactivation.json, TD-TC-032969.step2.totals.json<br>TC-032973 → TD-TC-032973.json<br>TC-032974 → TD-TC-032974.step1.sv-deactivation.json, TD-TC-032974.step2.totals.json<br>TC-032976 → TD-TC-032976.json<br>TC-032977 → TD-TC-032977.step1.sv-deactivation.json, TD-TC-032977.step2.totals.json<br>TC-032979 → TD-TC-032979.json<br>TC-032980 → TD-TC-032980.step1.sv-deactivation.json, TD-TC-032980.step2.totals.json<br>TC-032982 → TD-TC-032982.json<br>TC-032983 → TD-TC-032983.step1.sv-deactivation.json, TD-TC-032983.step2.totals.json<br>TC-032985 → TD-TC-032985.json<br>TC-032986 → TD-TC-032986.step1.sv-deactivation.json, TD-TC-032986.step2.totals.json<br>TC-032988 → TD-TC-032988.json<br>TC-032989 → TD-TC-032989.step1.sv-balance-merge.json, TD-TC-032989.step2.totals.json<br>TC-032993 → TD-TC-032993.json<br>TC-032994 → TD-TC-032994.step1.sv-balance-merge.json, TD-TC-032994.step2.totals.json<br>TC-032996 → TD-TC-032996.json<br>TC-032997 → TD-TC-032997.step1.sv-balance-merge.json, TD-TC-032997.step2.totals.json<br>TC-032999 → TD-TC-032999.json<br>TC-033000 → TD-TC-033000.step1.sv-balance-merge.json, TD-TC-033000.step2.totals.json<br>TC-033002 → TD-TC-033002.json<br>TC-033003 → TD-TC-033003.step1.sv-balance-merge.json, TD-TC-033003.step2.totals.json<br>TC-033005 → TD-TC-033005.json<br>TC-033006 → TD-TC-033006.step1.sv-balance-merge.json, TD-TC-033006.step2.totals.json<br>TC-033008 → TD-TC-033008.json<br>TC-033009 → TD-TC-033009.step1.sv-replace-card.json, TD-TC-033009.step2.totals.json<br>TC-033013 → TD-TC-033013.json<br>TC-033014 → TD-TC-033014.step1.sv-replace-card.json, TD-TC-033014.step2.totals.json<br>TC-033016 → TD-TC-033016.json<br>TC-033017 → TD-TC-033017.step1.sv-replace-card.json, TD-TC-033017.step2.totals.json<br>TC-033019 → TD-TC-033019.json<br>TC-033020 → TD-TC-033020.step1.sv-replace-card.json, TD-TC-033020.step2.totals.json<br>TC-033022 → TD-TC-033022.json<br>TC-033023 → TD-TC-033023.step1.sv-replace-card.json, TD-TC-033023.step2.totals.json<br>TC-033025 → TD-TC-033025.json<br>TC-033026 → TD-TC-033026.step1.sv-replace-card.json, TD-TC-033026.step2.totals.json<br>TC-033028 → TD-TC-033028.json<br>TC-033029 → TD-TC-033029.step1.sv-recharge.json, TD-TC-033029.step2.totals.json<br>TC-033033 → TD-TC-033033.json<br>TC-033034 → TD-TC-033034.step1.sv-recharge.json, TD-TC-033034.step2.totals.json<br>TC-033036 → TD-TC-033036.json<br>TC-033037 → TD-TC-033037.step1.sv-recharge.json, TD-TC-033037.step2.totals.json<br>TC-033039 → TD-TC-033039.json<br>TC-033040 → TD-TC-033040.step1.sv-recharge.json, TD-TC-033040.step2.totals.json<br>TC-033042 → TD-TC-033042.json<br>TC-033043 → TD-TC-033043.step1.sv-recharge.json, TD-TC-033043.step2.totals.json<br>TC-033045 → TD-TC-033045.json<br>TC-033046 → TD-TC-033046.step1.sv-recharge.json, TD-TC-033046.step2.totals.json<br>TC-033048 → TD-TC-033048.json<br>TC-033049 → TD-TC-033049.json<br>TC-033050 → TD-TC-033050.json<br>TC-033051 → TD-TC-033051.json<br>TC-033052 → TD-TC-033052.json<br>TC-033053 → TD-TC-033053.json<br>TC-033054 → TD-TC-033054.json<br>TC-033055 → TD-TC-033055.json<br>TC-033056 → TD-TC-033056.json<br>TC-033057 → TD-TC-033057.json<br>TC-033058 → TD-TC-033058.json<br>TC-033059 → TD-TC-033059.json<br>TC-033060 → TD-TC-033060.json<br>TC-033061 → TD-TC-033061.json<br>TC-033062 → TD-TC-033062.json<br>TC-033064 → TD-TC-033064.json<br>TC-033066 → TD-TC-033066.json<br>TC-033068 → TD-TC-033068.json<br>TC-033070 → TD-TC-033070.json<br>TC-033072 → TD-TC-033072.json<br>TC-033074 → TD-TC-033074.json<br>TC-033076 → TD-TC-033076.json<br>TC-033077 → TD-TC-033077.json<br>TC-033079 → TD-TC-033079.json<br>TC-033080 → TD-TC-033080.json<br>TC-033082 → TD-TC-033082.json<br>TC-033084 → TD-TC-033084.json<br>TC-033086 → TD-TC-033086.json<br>TC-033088 → TD-TC-033088.json<br>TC-033090 → TD-TC-033090.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032483.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032488** (BR52_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-032488.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5568644804779864`**<br>• **Card Discretionary Block Data** = **`29022013988756529510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`0097`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-032488.json line 10](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032488.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-032582 → TD-TC-032582.json<br>TC-032587 → TD-TC-032587.json<br>TC-032588 → TD-TC-032588.step1.purchase.json, TD-TC-032588.step2.reversal.json<br>TC-032589 → TD-TC-032589.step1.purchase.json, TD-TC-032589.step2.timeout-reversal.json<br>TC-032592 → TD-TC-032592.step1.purchase.json, TD-TC-032592.step2.timeout-reversal.json<br>TC-032593 → TD-TC-032593.step1.purchase.json, TD-TC-032593.step2.timeout-reversal.json<br>TC-032594 → TD-TC-032594.step1.purchase.json, TD-TC-032594.step2.timeout-reversal.json, TD-TC-032594.step3.timeout-reversal.json, TD-TC-032594.step4.timeout-reversal.json<br>TC-032595 → TD-TC-032595.step1.purchase.json, TD-TC-032595.step2.reversal.json, TD-TC-032595.step3.totals.json<br>TC-032596 → TD-TC-032596.step1.purchase.json, TD-TC-032596.step2.totals.json<br>TC-032830 → TD-TC-032830.json<br>TC-032832 → TD-TC-032832.json<br>TC-032833 → TD-TC-032833.json<br>TC-032834 → TD-TC-032834.json<br>TC-032835 → TD-TC-032835.json<br>TC-032837 → TD-TC-032837.json<br>TC-032838 → TD-TC-032838.json<br>TC-032839 → TD-TC-032839.json<br>TC-032840 → TD-TC-032840.json<br>TC-032845 → TD-TC-032845.json<br>TC-032846 → TD-TC-032846.step1.auth-only.json, TD-TC-032846.step2.cancellation.json<br>TC-032847 → TD-TC-032847.step1.auth-only.json, TD-TC-032847.step2.completion.json<br>TC-032848 → TD-TC-032848.step1.auth-only.json, TD-TC-032848.step2.completion.json, TD-TC-032848.step3.reversal.json<br>TC-032849 → TD-TC-032849.step1.auth-only.json, TD-TC-032849.step2.completion.json, TD-TC-032849.step3.timeout-reversal.json<br>TC-032850 → TD-TC-032850.step1.auth-only.json, TD-TC-032850.step2.completion.json<br>TC-032851 → TD-TC-032851.step1.auth-only.json, TD-TC-032851.step2.completion.json<br>TC-032853 → TD-TC-032853.step1.auth-only.json, TD-TC-032853.step2.cancellation.json, TD-TC-032853.step3.totals.json<br>TC-032854 → TD-TC-032854.step1.auth-only.json, TD-TC-032854.step2.completion.json, TD-TC-032854.step3.totals.json<br>TC-032855 → TD-TC-032855.step1.auth-only.json, TD-TC-032855.step2.totals.json<br>TC-032857 → TD-TC-032857.json<br>TC-032858 → TD-TC-032858.json<br>TC-032862 → TD-TC-032862.json<br>TC-032916 → TD-TC-032916.json<br>TC-032917 → TD-TC-032917.step1.return.json, TD-TC-032917.step2.totals.json<br>TC-032942 → TD-TC-032942.json<br>TC-032943 → TD-TC-032943.step1.balance-inquiry.json, TD-TC-032943.step2.totals.json<br>TC-032962 → TD-TC-032962.json<br>TC-032963 → TD-TC-032963.step1.sv-activation.json, TD-TC-032963.step2.totals.json<br>TC-032982 → TD-TC-032982.json<br>TC-032983 → TD-TC-032983.step1.sv-deactivation.json, TD-TC-032983.step2.totals.json<br>TC-033002 → TD-TC-033002.json<br>TC-033003 → TD-TC-033003.step1.sv-balance-merge.json, TD-TC-033003.step2.totals.json<br>TC-033022 → TD-TC-033022.json<br>TC-033023 → TD-TC-033023.step1.sv-replace-card.json, TD-TC-033023.step2.totals.json<br>TC-033042 → TD-TC-033042.json<br>TC-033043 → TD-TC-033043.step1.sv-recharge.json, TD-TC-033043.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569105247647786`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`325821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-032582.json line 27](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032582.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-032643 → TD-TC-032643.step1.auth-only.json, TD-TC-032643.step2.totals.json<br>TC-032683 → TD-TC-032683.step1.auth-only.json, TD-TC-032683.step2.totals.json<br>TC-032719 → TD-TC-032719.step1.auth-only.json, TD-TC-032719.step2.totals.json<br>TC-032757 → TD-TC-032757.step1.auth-only.json, TD-TC-032757.step2.totals.json<br>TC-032790 → TD-TC-032790.step1.auth-only.json, TD-TC-032790.step2.totals.json<br>TC-032823 → TD-TC-032823.step1.auth-only.json, TD-TC-032823.step2.totals.json<br>TC-032855 → TD-TC-032855.step1.auth-only.json, TD-TC-032855.step2.totals.json<br>TC-032889 → TD-TC-032889.step1.auth-only.json, TD-TC-032889.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032643** (BR52_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-032643.step1.auth-only.json`, `TD-TC-032643.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032643.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532682990067010`**<br>• **Card Discretionary Block Data** = **`32032013480341493710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`326431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032643.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MWVCGUQ9`**<br>• **Software Version** = **`SCTGWFYN`**<br>• **Firmware Version** = **`4RP5LHLY`**<br>• **Sequence Number** = **`326432`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-032643.step2.totals.json line 20](<../../../../30_11_11_full_run/paypoint_stored_value/test_data/TD-TC-032643.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-032489 → TD-TC-032489.step1.purchase.json, TD-TC-032489.step2.reversal.json<br>TC-032490 → TD-TC-032490.step1.purchase.json, TD-TC-032490.step2.timeout-reversal.json<br>TC-032491 → TD-TC-032491.step1.purchase.json, TD-TC-032491.step2.timeout-reversal.json, TD-TC-032491.step3.timeout-reversal.json<br>TC-032493 → TD-TC-032493.step1.purchase.json, TD-TC-032493.step2.timeout-reversal.json<br>TC-032494 → TD-TC-032494.step1.purchase.json, TD-TC-032494.step2.timeout-reversal.json<br>TC-032495 → TD-TC-032495.step1.purchase.json, TD-TC-032495.step2.timeout-reversal.json, TD-TC-032495.step3.timeout-reversal.json, TD-TC-032495.step4.timeout-reversal.json<br>TC-032506 → TD-TC-032506.step1.purchase.json, TD-TC-032506.step2.reversal.json<br>TC-032507 → TD-TC-032507.step1.purchase.json, TD-TC-032507.step2.timeout-reversal.json<br>TC-032508 → TD-TC-032508.step1.purchase.json, TD-TC-032508.step2.timeout-reversal.json, TD-TC-032508.step3.timeout-reversal.json<br>TC-032510 → TD-TC-032510.step1.purchase.json, TD-TC-032510.step2.timeout-reversal.json<br>TC-032511 → TD-TC-032511.step1.purchase.json, TD-TC-032511.step2.timeout-reversal.json<br>TC-032512 → TD-TC-032512.step1.purchase.json, TD-TC-032512.step2.timeout-reversal.json, TD-TC-032512.step3.timeout-reversal.json, TD-TC-032512.step4.timeout-reversal.json<br>TC-032513 → TD-TC-032513.step1.purchase.json, TD-TC-032513.step2.reversal.json, TD-TC-032513.step3.totals.json<br>TC-032517 → TD-TC-032517.step1.purchase.json, TD-TC-032517.step2.reversal.json<br>TC-032524 → TD-TC-032524.step1.purchase.json, TD-TC-032524.step2.reversal.json<br>TC-032525 → TD-TC-032525.step1.purchase.json, TD-TC-032525.step2.timeout-reversal.json<br>TC-032526 → TD-TC-032526.step1.purchase.json, TD-TC-032526.step2.timeout-reversal.json, TD-TC-032526.step3.timeout-reversal.json<br>TC-032528 → TD-TC-032528.step1.purchase.json, TD-TC-032528.step2.timeout-reversal.json<br>TC-032529 → TD-TC-032529.step1.purchase.json, TD-TC-032529.step2.timeout-reversal.json<br>TC-032530 → TD-TC-032530.step1.purchase.json, TD-TC-032530.step2.timeout-reversal.json, TD-TC-032530.step3.timeout-reversal.json, TD-TC-032530.step4.timeout-reversal.json<br>TC-032531 → TD-TC-032531.step1.purchase.json, TD-TC-032531.step2.reversal.json, TD-TC-032531.step3.totals.json<br>TC-032540 → TD-TC-032540.step1.purchase.json, TD-TC-032540.step2.reversal.json<br>TC-032541 → TD-TC-032541.step1.purchase.json, TD-TC-032541.step2.timeout-reversal.json<br>TC-032542 → TD-TC-032542.step1.purchase.json, TD-TC-032542.step2.timeout-reversal.json, TD-TC-032542.step3.timeout-reversal.json<br>TC-032544 → TD-TC-032544.step1.purchase.json, TD-TC-032544.step2.timeout-reversal.json<br>TC-032545 → TD-TC-032545.step1.purchase.json, TD-TC-032545.step2.timeout-reversal.json<br>TC-032546 → TD-TC-032546.step1.purchase.json, TD-TC-032546.step2.timeout-reversal.json, TD-TC-032546.step3.timeout-reversal.json, TD-TC-032546.step4.timeout-reversal.json<br>TC-032547 → TD-TC-032547.step1.purchase.json, TD-TC-032547.step2.reversal.json, TD-TC-032547.step3.totals.json<br>TC-032556 → TD-TC-032556.step1.purchase.json, TD-TC-032556.step2.reversal.json<br>TC-032557 → TD-TC-032557.step1.purchase.json, TD-TC-032557.step2.timeout-reversal.json<br>TC-032558 → TD-TC-032558.step1.purchase.json, TD-TC-032558.step2.timeout-reversal.json, TD-TC-032558.step3.timeout-reversal.json<br>TC-032560 → TD-TC-032560.step1.purchase.json, TD-TC-032560.step2.timeout-reversal.json<br>TC-032561 → TD-TC-032561.step1.purchase.json, TD-TC-032561.step2.timeout-reversal.json<br>TC-032562 → TD-TC-032562.step1.purchase.json, TD-TC-032562.step2.timeout-reversal.json, TD-TC-032562.step3.timeout-reversal.json, TD-TC-032562.step4.timeout-reversal.json<br>TC-032563 → TD-TC-032563.step1.purchase.json, TD-TC-032563.step2.reversal.json, TD-TC-032563.step3.totals.json<br>TC-032572 → TD-TC-032572.step1.purchase.json, TD-TC-032572.step2.reversal.json<br>TC-032573 → TD-TC-032573.step1.purchase.json, TD-TC-032573.step2.timeout-reversal.json<br>TC-032574 → TD-TC-032574.step1.purchase.json, TD-TC-032574.step2.timeout-reversal.json, TD-TC-032574.step3.timeout-reversal.json<br>TC-032576 → TD-TC-032576.step1.purchase.json, TD-TC-032576.step2.timeout-reversal.json<br>TC-032577 → TD-TC-032577.step1.purchase.json, TD-TC-032577.step2.timeout-reversal.json<br>TC-032578 → TD-TC-032578.step1.purchase.json, TD-TC-032578.step2.timeout-reversal.json, TD-TC-032578.step3.timeout-reversal.json, TD-TC-032578.step4.timeout-reversal.json<br>TC-032579 → TD-TC-032579.step1.purchase.json, TD-TC-032579.step2.reversal.json, TD-TC-032579.step3.totals.json<br>TC-032588 → TD-TC-032588.step1.purchase.json, TD-TC-032588.step2.reversal.json<br>TC-032589 → TD-TC-032589.step1.purchase.json, TD-TC-032589.step2.timeout-reversal.json<br>TC-032590 → TD-TC-032590.step1.purchase.json, TD-TC-032590.step2.timeout-reversal.json, TD-TC-032590.step3.timeout-reversal.json<br>TC-032592 → TD-TC-032592.step1.purchase.json, TD-TC-032592.step2.timeout-reversal.json<br>TC-032593 → TD-TC-032593.step1.purchase.json, TD-TC-032593.step2.timeout-reversal.json<br>TC-032594 → TD-TC-032594.step1.purchase.json, TD-TC-032594.step2.timeout-reversal.json, TD-TC-032594.step3.timeout-reversal.json, TD-TC-032594.step4.timeout-reversal.json<br>TC-032595 → TD-TC-032595.step1.purchase.json, TD-TC-032595.step2.reversal.json, TD-TC-032595.step3.totals.json<br>TC-032604 → TD-TC-032604.step1.purchase.json, TD-TC-032604.step2.reversal.json<br>TC-032605 → TD-TC-032605.step1.purchase.json, TD-TC-032605.step2.timeout-reversal.json<br>TC-032606 → TD-TC-032606.step1.purchase.json, TD-TC-032606.step2.timeout-reversal.json, TD-TC-032606.step3.timeout-reversal.json<br>TC-032608 → TD-TC-032608.step1.purchase.json, TD-TC-032608.step2.timeout-reversal.json<br>TC-032609 → TD-TC-032609.step1.purchase.json, TD-TC-032609.step2.timeout-reversal.json<br>TC-032610 → TD-TC-032610.step1.purchase.json, TD-TC-032610.step2.timeout-reversal.json, TD-TC-032610.step3.timeout-reversal.json, TD-TC-032610.step4.timeout-reversal.json<br>TC-032611 → TD-TC-032611.step1.purchase.json, TD-TC-032611.step2.reversal.json, TD-TC-032611.step3.totals.json<br>TC-032632 → TD-TC-032632.step1.auth-only.json, TD-TC-032632.step2.cancellation.json<br>TC-032634 → TD-TC-032634.step1.auth-only.json, TD-TC-032634.step2.completion.json, TD-TC-032634.step3.reversal.json<br>TC-032635 → TD-TC-032635.step1.auth-only.json, TD-TC-032635.step2.completion.json, TD-TC-032635.step3.timeout-reversal.json<br>TC-032640 → TD-TC-032640.step1.auth-only.json, TD-TC-032640.step2.cancellation.json, TD-TC-032640.step3.cancellation.json<br>TC-032641 → TD-TC-032641.step1.auth-only.json, TD-TC-032641.step2.cancellation.json, TD-TC-032641.step3.totals.json<br>TC-032672 → TD-TC-032672.step1.auth-only.json, TD-TC-032672.step2.cancellation.json<br>TC-032674 → TD-TC-032674.step1.auth-only.json, TD-TC-032674.step2.completion.json, TD-TC-032674.step3.reversal.json<br>TC-032675 → TD-TC-032675.step1.auth-only.json, TD-TC-032675.step2.completion.json, TD-TC-032675.step3.timeout-reversal.json<br>TC-032680 → TD-TC-032680.step1.auth-only.json, TD-TC-032680.step2.cancellation.json, TD-TC-032680.step3.cancellation.json<br>TC-032681 → TD-TC-032681.step1.auth-only.json, TD-TC-032681.step2.cancellation.json, TD-TC-032681.step3.totals.json<br>TC-032691 → TD-TC-032691.step1.auth-only.json, TD-TC-032691.step2.cancellation.json<br>TC-032710 → TD-TC-032710.step1.auth-only.json, TD-TC-032710.step2.cancellation.json<br>TC-032712 → TD-TC-032712.step1.auth-only.json, TD-TC-032712.step2.completion.json, TD-TC-032712.step3.reversal.json<br>TC-032713 → TD-TC-032713.step1.auth-only.json, TD-TC-032713.step2.completion.json, TD-TC-032713.step3.timeout-reversal.json<br>TC-032716 → TD-TC-032716.step1.auth-only.json, TD-TC-032716.step2.cancellation.json, TD-TC-032716.step3.cancellation.json<br>TC-032717 → TD-TC-032717.step1.auth-only.json, TD-TC-032717.step2.cancellation.json, TD-TC-032717.step3.totals.json<br>TC-032730 → TD-TC-032730.json<br>TC-032748 → TD-TC-032748.step1.auth-only.json, TD-TC-032748.step2.cancellation.json<br>TC-032750 → TD-TC-032750.step1.auth-only.json, TD-TC-032750.step2.completion.json, TD-TC-032750.step3.reversal.json<br>TC-032751 → TD-TC-032751.step1.auth-only.json, TD-TC-032751.step2.completion.json, TD-TC-032751.step3.timeout-reversal.json<br>TC-032754 → TD-TC-032754.step1.auth-only.json, TD-TC-032754.step2.cancellation.json, TD-TC-032754.step3.cancellation.json<br>TC-032755 → TD-TC-032755.step1.auth-only.json, TD-TC-032755.step2.cancellation.json, TD-TC-032755.step3.totals.json<br>TC-032781 → TD-TC-032781.step1.auth-only.json, TD-TC-032781.step2.cancellation.json<br>TC-032783 → TD-TC-032783.step1.auth-only.json, TD-TC-032783.step2.completion.json, TD-TC-032783.step3.reversal.json<br>TC-032784 → TD-TC-032784.step1.auth-only.json, TD-TC-032784.step2.completion.json, TD-TC-032784.step3.timeout-reversal.json<br>TC-032787 → TD-TC-032787.step1.auth-only.json, TD-TC-032787.step2.cancellation.json, TD-TC-032787.step3.cancellation.json<br>TC-032788 → TD-TC-032788.step1.auth-only.json, TD-TC-032788.step2.cancellation.json, TD-TC-032788.step3.totals.json<br>TC-032814 → TD-TC-032814.step1.auth-only.json, TD-TC-032814.step2.cancellation.json<br>TC-032816 → TD-TC-032816.step1.auth-only.json, TD-TC-032816.step2.completion.json, TD-TC-032816.step3.reversal.json<br>TC-032817 → TD-TC-032817.step1.auth-only.json, TD-TC-032817.step2.completion.json, TD-TC-032817.step3.timeout-reversal.json<br>TC-032820 → TD-TC-032820.step1.auth-only.json, TD-TC-032820.step2.cancellation.json, TD-TC-032820.step3.cancellation.json<br>TC-032821 → TD-TC-032821.step1.auth-only.json, TD-TC-032821.step2.cancellation.json, TD-TC-032821.step3.totals.json<br>TC-032846 → TD-TC-032846.step1.auth-only.json, TD-TC-032846.step2.cancellation.json<br>TC-032848 → TD-TC-032848.step1.auth-only.json, TD-TC-032848.step2.completion.json, TD-TC-032848.step3.reversal.json<br>TC-032849 → TD-TC-032849.step1.auth-only.json, TD-TC-032849.step2.completion.json, TD-TC-032849.step3.timeout-reversal.json<br>TC-032852 → TD-TC-032852.step1.auth-only.json, TD-TC-032852.step2.cancellation.json, TD-TC-032852.step3.cancellation.json<br>TC-032853 → TD-TC-032853.step1.auth-only.json, TD-TC-032853.step2.cancellation.json, TD-TC-032853.step3.totals.json<br>TC-032880 → TD-TC-032880.step1.auth-only.json, TD-TC-032880.step2.cancellation.json<br>TC-032882 → TD-TC-032882.step1.auth-only.json, TD-TC-032882.step2.completion.json, TD-TC-032882.step3.reversal.json<br>TC-032883 → TD-TC-032883.step1.auth-only.json, TD-TC-032883.step2.completion.json, TD-TC-032883.step3.timeout-reversal.json<br>TC-032886 → TD-TC-032886.step1.auth-only.json, TD-TC-032886.step2.cancellation.json, TD-TC-032886.step3.cancellation.json<br>TC-032887 → TD-TC-032887.step1.auth-only.json, TD-TC-032887.step2.cancellation.json, TD-TC-032887.step3.totals.json<br>TC-032896 → TD-TC-032896.json<br>TC-032897 → TD-TC-032897.step1.return.json, TD-TC-032897.step2.totals.json<br>TC-032898 → TD-TC-032898.json<br>TC-032900 → TD-TC-032900.json<br>TC-032901 → TD-TC-032901.step1.return.json, TD-TC-032901.step2.totals.json<br>TC-032902 → TD-TC-032902.json<br>TC-032904 → TD-TC-032904.json<br>TC-032905 → TD-TC-032905.step1.return.json, TD-TC-032905.step2.totals.json<br>TC-032907 → TD-TC-032907.json<br>TC-032908 → TD-TC-032908.step1.return.json, TD-TC-032908.step2.totals.json<br>TC-032910 → TD-TC-032910.json<br>TC-032911 → TD-TC-032911.step1.return.json, TD-TC-032911.step2.totals.json<br>TC-032913 → TD-TC-032913.json<br>TC-032914 → TD-TC-032914.step1.return.json, TD-TC-032914.step2.totals.json<br>TC-032916 → TD-TC-032916.json<br>TC-032917 → TD-TC-032917.step1.return.json, TD-TC-032917.step2.totals.json<br>TC-032919 → TD-TC-032919.json<br>TC-032920 → TD-TC-032920.step1.return.json, TD-TC-032920.step2.totals.json<br>TC-032922 → TD-TC-032922.json<br>TC-032923 → TD-TC-032923.step1.balance-inquiry.json, TD-TC-032923.step2.totals.json<br>TC-032924 → TD-TC-032924.json<br>TC-032926 → TD-TC-032926.json<br>TC-032927 → TD-TC-032927.step1.balance-inquiry.json, TD-TC-032927.step2.totals.json<br>TC-032928 → TD-TC-032928.json<br>TC-032930 → TD-TC-032930.json<br>TC-032931 → TD-TC-032931.step1.balance-inquiry.json, TD-TC-032931.step2.totals.json<br>TC-032933 → TD-TC-032933.json<br>TC-032934 → TD-TC-032934.step1.balance-inquiry.json, TD-TC-032934.step2.totals.json<br>TC-032936 → TD-TC-032936.json<br>TC-032937 → TD-TC-032937.step1.balance-inquiry.json, TD-TC-032937.step2.totals.json<br>TC-032939 → TD-TC-032939.json<br>TC-032940 → TD-TC-032940.step1.balance-inquiry.json, TD-TC-032940.step2.totals.json<br>TC-032942 → TD-TC-032942.json<br>TC-032943 → TD-TC-032943.step1.balance-inquiry.json, TD-TC-032943.step2.totals.json<br>TC-032945 → TD-TC-032945.json<br>TC-032946 → TD-TC-032946.step1.balance-inquiry.json, TD-TC-032946.step2.totals.json<br>TC-032948 → TD-TC-032948.json<br>TC-032949 → TD-TC-032949.step1.sv-activation.json, TD-TC-032949.step2.totals.json<br>TC-032953 → TD-TC-032953.json<br>TC-032954 → TD-TC-032954.step1.sv-activation.json, TD-TC-032954.step2.totals.json<br>TC-032956 → TD-TC-032956.json<br>TC-032957 → TD-TC-032957.step1.sv-activation.json, TD-TC-032957.step2.totals.json<br>TC-032959 → TD-TC-032959.json<br>TC-032960 → TD-TC-032960.step1.sv-activation.json, TD-TC-032960.step2.totals.json<br>TC-032962 → TD-TC-032962.json<br>TC-032963 → TD-TC-032963.step1.sv-activation.json, TD-TC-032963.step2.totals.json<br>TC-032965 → TD-TC-032965.json<br>TC-032966 → TD-TC-032966.step1.sv-activation.json, TD-TC-032966.step2.totals.json<br>TC-032968 → TD-TC-032968.json<br>TC-032969 → TD-TC-032969.step1.sv-deactivation.json, TD-TC-032969.step2.totals.json<br>TC-032973 → TD-TC-032973.json<br>TC-032974 → TD-TC-032974.step1.sv-deactivation.json, TD-TC-032974.step2.totals.json<br>TC-032976 → TD-TC-032976.json<br>TC-032977 → TD-TC-032977.step1.sv-deactivation.json, TD-TC-032977.step2.totals.json<br>TC-032979 → TD-TC-032979.json<br>TC-032980 → TD-TC-032980.step1.sv-deactivation.json, TD-TC-032980.step2.totals.json<br>TC-032982 → TD-TC-032982.json<br>TC-032983 → TD-TC-032983.step1.sv-deactivation.json, TD-TC-032983.step2.totals.json<br>TC-032985 → TD-TC-032985.json<br>TC-032986 → TD-TC-032986.step1.sv-deactivation.json, TD-TC-032986.step2.totals.json<br>TC-032988 → TD-TC-032988.json<br>TC-032989 → TD-TC-032989.step1.sv-balance-merge.json, TD-TC-032989.step2.totals.json<br>TC-032993 → TD-TC-032993.json<br>TC-032994 → TD-TC-032994.step1.sv-balance-merge.json, TD-TC-032994.step2.totals.json<br>TC-032996 → TD-TC-032996.json<br>TC-032997 → TD-TC-032997.step1.sv-balance-merge.json, TD-TC-032997.step2.totals.json<br>TC-032999 → TD-TC-032999.json<br>TC-033000 → TD-TC-033000.step1.sv-balance-merge.json, TD-TC-033000.step2.totals.json<br>TC-033002 → TD-TC-033002.json<br>TC-033003 → TD-TC-033003.step1.sv-balance-merge.json, TD-TC-033003.step2.totals.json<br>TC-033005 → TD-TC-033005.json<br>TC-033006 → TD-TC-033006.step1.sv-balance-merge.json, TD-TC-033006.step2.totals.json<br>TC-033008 → TD-TC-033008.json<br>TC-033009 → TD-TC-033009.step1.sv-replace-card.json, TD-TC-033009.step2.totals.json<br>TC-033013 → TD-TC-033013.json<br>TC-033014 → TD-TC-033014.step1.sv-replace-card.json, TD-TC-033014.step2.totals.json<br>TC-033016 → TD-TC-033016.json<br>TC-033017 → TD-TC-033017.step1.sv-replace-card.json, TD-TC-033017.step2.totals.json<br>TC-033019 → TD-TC-033019.json<br>TC-033020 → TD-TC-033020.step1.sv-replace-card.json, TD-TC-033020.step2.totals.json<br>TC-033022 → TD-TC-033022.json<br>TC-033023 → TD-TC-033023.step1.sv-replace-card.json, TD-TC-033023.step2.totals.json<br>TC-033025 → TD-TC-033025.json<br>TC-033026 → TD-TC-033026.step1.sv-replace-card.json, TD-TC-033026.step2.totals.json<br>TC-033028 → TD-TC-033028.json<br>TC-033029 → TD-TC-033029.step1.sv-recharge.json, TD-TC-033029.step2.totals.json<br>TC-033033 → TD-TC-033033.json<br>TC-033034 → TD-TC-033034.step1.sv-recharge.json, TD-TC-033034.step2.totals.json<br>TC-033036 → TD-TC-033036.json<br>TC-033037 → TD-TC-033037.step1.sv-recharge.json, TD-TC-033037.step2.totals.json<br>TC-033039 → TD-TC-033039.json<br>TC-033040 → TD-TC-033040.step1.sv-recharge.json, TD-TC-033040.step2.totals.json<br>TC-033042 → TD-TC-033042.json<br>TC-033043 → TD-TC-033043.step1.sv-recharge.json, TD-TC-033043.step2.totals.json<br>TC-033045 → TD-TC-033045.json<br>TC-033046 → TD-TC-033046.step1.sv-recharge.json, TD-TC-033046.step2.totals.json<br>TC-033063 → TD-TC-033063.step1.purchase.json, TD-TC-033063.step2.reversal.json, TD-TC-033063.step3.reversal.json<br>TC-033065 → TD-TC-033065.step1.purchase.json, TD-TC-033065.step2.reversal.json, TD-TC-033065.step3.reversal.json<br>TC-033067 → TD-TC-033067.step1.purchase.json, TD-TC-033067.step2.reversal.json, TD-TC-033067.step3.reversal.json<br>TC-033069 → TD-TC-033069.step1.purchase.json, TD-TC-033069.step2.reversal.json, TD-TC-033069.step3.reversal.json<br>TC-033071 → TD-TC-033071.step1.purchase.json, TD-TC-033071.step2.reversal.json, TD-TC-033071.step3.reversal.json<br>TC-033073 → TD-TC-033073.step1.purchase.json, TD-TC-033073.step2.reversal.json, TD-TC-033073.step3.reversal.json<br>TC-033075 → TD-TC-033075.step1.purchase.json, TD-TC-033075.step2.reversal.json, TD-TC-033075.step3.reversal.json<br>TC-033092 → TD-TC-033092.json<br>TC-033093 → TD-TC-033093.json<br>TC-033094 → TD-TC-033094.json<br>TC-033095 → TD-TC-033095.json<br>TC-033096 → TD-TC-033096.json<br>TC-033097 → TD-TC-033097.json<br>TC-033098 → TD-TC-033098.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-032496.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032489** (BR52_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-032489.step1.purchase.json`, `TD-TC-032489.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-032489.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567014450557371`**<br>• **Card Discretionary Block Data** = **`31072019508001847410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324891`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-032489.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5567014450557371`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`324891`**<br>• **Approval Number** = **`ROO7UG`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/paypoint_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-032615 → TD-TC-032615.json<br>TC-032621 → TD-TC-032621.json<br>TC-032622 → TD-TC-032622.json<br>TC-032630 → TD-TC-032630.json<br>TC-032654 → TD-TC-032654.json<br>TC-032660 → TD-TC-032660.json<br>TC-032661 → TD-TC-032661.json<br>TC-032669 → TD-TC-032669.json<br>TC-032693 → TD-TC-032693.json<br>TC-032700 → TD-TC-032700.json<br>TC-032708 → TD-TC-032708.json<br>TC-032731 → TD-TC-032731.json<br>TC-032738 → TD-TC-032738.json<br>TC-032746 → TD-TC-032746.json<br>TC-032764 → TD-TC-032764.json<br>TC-032771 → TD-TC-032771.json<br>TC-032779 → TD-TC-032779.json<br>TC-032797 → TD-TC-032797.json<br>TC-032804 → TD-TC-032804.json<br>TC-032812 → TD-TC-032812.json<br>TC-032830 → TD-TC-032830.json<br>TC-032837 → TD-TC-032837.json<br>TC-032845 → TD-TC-032845.json<br>TC-032863 → TD-TC-032863.json<br>TC-032870 → TD-TC-032870.json<br>TC-032878 → TD-TC-032878.json<br>TC-033106 → TD-TC-033106.json<br>TC-033107 → TD-TC-033107.json<br>TC-033108 → TD-TC-033108.json<br>TC-033109 → TD-TC-033109.json<br>TC-033110 → TD-TC-033110.json<br>TC-033111 → TD-TC-033111.json<br>TC-033113 → TD-TC-033113.json<br>TC-033114 → TD-TC-033114.json<br>TC-033117 → TD-TC-033117.json<br>TC-033118 → TD-TC-033118.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032615** (BR52_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-032615.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5560938344715919`**<br>• **Card Discretionary Block Data** = **`27032015143130224110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`326151`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/paypoint_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033116 → TD-TC-033116.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033116** (BR52_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-033116.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533009650968429`**<br>• **Card Discretionary Block Data** = **`30022017053529864310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/paypoint_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A7 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `bd9473ec`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `25395bd1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e95dfe4f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d413bdff`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c6b86a33`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `18d16f39`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `98cbea87`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-032582/583/584 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-032582, TD-TC-032583, TD-TC-032584 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-032484`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-032484 steps 1-2 and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether PayPoint Stored Value is card type 078 (Phone) or 079 is not stated by the test data or rules<br><br>**Action:** validator expects card type 020 Credit<br><br>**Recorded review:** `9f9244c5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032484** (BR52_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032484.step1.purchase.json`, `TD-TC-032484.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-032484 steps 1-2 and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether PayPoint Stored Value is card type 078 (Phone) or 079 is not stated by the test data or rules ⚠️<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-032483`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-032483.json and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether PayPoint Stored Value is 078 or 079 is not decided by the test data or rules<br><br>**Action:** validator expects card type 020 Credit<br><br>**Recorded review:** `103a884e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032483** (BR52_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032483.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-032483.json and `code E-2b 078` (compendium p.275: '078 Phone Stored value', '079 Stored value'): 020 Credit does not fit a stored value card, but whether PayPoint Stored Value is 078 or 079 is not decided by the test data or rules ⚠️<br><br>**Step 4: Action.** validator expects card type 020 Credit

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-032496`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-032496 (test_cases.jsonl line 14) and its three legs: the reversal step has no stated Response Code; choosing one needs a host setup or reference run (precedent C-04)<br><br>**Action:** one expected Response Code per step<br><br>**Recorded review:** `53048201`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032496** (BR52_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-032496.step1.purchase.json`, `TD-TC-032496.step2.reversal.json`, `TD-TC-032496.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response step 2`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG); TC-level acceptable codes 5, 6, B, D, N, W for the totals` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-032496 (test_cases.jsonl line 14) and its three legs: the reversal step has no stated Response Code; choosing one needs a host setup or reference run (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-032582`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-032582.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `b369ec7e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032582** (BR52_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-032582.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0629` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-032582.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-032628`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TD-TC-032628 steps 1-2: step 1 EMV Auth Only (TT 3, Table 005 = 051), step 2 completion has no Segment 130; no rule found that decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `93f38573`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032628** (BR52_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-032628.step1.auth-only.json`, `TD-TC-032628.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) on completion of EMV Auth Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-032628 steps 1-2: step 1 EMV Auth Only (TT 3, Table 005 = 051), step 2 completion has no Segment 130; no rule found that decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-032642`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-032642 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `ef272923`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032642** (BR52_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-032642.step1.auth-only.json`, `TD-TC-032642.step2.completion.json`, `TD-TC-032642.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only CC bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-032642 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-032897`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-032897 steps 1-2; a Merchandise Return gives a negative net amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `d85fde04`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032897** (BR52_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-032897.step1.return.json`, `TD-TC-032897.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-032897 steps 1-2; a Merchandise Return gives a negative net amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-032485 → TD-TC-032485.step1.purchase.json, TD-TC-032485.step2.reversal.json<br>TC-032487 → TD-TC-032487.step1.purchase.json, TD-TC-032487.step2.timeout-reversal.json<br>TC-032502 → TD-TC-032502.step1.purchase.json, TD-TC-032502.step2.reversal.json<br>TC-032504 → TD-TC-032504.step1.purchase.json, TD-TC-032504.step2.timeout-reversal.json<br>TC-032520 → TD-TC-032520.step1.purchase.json, TD-TC-032520.step2.reversal.json<br>TC-032522 → TD-TC-032522.step1.purchase.json, TD-TC-032522.step2.timeout-reversal.json<br>TC-032536 → TD-TC-032536.step1.purchase.json, TD-TC-032536.step2.reversal.json<br>TC-032538 → TD-TC-032538.step1.purchase.json, TD-TC-032538.step2.timeout-reversal.json<br>TC-032552 → TD-TC-032552.step1.purchase.json, TD-TC-032552.step2.reversal.json<br>TC-032554 → TD-TC-032554.step1.purchase.json, TD-TC-032554.step2.timeout-reversal.json<br>TC-032568 → TD-TC-032568.step1.purchase.json, TD-TC-032568.step2.reversal.json<br>TC-032570 → TD-TC-032570.step1.purchase.json, TD-TC-032570.step2.timeout-reversal.json<br>TC-032584 → TD-TC-032584.step1.purchase.json, TD-TC-032584.step2.reversal.json<br>TC-032586 → TD-TC-032586.step1.purchase.json, TD-TC-032586.step2.timeout-reversal.json<br>TC-032600 → TD-TC-032600.step1.purchase.json, TD-TC-032600.step2.reversal.json<br>TC-032602 → TD-TC-032602.step1.purchase.json, TD-TC-032602.step2.timeout-reversal.json<br>TC-032627 → TD-TC-032627.step1.auth-only.json, TD-TC-032627.step2.cancellation.json<br>TC-032629 → TD-TC-032629.step1.auth-only.json, TD-TC-032629.step2.completion.json<br>TC-032666 → TD-TC-032666.step1.auth-only.json, TD-TC-032666.step2.cancellation.json<br>TC-032668 → TD-TC-032668.step1.auth-only.json, TD-TC-032668.step2.completion.json<br>TC-032705 → TD-TC-032705.step1.auth-only.json, TD-TC-032705.step2.cancellation.json<br>TC-032707 → TD-TC-032707.step1.auth-only.json, TD-TC-032707.step2.completion.json<br>TC-032743 → TD-TC-032743.step1.auth-only.json, TD-TC-032743.step2.cancellation.json<br>TC-032745 → TD-TC-032745.step1.auth-only.json, TD-TC-032745.step2.completion.json<br>TC-032776 → TD-TC-032776.step1.auth-only.json, TD-TC-032776.step2.cancellation.json<br>TC-032778 → TD-TC-032778.step1.auth-only.json, TD-TC-032778.step2.completion.json<br>TC-032809 → TD-TC-032809.step1.auth-only.json, TD-TC-032809.step2.cancellation.json<br>TC-032811 → TD-TC-032811.step1.auth-only.json, TD-TC-032811.step2.completion.json<br>TC-032842 → TD-TC-032842.step1.auth-only.json, TD-TC-032842.step2.cancellation.json<br>TC-032844 → TD-TC-032844.step1.auth-only.json, TD-TC-032844.step2.completion.json<br>TC-032875 → TD-TC-032875.step1.auth-only.json, TD-TC-032875.step2.cancellation.json<br>TC-032877 → TD-TC-032877.step1.auth-only.json, TD-TC-032877.step2.completion.json<br>TC-033109 → TD-TC-033109.json<br>TC-033115 → TD-TC-033115.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032485** (BR52_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-032485.step1.purchase.json`, `TD-TC-032485.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-032485.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-032729`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-032729.json and spec p.126 (10.7.3): the SVC supported list (Purchase/Capture, Purchase Reversal, Authorization Only, ... Cancellation) does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator: premise not in ATL105<br><br>**Recorded review:** `a81320eb`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-032729** (BR52_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-032729.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C078 (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on PayPoint Stored Value card type 078, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-032729.json and spec p.126 (10.7.3): the SVC supported list (Purchase/Capture, Purchase Reversal, Authorization Only, ... Cancellation) does not include Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: premise not in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-033108`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-033108.json: the negative test (N-C1, violated Terminal Identifier) deliberately omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br><br>**Conclusion:** n/a - test objective is Terminal Identifier omission<br><br>**Recorded review:** `c7594a1e`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_stored_value/PayPoint_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033108** (BR52_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-033108.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-033108.json: the negative test (N-C1, violated Terminal Identifier) deliberately omits the Terminal Identifier, so there is no 'different terminal' (precedent C-07)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** n/a - test objective is Terminal Identifier omission

</td>
</tr>
</tbody>
</table>
