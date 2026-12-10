# Run Set 30-11-2026: Defect Sheet (Everywhere Gift Card Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-8b395fc765`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `everywhere_gift_card_stored_value:main:20261130-222243-581e97` (status `finalized`)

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

**Main:** [Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

14-27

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

28-30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

28-30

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

Generated from the finalized batch(es) `everywhere_gift_card_stored_value@20261130-222243-581e97`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-022424 → TD-TC-022424.step1.purchase.json, TD-TC-022424.step2.reversal.json<br>TC-022425 → TD-TC-022425.step1.purchase.json, TD-TC-022425.step2.reversal.json<br>TC-022426 → TD-TC-022426.step1.purchase.json, TD-TC-022426.step2.timeout-reversal.json<br>TC-022427 → TD-TC-022427.step1.purchase.json, TD-TC-022427.step2.timeout-reversal.json<br>TC-022429 → TD-TC-022429.step1.purchase.json, TD-TC-022429.step2.reversal.json<br>TC-022430 → TD-TC-022430.step1.purchase.json, TD-TC-022430.step2.timeout-reversal.json<br>TC-022431 → TD-TC-022431.step1.purchase.json, TD-TC-022431.step2.timeout-reversal.json, TD-TC-022431.step3.timeout-reversal.json<br>TC-022432 → TD-TC-022432.step1.purchase.json, TD-TC-022432.step2.timeout-reversal.json<br>TC-022433 → TD-TC-022433.step1.purchase.json, TD-TC-022433.step2.timeout-reversal.json<br>TC-022434 → TD-TC-022434.step1.purchase.json, TD-TC-022434.step2.timeout-reversal.json<br>TC-022435 → TD-TC-022435.step1.purchase.json, TD-TC-022435.step2.timeout-reversal.json, TD-TC-022435.step3.timeout-reversal.json, TD-TC-022435.step4.timeout-reversal.json<br>TC-022436 → TD-TC-022436.step1.purchase.json, TD-TC-022436.step2.reversal.json, TD-TC-022436.step3.totals.json<br>TC-022440 → TD-TC-022440.step1.purchase.json, TD-TC-022440.step2.reversal.json<br>TC-022441 → TD-TC-022441.step1.purchase.json, TD-TC-022441.step2.reversal.json<br>TC-022442 → TD-TC-022442.step1.purchase.json, TD-TC-022442.step2.timeout-reversal.json<br>TC-022443 → TD-TC-022443.step1.purchase.json, TD-TC-022443.step2.timeout-reversal.json<br>TC-022445 → TD-TC-022445.step1.purchase.json, TD-TC-022445.step2.reversal.json<br>TC-022446 → TD-TC-022446.step1.purchase.json, TD-TC-022446.step2.timeout-reversal.json<br>TC-022447 → TD-TC-022447.step1.purchase.json, TD-TC-022447.step2.timeout-reversal.json, TD-TC-022447.step3.timeout-reversal.json<br>TC-022448 → TD-TC-022448.step1.purchase.json, TD-TC-022448.step2.timeout-reversal.json<br>TC-022449 → TD-TC-022449.step1.purchase.json, TD-TC-022449.step2.timeout-reversal.json<br>TC-022450 → TD-TC-022450.step1.purchase.json, TD-TC-022450.step2.timeout-reversal.json<br>TC-022451 → TD-TC-022451.step1.purchase.json, TD-TC-022451.step2.timeout-reversal.json, TD-TC-022451.step3.timeout-reversal.json, TD-TC-022451.step4.timeout-reversal.json<br>TC-022452 → TD-TC-022452.step1.purchase.json, TD-TC-022452.step2.reversal.json, TD-TC-022452.step3.totals.json<br>TC-022456 → TD-TC-022456.step1.purchase.json, TD-TC-022456.step2.reversal.json<br>TC-022457 → TD-TC-022457.step1.purchase.json, TD-TC-022457.step2.reversal.json<br>TC-022458 → TD-TC-022458.step1.purchase.json, TD-TC-022458.step2.timeout-reversal.json<br>TC-022459 → TD-TC-022459.step1.purchase.json, TD-TC-022459.step2.timeout-reversal.json<br>TC-022461 → TD-TC-022461.step1.purchase.json, TD-TC-022461.step2.reversal.json<br>TC-022462 → TD-TC-022462.step1.purchase.json, TD-TC-022462.step2.timeout-reversal.json<br>TC-022463 → TD-TC-022463.step1.purchase.json, TD-TC-022463.step2.timeout-reversal.json, TD-TC-022463.step3.timeout-reversal.json<br>TC-022464 → TD-TC-022464.step1.purchase.json, TD-TC-022464.step2.timeout-reversal.json<br>TC-022465 → TD-TC-022465.step1.purchase.json, TD-TC-022465.step2.timeout-reversal.json<br>TC-022466 → TD-TC-022466.step1.purchase.json, TD-TC-022466.step2.timeout-reversal.json<br>TC-022467 → TD-TC-022467.step1.purchase.json, TD-TC-022467.step2.timeout-reversal.json, TD-TC-022467.step3.timeout-reversal.json, TD-TC-022467.step4.timeout-reversal.json<br>TC-022468 → TD-TC-022468.step1.purchase.json, TD-TC-022468.step2.reversal.json, TD-TC-022468.step3.totals.json<br>TC-022648 → TD-TC-022648.step1.auth-only.json, TD-TC-022648.step2.cancellation.json<br>TC-022649 → TD-TC-022649.step1.auth-only.json, TD-TC-022649.step2.cancellation.json<br>TC-022654 → TD-TC-022654.step1.auth-only.json, TD-TC-022654.step2.cancellation.json<br>TC-022656 → TD-TC-022656.step1.auth-only.json, TD-TC-022656.step2.completion.json, TD-TC-022656.step3.reversal.json<br>TC-022657 → TD-TC-022657.step1.auth-only.json, TD-TC-022657.step2.completion.json, TD-TC-022657.step3.timeout-reversal.json<br>TC-022660 → TD-TC-022660.step1.auth-only.json, TD-TC-022660.step2.cancellation.json, TD-TC-022660.step3.cancellation.json<br>TC-022661 → TD-TC-022661.step1.auth-only.json, TD-TC-022661.step2.cancellation.json, TD-TC-022661.step3.totals.json<br>TC-022681 → TD-TC-022681.step1.auth-only.json, TD-TC-022681.step2.cancellation.json<br>TC-022682 → TD-TC-022682.step1.auth-only.json, TD-TC-022682.step2.cancellation.json<br>TC-022687 → TD-TC-022687.step1.auth-only.json, TD-TC-022687.step2.cancellation.json<br>TC-022689 → TD-TC-022689.step1.auth-only.json, TD-TC-022689.step2.completion.json, TD-TC-022689.step3.reversal.json<br>TC-022690 → TD-TC-022690.step1.auth-only.json, TD-TC-022690.step2.completion.json, TD-TC-022690.step3.timeout-reversal.json<br>TC-022693 → TD-TC-022693.step1.auth-only.json, TD-TC-022693.step2.cancellation.json, TD-TC-022693.step3.cancellation.json<br>TC-022694 → TD-TC-022694.step1.auth-only.json, TD-TC-022694.step2.cancellation.json, TD-TC-022694.step3.totals.json<br>TC-022714 → TD-TC-022714.step1.auth-only.json, TD-TC-022714.step2.cancellation.json<br>TC-022715 → TD-TC-022715.step1.auth-only.json, TD-TC-022715.step2.cancellation.json<br>TC-022719 → TD-TC-022719.step1.auth-only.json, TD-TC-022719.step2.cancellation.json<br>TC-022721 → TD-TC-022721.step1.auth-only.json, TD-TC-022721.step2.completion.json, TD-TC-022721.step3.reversal.json<br>TC-022722 → TD-TC-022722.step1.auth-only.json, TD-TC-022722.step2.completion.json, TD-TC-022722.step3.timeout-reversal.json<br>TC-022725 → TD-TC-022725.step1.auth-only.json, TD-TC-022725.step2.cancellation.json, TD-TC-022725.step3.cancellation.json<br>TC-022726 → TD-TC-022726.step1.auth-only.json, TD-TC-022726.step2.cancellation.json, TD-TC-022726.step3.totals.json<br>TC-022944 → TD-TC-022944.step1.purchase.json, TD-TC-022944.step2.reversal.json, TD-TC-022944.step3.reversal.json<br>TC-022946 → TD-TC-022946.step1.purchase.json, TD-TC-022946.step2.reversal.json, TD-TC-022946.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-022424.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2902 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022424** (BR25_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022424.step1.purchase.json`, `TD-TC-022424.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022424.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569300945140396`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`224241`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-022424.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569300945140396`**<br>• **Card Discretionary Block Data** = **`0229`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`MHVZPS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-022424.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0229` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2902 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-022424.step2.reversal.json line 15](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022424.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-022369 → TD-TC-022369.step1.purchase.json, TD-TC-022369.step2.reversal.json, TD-TC-022369.step3.totals.json<br>TC-022370 → TD-TC-022370.step1.purchase.json, TD-TC-022370.step2.totals.json<br>TC-022386 → TD-TC-022386.step1.purchase.json, TD-TC-022386.step2.reversal.json, TD-TC-022386.step3.totals.json<br>TC-022387 → TD-TC-022387.step1.purchase.json, TD-TC-022387.step2.totals.json<br>TC-022404 → TD-TC-022404.step1.purchase.json, TD-TC-022404.step2.reversal.json, TD-TC-022404.step3.totals.json<br>TC-022405 → TD-TC-022405.step1.purchase.json, TD-TC-022405.step2.totals.json<br>TC-022420 → TD-TC-022420.step1.purchase.json, TD-TC-022420.step2.reversal.json, TD-TC-022420.step3.totals.json<br>TC-022421 → TD-TC-022421.step1.purchase.json, TD-TC-022421.step2.totals.json<br>TC-022436 → TD-TC-022436.step1.purchase.json, TD-TC-022436.step2.reversal.json, TD-TC-022436.step3.totals.json<br>TC-022437 → TD-TC-022437.step1.purchase.json, TD-TC-022437.step2.totals.json<br>TC-022452 → TD-TC-022452.step1.purchase.json, TD-TC-022452.step2.reversal.json, TD-TC-022452.step3.totals.json<br>TC-022453 → TD-TC-022453.step1.purchase.json, TD-TC-022453.step2.totals.json<br>TC-022468 → TD-TC-022468.step1.purchase.json, TD-TC-022468.step2.reversal.json, TD-TC-022468.step3.totals.json<br>TC-022469 → TD-TC-022469.step1.purchase.json, TD-TC-022469.step2.totals.json<br>TC-022484 → TD-TC-022484.step1.purchase.json, TD-TC-022484.step2.reversal.json, TD-TC-022484.step3.totals.json<br>TC-022485 → TD-TC-022485.step1.purchase.json, TD-TC-022485.step2.totals.json<br>TC-022515 → TD-TC-022515.step1.auth-only.json, TD-TC-022515.step2.completion.json, TD-TC-022515.step3.totals.json<br>TC-022516 → TD-TC-022516.step1.auth-only.json, TD-TC-022516.step2.totals.json<br>TC-022555 → TD-TC-022555.step1.auth-only.json, TD-TC-022555.step2.completion.json, TD-TC-022555.step3.totals.json<br>TC-022556 → TD-TC-022556.step1.auth-only.json, TD-TC-022556.step2.totals.json<br>TC-022591 → TD-TC-022591.step1.auth-only.json, TD-TC-022591.step2.completion.json, TD-TC-022591.step3.totals.json<br>TC-022592 → TD-TC-022592.step1.auth-only.json, TD-TC-022592.step2.totals.json<br>TC-022629 → TD-TC-022629.step1.auth-only.json, TD-TC-022629.step2.completion.json, TD-TC-022629.step3.totals.json<br>TC-022630 → TD-TC-022630.step1.auth-only.json, TD-TC-022630.step2.totals.json<br>TC-022662 → TD-TC-022662.step1.auth-only.json, TD-TC-022662.step2.completion.json, TD-TC-022662.step3.totals.json<br>TC-022663 → TD-TC-022663.step1.auth-only.json, TD-TC-022663.step2.totals.json<br>TC-022695 → TD-TC-022695.step1.auth-only.json, TD-TC-022695.step2.completion.json, TD-TC-022695.step3.totals.json<br>TC-022696 → TD-TC-022696.step1.auth-only.json, TD-TC-022696.step2.totals.json<br>TC-022727 → TD-TC-022727.step1.auth-only.json, TD-TC-022727.step2.completion.json, TD-TC-022727.step3.totals.json<br>TC-022728 → TD-TC-022728.step1.auth-only.json, TD-TC-022728.step2.totals.json<br>TC-022761 → TD-TC-022761.step1.auth-only.json, TD-TC-022761.step2.completion.json, TD-TC-022761.step3.totals.json<br>TC-022762 → TD-TC-022762.step1.auth-only.json, TD-TC-022762.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no category bucket (net count 0), Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**SEG-RULE-058** (compendium p.39) [AI review]: "its category total is not sent" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022369** (BR25_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-022369.step1.purchase.json`, `TD-TC-022369.step2.reversal.json`, `TD-TC-022369.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022369.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560856907633420`**<br>• **Card Discretionary Block Data** = **`32062014426230406210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022369.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560856907633420`**<br>• **Card Discretionary Block Data** = **`3206`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223691`**<br>• **Approval Number** = **`93HD6S`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-022369.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`9J9GZ9RC`**<br>• **Software Version** = **`D4B45H12`**<br>• **Firmware Version** = **`3AOSTT6A`**<br>• **Sequence Number** = **`223692`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** no category bucket (net count 0), Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-022369.step3.totals.json line 5](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022369.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022991 → TD-TC-022991.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-022991.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5568160438381084' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**ELEM-A-RULE-003** (compendium p.79) [AI review]: "variable, ≤24 bytes" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-003** (compendium p.79): "Non-TransArmor request Account Number (2) → variable, ≤24 bytes. p13-23/24" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022991** (BR25_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-022991.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5568160438381084`** ❌<br>• **Card Discretionary Block Data** = **`32072012806017536510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`229911`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-022991.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5568160438381084' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5568160438381084` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-022991.json line 14](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022991.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-022358 → TD-TC-022358.step1.purchase.json, TD-TC-022358.step2.reversal.json<br>TC-022359 → TD-TC-022359.step1.purchase.json, TD-TC-022359.step2.timeout-reversal.json<br>TC-022360 → TD-TC-022360.step1.purchase.json, TD-TC-022360.step2.timeout-reversal.json<br>TC-022364 → TD-TC-022364.step1.purchase.json, TD-TC-022364.step2.timeout-reversal.json, TD-TC-022364.step3.timeout-reversal.json<br>TC-022365 → TD-TC-022365.step1.purchase.json, TD-TC-022365.step2.timeout-reversal.json<br>TC-022374 → TD-TC-022374.step1.purchase.json, TD-TC-022374.step2.reversal.json<br>TC-022375 → TD-TC-022375.step1.purchase.json, TD-TC-022375.step2.reversal.json<br>TC-022376 → TD-TC-022376.step1.purchase.json, TD-TC-022376.step2.timeout-reversal.json<br>TC-022377 → TD-TC-022377.step1.purchase.json, TD-TC-022377.step2.timeout-reversal.json<br>TC-022381 → TD-TC-022381.step1.purchase.json, TD-TC-022381.step2.timeout-reversal.json, TD-TC-022381.step3.timeout-reversal.json<br>TC-022382 → TD-TC-022382.step1.purchase.json, TD-TC-022382.step2.timeout-reversal.json<br>TC-022392 → TD-TC-022392.step1.purchase.json, TD-TC-022392.step2.reversal.json<br>TC-022393 → TD-TC-022393.step1.purchase.json, TD-TC-022393.step2.reversal.json<br>TC-022394 → TD-TC-022394.step1.purchase.json, TD-TC-022394.step2.timeout-reversal.json<br>TC-022395 → TD-TC-022395.step1.purchase.json, TD-TC-022395.step2.timeout-reversal.json<br>TC-022399 → TD-TC-022399.step1.purchase.json, TD-TC-022399.step2.timeout-reversal.json, TD-TC-022399.step3.timeout-reversal.json<br>TC-022400 → TD-TC-022400.step1.purchase.json, TD-TC-022400.step2.timeout-reversal.json<br>TC-022408 → TD-TC-022408.step1.purchase.json, TD-TC-022408.step2.reversal.json<br>TC-022409 → TD-TC-022409.step1.purchase.json, TD-TC-022409.step2.reversal.json<br>TC-022410 → TD-TC-022410.step1.purchase.json, TD-TC-022410.step2.timeout-reversal.json<br>TC-022411 → TD-TC-022411.step1.purchase.json, TD-TC-022411.step2.timeout-reversal.json<br>TC-022415 → TD-TC-022415.step1.purchase.json, TD-TC-022415.step2.timeout-reversal.json, TD-TC-022415.step3.timeout-reversal.json<br>TC-022416 → TD-TC-022416.step1.purchase.json, TD-TC-022416.step2.timeout-reversal.json<br>TC-022424 → TD-TC-022424.step1.purchase.json, TD-TC-022424.step2.reversal.json<br>TC-022425 → TD-TC-022425.step1.purchase.json, TD-TC-022425.step2.reversal.json<br>TC-022426 → TD-TC-022426.step1.purchase.json, TD-TC-022426.step2.timeout-reversal.json<br>TC-022427 → TD-TC-022427.step1.purchase.json, TD-TC-022427.step2.timeout-reversal.json<br>TC-022431 → TD-TC-022431.step1.purchase.json, TD-TC-022431.step2.timeout-reversal.json, TD-TC-022431.step3.timeout-reversal.json<br>TC-022432 → TD-TC-022432.step1.purchase.json, TD-TC-022432.step2.timeout-reversal.json<br>TC-022440 → TD-TC-022440.step1.purchase.json, TD-TC-022440.step2.reversal.json<br>TC-022441 → TD-TC-022441.step1.purchase.json, TD-TC-022441.step2.reversal.json<br>TC-022442 → TD-TC-022442.step1.purchase.json, TD-TC-022442.step2.timeout-reversal.json<br>TC-022443 → TD-TC-022443.step1.purchase.json, TD-TC-022443.step2.timeout-reversal.json<br>TC-022447 → TD-TC-022447.step1.purchase.json, TD-TC-022447.step2.timeout-reversal.json, TD-TC-022447.step3.timeout-reversal.json<br>TC-022448 → TD-TC-022448.step1.purchase.json, TD-TC-022448.step2.timeout-reversal.json<br>TC-022456 → TD-TC-022456.step1.purchase.json, TD-TC-022456.step2.reversal.json<br>TC-022457 → TD-TC-022457.step1.purchase.json, TD-TC-022457.step2.reversal.json<br>TC-022458 → TD-TC-022458.step1.purchase.json, TD-TC-022458.step2.timeout-reversal.json<br>TC-022459 → TD-TC-022459.step1.purchase.json, TD-TC-022459.step2.timeout-reversal.json<br>TC-022463 → TD-TC-022463.step1.purchase.json, TD-TC-022463.step2.timeout-reversal.json, TD-TC-022463.step3.timeout-reversal.json<br>TC-022464 → TD-TC-022464.step1.purchase.json, TD-TC-022464.step2.timeout-reversal.json<br>TC-022472 → TD-TC-022472.step1.purchase.json, TD-TC-022472.step2.reversal.json<br>TC-022473 → TD-TC-022473.step1.purchase.json, TD-TC-022473.step2.reversal.json<br>TC-022474 → TD-TC-022474.step1.purchase.json, TD-TC-022474.step2.timeout-reversal.json<br>TC-022475 → TD-TC-022475.step1.purchase.json, TD-TC-022475.step2.timeout-reversal.json<br>TC-022479 → TD-TC-022479.step1.purchase.json, TD-TC-022479.step2.timeout-reversal.json, TD-TC-022479.step3.timeout-reversal.json<br>TC-022480 → TD-TC-022480.step1.purchase.json, TD-TC-022480.step2.timeout-reversal.json<br>TC-022499 → TD-TC-022499.step1.auth-only.json, TD-TC-022499.step2.cancellation.json<br>TC-022500 → TD-TC-022500.step1.auth-only.json, TD-TC-022500.step2.cancellation.json<br>TC-022501 → TD-TC-022501.step1.auth-only.json, TD-TC-022501.step2.completion.json<br>TC-022502 → TD-TC-022502.step1.auth-only.json, TD-TC-022502.step2.completion.json<br>TC-022513 → TD-TC-022513.step1.auth-only.json, TD-TC-022513.step2.cancellation.json, TD-TC-022513.step3.cancellation.json<br>TC-022521 → TD-TC-022521.step1.auth-only.json, TD-TC-022521.step2.completion.json<br>TC-022538 → TD-TC-022538.step1.auth-only.json, TD-TC-022538.step2.cancellation.json<br>TC-022539 → TD-TC-022539.step1.auth-only.json, TD-TC-022539.step2.cancellation.json<br>TC-022540 → TD-TC-022540.step1.auth-only.json, TD-TC-022540.step2.completion.json<br>TC-022541 → TD-TC-022541.step1.auth-only.json, TD-TC-022541.step2.completion.json<br>TC-022553 → TD-TC-022553.step1.auth-only.json, TD-TC-022553.step2.cancellation.json, TD-TC-022553.step3.cancellation.json<br>TC-022559 → TD-TC-022559.step1.auth-only.json, TD-TC-022559.step2.completion.json<br>TC-022577 → TD-TC-022577.step1.auth-only.json, TD-TC-022577.step2.cancellation.json<br>TC-022578 → TD-TC-022578.step1.auth-only.json, TD-TC-022578.step2.cancellation.json<br>TC-022579 → TD-TC-022579.step1.auth-only.json, TD-TC-022579.step2.completion.json<br>TC-022580 → TD-TC-022580.step1.auth-only.json, TD-TC-022580.step2.completion.json<br>TC-022589 → TD-TC-022589.step1.auth-only.json, TD-TC-022589.step2.cancellation.json, TD-TC-022589.step3.cancellation.json<br>TC-022594 → TD-TC-022594.step1.auth-only.json, TD-TC-022594.step2.completion.json<br>TC-022601 → TD-TC-022601.json<br>TC-022602 → TD-TC-022602.json<br>TC-022615 → TD-TC-022615.step1.auth-only.json, TD-TC-022615.step2.cancellation.json<br>TC-022616 → TD-TC-022616.step1.auth-only.json, TD-TC-022616.step2.cancellation.json<br>TC-022617 → TD-TC-022617.step1.auth-only.json, TD-TC-022617.step2.completion.json<br>TC-022618 → TD-TC-022618.step1.auth-only.json, TD-TC-022618.step2.completion.json<br>TC-022627 → TD-TC-022627.step1.auth-only.json, TD-TC-022627.step2.cancellation.json, TD-TC-022627.step3.cancellation.json<br>TC-022632 → TD-TC-022632.step1.auth-only.json, TD-TC-022632.step2.completion.json<br>TC-022648 → TD-TC-022648.step1.auth-only.json, TD-TC-022648.step2.cancellation.json<br>TC-022649 → TD-TC-022649.step1.auth-only.json, TD-TC-022649.step2.cancellation.json<br>TC-022650 → TD-TC-022650.step1.auth-only.json, TD-TC-022650.step2.completion.json<br>TC-022651 → TD-TC-022651.step1.auth-only.json, TD-TC-022651.step2.completion.json<br>TC-022660 → TD-TC-022660.step1.auth-only.json, TD-TC-022660.step2.cancellation.json, TD-TC-022660.step3.cancellation.json<br>TC-022665 → TD-TC-022665.step1.auth-only.json, TD-TC-022665.step2.completion.json<br>TC-022681 → TD-TC-022681.step1.auth-only.json, TD-TC-022681.step2.cancellation.json<br>TC-022682 → TD-TC-022682.step1.auth-only.json, TD-TC-022682.step2.cancellation.json<br>TC-022683 → TD-TC-022683.step1.auth-only.json, TD-TC-022683.step2.completion.json<br>TC-022684 → TD-TC-022684.step1.auth-only.json, TD-TC-022684.step2.completion.json<br>TC-022693 → TD-TC-022693.step1.auth-only.json, TD-TC-022693.step2.cancellation.json, TD-TC-022693.step3.cancellation.json<br>TC-022698 → TD-TC-022698.step1.auth-only.json, TD-TC-022698.step2.completion.json<br>TC-022714 → TD-TC-022714.step1.auth-only.json, TD-TC-022714.step2.cancellation.json<br>TC-022715 → TD-TC-022715.step1.auth-only.json, TD-TC-022715.step2.cancellation.json<br>TC-022716 → TD-TC-022716.step1.auth-only.json, TD-TC-022716.step2.completion.json<br>TC-022717 → TD-TC-022717.step1.auth-only.json, TD-TC-022717.step2.completion.json<br>TC-022725 → TD-TC-022725.step1.auth-only.json, TD-TC-022725.step2.cancellation.json, TD-TC-022725.step3.cancellation.json<br>TC-022729 → TD-TC-022729.step1.auth-only.json, TD-TC-022729.step2.completion.json<br>TC-022747 → TD-TC-022747.step1.auth-only.json, TD-TC-022747.step2.cancellation.json<br>TC-022748 → TD-TC-022748.step1.auth-only.json, TD-TC-022748.step2.cancellation.json<br>TC-022749 → TD-TC-022749.step1.auth-only.json, TD-TC-022749.step2.completion.json<br>TC-022750 → TD-TC-022750.step1.auth-only.json, TD-TC-022750.step2.completion.json<br>TC-022759 → TD-TC-022759.step1.auth-only.json, TD-TC-022759.step2.cancellation.json, TD-TC-022759.step3.cancellation.json<br>TC-022764 → TD-TC-022764.step1.auth-only.json, TD-TC-022764.step2.completion.json<br>TC-022824 → TD-TC-022824.json<br>TC-022825 → TD-TC-022825.json<br>TC-022844 → TD-TC-022844.json<br>TC-022845 → TD-TC-022845.json<br>TC-022864 → TD-TC-022864.json<br>TC-022865 → TD-TC-022865.json<br>TC-022884 → TD-TC-022884.json<br>TC-022885 → TD-TC-022885.json<br>TC-022904 → TD-TC-022904.json<br>TC-022905 → TD-TC-022905.json<br>TC-022936 → TD-TC-022936.step1.purchase.json, TD-TC-022936.step2.reversal.json, TD-TC-022936.step3.reversal.json<br>TC-022938 → TD-TC-022938.step1.purchase.json, TD-TC-022938.step2.reversal.json, TD-TC-022938.step3.reversal.json<br>TC-022940 → TD-TC-022940.step1.purchase.json, TD-TC-022940.step2.reversal.json, TD-TC-022940.step3.reversal.json<br>TC-022942 → TD-TC-022942.step1.purchase.json, TD-TC-022942.step2.reversal.json, TD-TC-022942.step3.reversal.json<br>TC-022944 → TD-TC-022944.step1.purchase.json, TD-TC-022944.step2.reversal.json, TD-TC-022944.step3.reversal.json<br>TC-022946 → TD-TC-022946.step1.purchase.json, TD-TC-022946.step2.reversal.json, TD-TC-022946.step3.reversal.json<br>TC-022948 → TD-TC-022948.step1.purchase.json, TD-TC-022948.step2.reversal.json, TD-TC-022948.step3.reversal.json<br>TC-022979 → TD-TC-022979.json<br>TC-022980 → TD-TC-022980.json<br>TC-022981 → TD-TC-022981.json<br>TC-022982 → TD-TC-022982.json<br>TC-022983 → TD-TC-022983.json<br>TC-022984 → TD-TC-022984.json<br>TC-022986 → TD-TC-022986.json<br>TC-022987 → TD-TC-022987.json<br>TC-022989 → TD-TC-022989.json<br>TC-022990 → TD-TC-022990.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-022357.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022358** (BR25_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-022358.step1.purchase.json`, `TD-TC-022358.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022358.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5560987950637040`**<br>• **Card Discretionary Block Data** = **`31082018509721755210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022358.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560987950637040`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223581`**<br>• **Approval Number** = **`I5F68Y`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-022358.step1.purchase.json line 10](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022358.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-022456 → TD-TC-022456.step1.purchase.json, TD-TC-022456.step2.reversal.json<br>TC-022457 → TD-TC-022457.step1.purchase.json, TD-TC-022457.step2.reversal.json<br>TC-022458 → TD-TC-022458.step1.purchase.json, TD-TC-022458.step2.timeout-reversal.json<br>TC-022459 → TD-TC-022459.step1.purchase.json, TD-TC-022459.step2.timeout-reversal.json<br>TC-022463 → TD-TC-022463.step1.purchase.json, TD-TC-022463.step2.timeout-reversal.json, TD-TC-022463.step3.timeout-reversal.json<br>TC-022464 → TD-TC-022464.step1.purchase.json, TD-TC-022464.step2.timeout-reversal.json<br>TC-022714 → TD-TC-022714.step1.auth-only.json, TD-TC-022714.step2.cancellation.json<br>TC-022715 → TD-TC-022715.step1.auth-only.json, TD-TC-022715.step2.cancellation.json<br>TC-022716 → TD-TC-022716.step1.auth-only.json, TD-TC-022716.step2.completion.json<br>TC-022717 → TD-TC-022717.step1.auth-only.json, TD-TC-022717.step2.completion.json<br>TC-022725 → TD-TC-022725.step1.auth-only.json, TD-TC-022725.step2.cancellation.json, TD-TC-022725.step3.cancellation.json<br>TC-022729 → TD-TC-022729.step1.auth-only.json, TD-TC-022729.step2.completion.json<br>TC-022981 → TD-TC-022981.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022456** (BR25_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022456.step1.purchase.json`, `TD-TC-022456.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022456.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5568914916634053`**<br>• **Card Discretionary Block Data** = **`0530`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`224561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-022456.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5568914916634053`**<br>• **Card Discretionary Block Data** = **`0530`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`PV3ZL8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-022456.step1.purchase.json line 27](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022456.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022981 → TD-TC-022981.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022981** (BR25_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-022981.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5568746584392956`**<br>• **Card Discretionary Block Data** = **`1128`**<br>• **Sequence Number** = **`229811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-022981.json line 27](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022981.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022990 → TD-TC-022990.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022990** (BR25_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-022990.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`229901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-022990.json line 15](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022990.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-022361 → TD-TC-022361.json<br>TC-022362 → TD-TC-022362.step1.purchase.json, TD-TC-022362.step2.reversal.json<br>TC-022363 → TD-TC-022363.step1.purchase.json, TD-TC-022363.step2.timeout-reversal.json<br>TC-022366 → TD-TC-022366.step1.purchase.json, TD-TC-022366.step2.timeout-reversal.json<br>TC-022367 → TD-TC-022367.step1.purchase.json, TD-TC-022367.step2.timeout-reversal.json<br>TC-022368 → TD-TC-022368.step1.purchase.json, TD-TC-022368.step2.timeout-reversal.json, TD-TC-022368.step3.timeout-reversal.json, TD-TC-022368.step4.timeout-reversal.json<br>TC-022369 → TD-TC-022369.step1.purchase.json, TD-TC-022369.step2.reversal.json, TD-TC-022369.step3.totals.json<br>TC-022370 → TD-TC-022370.step1.purchase.json, TD-TC-022370.step2.totals.json<br>TC-022371 → TD-TC-022371.json<br>TC-022373 → TD-TC-022373.json<br>TC-022378 → TD-TC-022378.json<br>TC-022379 → TD-TC-022379.step1.purchase.json, TD-TC-022379.step2.reversal.json<br>TC-022380 → TD-TC-022380.step1.purchase.json, TD-TC-022380.step2.timeout-reversal.json<br>TC-022383 → TD-TC-022383.step1.purchase.json, TD-TC-022383.step2.timeout-reversal.json<br>TC-022384 → TD-TC-022384.step1.purchase.json, TD-TC-022384.step2.timeout-reversal.json<br>TC-022385 → TD-TC-022385.step1.purchase.json, TD-TC-022385.step2.timeout-reversal.json, TD-TC-022385.step3.timeout-reversal.json, TD-TC-022385.step4.timeout-reversal.json<br>TC-022386 → TD-TC-022386.step1.purchase.json, TD-TC-022386.step2.reversal.json, TD-TC-022386.step3.totals.json<br>TC-022387 → TD-TC-022387.step1.purchase.json, TD-TC-022387.step2.totals.json<br>TC-022388 → TD-TC-022388.json<br>TC-022390 → TD-TC-022390.step1.purchase.json, TD-TC-022390.step2.reversal.json<br>TC-022391 → TD-TC-022391.json<br>TC-022396 → TD-TC-022396.json<br>TC-022397 → TD-TC-022397.step1.purchase.json, TD-TC-022397.step2.reversal.json<br>TC-022398 → TD-TC-022398.step1.purchase.json, TD-TC-022398.step2.timeout-reversal.json<br>TC-022401 → TD-TC-022401.step1.purchase.json, TD-TC-022401.step2.timeout-reversal.json<br>TC-022402 → TD-TC-022402.step1.purchase.json, TD-TC-022402.step2.timeout-reversal.json<br>TC-022403 → TD-TC-022403.step1.purchase.json, TD-TC-022403.step2.timeout-reversal.json, TD-TC-022403.step3.timeout-reversal.json, TD-TC-022403.step4.timeout-reversal.json<br>TC-022404 → TD-TC-022404.step1.purchase.json, TD-TC-022404.step2.reversal.json, TD-TC-022404.step3.totals.json<br>TC-022405 → TD-TC-022405.step1.purchase.json, TD-TC-022405.step2.totals.json<br>TC-022407 → TD-TC-022407.json<br>TC-022412 → TD-TC-022412.json<br>TC-022413 → TD-TC-022413.step1.purchase.json, TD-TC-022413.step2.reversal.json<br>TC-022414 → TD-TC-022414.step1.purchase.json, TD-TC-022414.step2.timeout-reversal.json<br>TC-022417 → TD-TC-022417.step1.purchase.json, TD-TC-022417.step2.timeout-reversal.json<br>TC-022418 → TD-TC-022418.step1.purchase.json, TD-TC-022418.step2.timeout-reversal.json<br>TC-022419 → TD-TC-022419.step1.purchase.json, TD-TC-022419.step2.timeout-reversal.json, TD-TC-022419.step3.timeout-reversal.json, TD-TC-022419.step4.timeout-reversal.json<br>TC-022420 → TD-TC-022420.step1.purchase.json, TD-TC-022420.step2.reversal.json, TD-TC-022420.step3.totals.json<br>TC-022421 → TD-TC-022421.step1.purchase.json, TD-TC-022421.step2.totals.json<br>TC-022423 → TD-TC-022423.json<br>TC-022428 → TD-TC-022428.json<br>TC-022429 → TD-TC-022429.step1.purchase.json, TD-TC-022429.step2.reversal.json<br>TC-022430 → TD-TC-022430.step1.purchase.json, TD-TC-022430.step2.timeout-reversal.json<br>TC-022433 → TD-TC-022433.step1.purchase.json, TD-TC-022433.step2.timeout-reversal.json<br>TC-022434 → TD-TC-022434.step1.purchase.json, TD-TC-022434.step2.timeout-reversal.json<br>TC-022435 → TD-TC-022435.step1.purchase.json, TD-TC-022435.step2.timeout-reversal.json, TD-TC-022435.step3.timeout-reversal.json, TD-TC-022435.step4.timeout-reversal.json<br>TC-022436 → TD-TC-022436.step1.purchase.json, TD-TC-022436.step2.reversal.json, TD-TC-022436.step3.totals.json<br>TC-022437 → TD-TC-022437.step1.purchase.json, TD-TC-022437.step2.totals.json<br>TC-022439 → TD-TC-022439.json<br>TC-022444 → TD-TC-022444.json<br>TC-022445 → TD-TC-022445.step1.purchase.json, TD-TC-022445.step2.reversal.json<br>TC-022446 → TD-TC-022446.step1.purchase.json, TD-TC-022446.step2.timeout-reversal.json<br>TC-022449 → TD-TC-022449.step1.purchase.json, TD-TC-022449.step2.timeout-reversal.json<br>TC-022450 → TD-TC-022450.step1.purchase.json, TD-TC-022450.step2.timeout-reversal.json<br>TC-022451 → TD-TC-022451.step1.purchase.json, TD-TC-022451.step2.timeout-reversal.json, TD-TC-022451.step3.timeout-reversal.json, TD-TC-022451.step4.timeout-reversal.json<br>TC-022452 → TD-TC-022452.step1.purchase.json, TD-TC-022452.step2.reversal.json, TD-TC-022452.step3.totals.json<br>TC-022453 → TD-TC-022453.step1.purchase.json, TD-TC-022453.step2.totals.json<br>TC-022455 → TD-TC-022455.json<br>TC-022460 → TD-TC-022460.json<br>TC-022461 → TD-TC-022461.step1.purchase.json, TD-TC-022461.step2.reversal.json<br>TC-022462 → TD-TC-022462.step1.purchase.json, TD-TC-022462.step2.timeout-reversal.json<br>TC-022465 → TD-TC-022465.step1.purchase.json, TD-TC-022465.step2.timeout-reversal.json<br>TC-022466 → TD-TC-022466.step1.purchase.json, TD-TC-022466.step2.timeout-reversal.json<br>TC-022467 → TD-TC-022467.step1.purchase.json, TD-TC-022467.step2.timeout-reversal.json, TD-TC-022467.step3.timeout-reversal.json, TD-TC-022467.step4.timeout-reversal.json<br>TC-022468 → TD-TC-022468.step1.purchase.json, TD-TC-022468.step2.reversal.json, TD-TC-022468.step3.totals.json<br>TC-022469 → TD-TC-022469.step1.purchase.json, TD-TC-022469.step2.totals.json<br>TC-022471 → TD-TC-022471.json<br>TC-022476 → TD-TC-022476.json<br>TC-022477 → TD-TC-022477.step1.purchase.json, TD-TC-022477.step2.reversal.json<br>TC-022478 → TD-TC-022478.step1.purchase.json, TD-TC-022478.step2.timeout-reversal.json<br>TC-022481 → TD-TC-022481.step1.purchase.json, TD-TC-022481.step2.timeout-reversal.json<br>TC-022482 → TD-TC-022482.step1.purchase.json, TD-TC-022482.step2.timeout-reversal.json<br>TC-022483 → TD-TC-022483.step1.purchase.json, TD-TC-022483.step2.timeout-reversal.json, TD-TC-022483.step3.timeout-reversal.json, TD-TC-022483.step4.timeout-reversal.json<br>TC-022484 → TD-TC-022484.step1.purchase.json, TD-TC-022484.step2.reversal.json, TD-TC-022484.step3.totals.json<br>TC-022485 → TD-TC-022485.step1.purchase.json, TD-TC-022485.step2.totals.json<br>TC-022487 → TD-TC-022487.json<br>TC-022488 → TD-TC-022488.json<br>TC-022489 → TD-TC-022489.json<br>TC-022490 → TD-TC-022490.json<br>TC-022491 → TD-TC-022491.json<br>TC-022492 → TD-TC-022492.json<br>TC-022493 → TD-TC-022493.json<br>TC-022494 → TD-TC-022494.json<br>TC-022495 → TD-TC-022495.json<br>TC-022496 → TD-TC-022496.json<br>TC-022497 → TD-TC-022497.json<br>TC-022498 → TD-TC-022498.json<br>TC-022503 → TD-TC-022503.json<br>TC-022504 → TD-TC-022504.json<br>TC-022505 → TD-TC-022505.step1.auth-only.json, TD-TC-022505.step2.cancellation.json<br>TC-022506 → TD-TC-022506.step1.auth-only.json, TD-TC-022506.step2.completion.json<br>TC-022507 → TD-TC-022507.step1.auth-only.json, TD-TC-022507.step2.completion.json, TD-TC-022507.step3.reversal.json<br>TC-022508 → TD-TC-022508.step1.auth-only.json, TD-TC-022508.step2.completion.json, TD-TC-022508.step3.timeout-reversal.json<br>TC-022509 → TD-TC-022509.step1.auth-only.json, TD-TC-022509.step2.completion.json<br>TC-022510 → TD-TC-022510.step1.auth-only.json, TD-TC-022510.step2.completion.json<br>TC-022511 → TD-TC-022511.step1.auth-only.json, TD-TC-022511.step2.completion.json<br>TC-022512 → TD-TC-022512.step1.auth-only.json, TD-TC-022512.step2.completion.json<br>TC-022514 → TD-TC-022514.step1.auth-only.json, TD-TC-022514.step2.cancellation.json, TD-TC-022514.step3.totals.json<br>TC-022515 → TD-TC-022515.step1.auth-only.json, TD-TC-022515.step2.completion.json, TD-TC-022515.step3.totals.json<br>TC-022516 → TD-TC-022516.step1.auth-only.json, TD-TC-022516.step2.totals.json<br>TC-022517 → TD-TC-022517.json<br>TC-022518 → TD-TC-022518.json<br>TC-022519 → TD-TC-022519.json<br>TC-022520 → TD-TC-022520.json<br>TC-022522 → TD-TC-022522.json<br>TC-022523 → TD-TC-022523.json<br>TC-022525 → TD-TC-022525.json<br>TC-022526 → TD-TC-022526.json<br>TC-022527 → TD-TC-022527.json<br>TC-022528 → TD-TC-022528.json<br>TC-022529 → TD-TC-022529.json<br>TC-022530 → TD-TC-022530.json<br>TC-022531 → TD-TC-022531.json<br>TC-022532 → TD-TC-022532.json<br>TC-022533 → TD-TC-022533.json<br>TC-022534 → TD-TC-022534.json<br>TC-022535 → TD-TC-022535.json<br>TC-022536 → TD-TC-022536.json<br>TC-022537 → TD-TC-022537.json<br>TC-022542 → TD-TC-022542.json<br>TC-022543 → TD-TC-022543.json<br>TC-022544 → TD-TC-022544.json<br>TC-022545 → TD-TC-022545.step1.auth-only.json, TD-TC-022545.step2.cancellation.json<br>TC-022546 → TD-TC-022546.step1.auth-only.json, TD-TC-022546.step2.completion.json<br>TC-022547 → TD-TC-022547.step1.auth-only.json, TD-TC-022547.step2.completion.json, TD-TC-022547.step3.reversal.json<br>TC-022548 → TD-TC-022548.step1.auth-only.json, TD-TC-022548.step2.completion.json, TD-TC-022548.step3.timeout-reversal.json<br>TC-022549 → TD-TC-022549.step1.auth-only.json, TD-TC-022549.step2.completion.json<br>TC-022550 → TD-TC-022550.step1.auth-only.json, TD-TC-022550.step2.completion.json<br>TC-022551 → TD-TC-022551.step1.auth-only.json, TD-TC-022551.step2.completion.json<br>TC-022552 → TD-TC-022552.step1.auth-only.json, TD-TC-022552.step2.completion.json<br>TC-022554 → TD-TC-022554.step1.auth-only.json, TD-TC-022554.step2.cancellation.json, TD-TC-022554.step3.totals.json<br>TC-022555 → TD-TC-022555.step1.auth-only.json, TD-TC-022555.step2.completion.json, TD-TC-022555.step3.totals.json<br>TC-022556 → TD-TC-022556.step1.auth-only.json, TD-TC-022556.step2.totals.json<br>TC-022557 → TD-TC-022557.json<br>TC-022558 → TD-TC-022558.json<br>TC-022560 → TD-TC-022560.json<br>TC-022561 → TD-TC-022561.json<br>TC-022563 → TD-TC-022563.json<br>TC-022564 → TD-TC-022564.step1.auth-only.json, TD-TC-022564.step2.cancellation.json<br>TC-022565 → TD-TC-022565.step1.auth-only.json, TD-TC-022565.step2.completion.json<br>TC-022566 → TD-TC-022566.json<br>TC-022568 → TD-TC-022568.json<br>TC-022569 → TD-TC-022569.json<br>TC-022570 → TD-TC-022570.json<br>TC-022571 → TD-TC-022571.json<br>TC-022573 → TD-TC-022573.json<br>TC-022574 → TD-TC-022574.json<br>TC-022575 → TD-TC-022575.json<br>TC-022576 → TD-TC-022576.json<br>TC-022581 → TD-TC-022581.json<br>TC-022583 → TD-TC-022583.step1.auth-only.json, TD-TC-022583.step2.cancellation.json<br>TC-022584 → TD-TC-022584.step1.auth-only.json, TD-TC-022584.step2.completion.json<br>TC-022585 → TD-TC-022585.step1.auth-only.json, TD-TC-022585.step2.completion.json, TD-TC-022585.step3.reversal.json<br>TC-022586 → TD-TC-022586.step1.auth-only.json, TD-TC-022586.step2.completion.json, TD-TC-022586.step3.timeout-reversal.json<br>TC-022587 → TD-TC-022587.step1.auth-only.json, TD-TC-022587.step2.completion.json<br>TC-022588 → TD-TC-022588.step1.auth-only.json, TD-TC-022588.step2.completion.json<br>TC-022590 → TD-TC-022590.step1.auth-only.json, TD-TC-022590.step2.cancellation.json, TD-TC-022590.step3.totals.json<br>TC-022591 → TD-TC-022591.step1.auth-only.json, TD-TC-022591.step2.completion.json, TD-TC-022591.step3.totals.json<br>TC-022592 → TD-TC-022592.step1.auth-only.json, TD-TC-022592.step2.totals.json<br>TC-022593 → TD-TC-022593.json<br>TC-022595 → TD-TC-022595.json<br>TC-022596 → TD-TC-022596.json<br>TC-022599 → TD-TC-022599.json<br>TC-022600 → TD-TC-022600.json<br>TC-022603 → TD-TC-022603.json<br>TC-022604 → TD-TC-022604.json<br>TC-022606 → TD-TC-022606.json<br>TC-022607 → TD-TC-022607.json<br>TC-022608 → TD-TC-022608.json<br>TC-022609 → TD-TC-022609.json<br>TC-022611 → TD-TC-022611.json<br>TC-022612 → TD-TC-022612.json<br>TC-022613 → TD-TC-022613.json<br>TC-022614 → TD-TC-022614.json<br>TC-022619 → TD-TC-022619.json<br>TC-022621 → TD-TC-022621.step1.auth-only.json, TD-TC-022621.step2.cancellation.json<br>TC-022622 → TD-TC-022622.step1.auth-only.json, TD-TC-022622.step2.completion.json<br>TC-022623 → TD-TC-022623.step1.auth-only.json, TD-TC-022623.step2.completion.json, TD-TC-022623.step3.reversal.json<br>TC-022624 → TD-TC-022624.step1.auth-only.json, TD-TC-022624.step2.completion.json, TD-TC-022624.step3.timeout-reversal.json<br>TC-022625 → TD-TC-022625.step1.auth-only.json, TD-TC-022625.step2.completion.json<br>TC-022626 → TD-TC-022626.step1.auth-only.json, TD-TC-022626.step2.completion.json<br>TC-022628 → TD-TC-022628.step1.auth-only.json, TD-TC-022628.step2.cancellation.json, TD-TC-022628.step3.totals.json<br>TC-022629 → TD-TC-022629.step1.auth-only.json, TD-TC-022629.step2.completion.json, TD-TC-022629.step3.totals.json<br>TC-022630 → TD-TC-022630.step1.auth-only.json, TD-TC-022630.step2.totals.json<br>TC-022631 → TD-TC-022631.json<br>TC-022633 → TD-TC-022633.json<br>TC-022634 → TD-TC-022634.json<br>TC-022637 → TD-TC-022637.json<br>TC-022639 → TD-TC-022639.json<br>TC-022640 → TD-TC-022640.json<br>TC-022641 → TD-TC-022641.json<br>TC-022642 → TD-TC-022642.json<br>TC-022644 → TD-TC-022644.json<br>TC-022645 → TD-TC-022645.json<br>TC-022646 → TD-TC-022646.json<br>TC-022647 → TD-TC-022647.json<br>TC-022652 → TD-TC-022652.json<br>TC-022654 → TD-TC-022654.step1.auth-only.json, TD-TC-022654.step2.cancellation.json<br>TC-022655 → TD-TC-022655.step1.auth-only.json, TD-TC-022655.step2.completion.json<br>TC-022656 → TD-TC-022656.step1.auth-only.json, TD-TC-022656.step2.completion.json, TD-TC-022656.step3.reversal.json<br>TC-022657 → TD-TC-022657.step1.auth-only.json, TD-TC-022657.step2.completion.json, TD-TC-022657.step3.timeout-reversal.json<br>TC-022658 → TD-TC-022658.step1.auth-only.json, TD-TC-022658.step2.completion.json<br>TC-022659 → TD-TC-022659.step1.auth-only.json, TD-TC-022659.step2.completion.json<br>TC-022661 → TD-TC-022661.step1.auth-only.json, TD-TC-022661.step2.cancellation.json, TD-TC-022661.step3.totals.json<br>TC-022662 → TD-TC-022662.step1.auth-only.json, TD-TC-022662.step2.completion.json, TD-TC-022662.step3.totals.json<br>TC-022663 → TD-TC-022663.step1.auth-only.json, TD-TC-022663.step2.totals.json<br>TC-022664 → TD-TC-022664.json<br>TC-022666 → TD-TC-022666.json<br>TC-022667 → TD-TC-022667.json<br>TC-022670 → TD-TC-022670.json<br>TC-022672 → TD-TC-022672.json<br>TC-022673 → TD-TC-022673.json<br>TC-022674 → TD-TC-022674.json<br>TC-022675 → TD-TC-022675.json<br>TC-022677 → TD-TC-022677.json<br>TC-022678 → TD-TC-022678.json<br>TC-022679 → TD-TC-022679.json<br>TC-022680 → TD-TC-022680.json<br>TC-022685 → TD-TC-022685.json<br>TC-022687 → TD-TC-022687.step1.auth-only.json, TD-TC-022687.step2.cancellation.json<br>TC-022688 → TD-TC-022688.step1.auth-only.json, TD-TC-022688.step2.completion.json<br>TC-022689 → TD-TC-022689.step1.auth-only.json, TD-TC-022689.step2.completion.json, TD-TC-022689.step3.reversal.json<br>TC-022690 → TD-TC-022690.step1.auth-only.json, TD-TC-022690.step2.completion.json, TD-TC-022690.step3.timeout-reversal.json<br>TC-022691 → TD-TC-022691.step1.auth-only.json, TD-TC-022691.step2.completion.json<br>TC-022692 → TD-TC-022692.step1.auth-only.json, TD-TC-022692.step2.completion.json<br>TC-022694 → TD-TC-022694.step1.auth-only.json, TD-TC-022694.step2.cancellation.json, TD-TC-022694.step3.totals.json<br>TC-022695 → TD-TC-022695.step1.auth-only.json, TD-TC-022695.step2.completion.json, TD-TC-022695.step3.totals.json<br>TC-022696 → TD-TC-022696.step1.auth-only.json, TD-TC-022696.step2.totals.json<br>TC-022697 → TD-TC-022697.json<br>TC-022699 → TD-TC-022699.json<br>TC-022700 → TD-TC-022700.json<br>TC-022703 → TD-TC-022703.json<br>TC-022705 → TD-TC-022705.json<br>TC-022706 → TD-TC-022706.json<br>TC-022707 → TD-TC-022707.json<br>TC-022708 → TD-TC-022708.json<br>TC-022710 → TD-TC-022710.json<br>TC-022711 → TD-TC-022711.json<br>TC-022712 → TD-TC-022712.json<br>TC-022713 → TD-TC-022713.json<br>TC-022718 → TD-TC-022718.json<br>TC-022719 → TD-TC-022719.step1.auth-only.json, TD-TC-022719.step2.cancellation.json<br>TC-022720 → TD-TC-022720.step1.auth-only.json, TD-TC-022720.step2.completion.json<br>TC-022721 → TD-TC-022721.step1.auth-only.json, TD-TC-022721.step2.completion.json, TD-TC-022721.step3.reversal.json<br>TC-022722 → TD-TC-022722.step1.auth-only.json, TD-TC-022722.step2.completion.json, TD-TC-022722.step3.timeout-reversal.json<br>TC-022723 → TD-TC-022723.step1.auth-only.json, TD-TC-022723.step2.completion.json<br>TC-022724 → TD-TC-022724.step1.auth-only.json, TD-TC-022724.step2.completion.json<br>TC-022726 → TD-TC-022726.step1.auth-only.json, TD-TC-022726.step2.cancellation.json, TD-TC-022726.step3.totals.json<br>TC-022727 → TD-TC-022727.step1.auth-only.json, TD-TC-022727.step2.completion.json, TD-TC-022727.step3.totals.json<br>TC-022728 → TD-TC-022728.step1.auth-only.json, TD-TC-022728.step2.totals.json<br>TC-022730 → TD-TC-022730.json<br>TC-022731 → TD-TC-022731.json<br>TC-022735 → TD-TC-022735.json<br>TC-022736 → TD-TC-022736.json<br>TC-022738 → TD-TC-022738.json<br>TC-022739 → TD-TC-022739.json<br>TC-022740 → TD-TC-022740.json<br>TC-022741 → TD-TC-022741.json<br>TC-022743 → TD-TC-022743.json<br>TC-022744 → TD-TC-022744.json<br>TC-022745 → TD-TC-022745.json<br>TC-022746 → TD-TC-022746.json<br>TC-022751 → TD-TC-022751.json<br>TC-022753 → TD-TC-022753.step1.auth-only.json, TD-TC-022753.step2.cancellation.json<br>TC-022754 → TD-TC-022754.step1.auth-only.json, TD-TC-022754.step2.completion.json<br>TC-022755 → TD-TC-022755.step1.auth-only.json, TD-TC-022755.step2.completion.json, TD-TC-022755.step3.reversal.json<br>TC-022756 → TD-TC-022756.step1.auth-only.json, TD-TC-022756.step2.completion.json, TD-TC-022756.step3.timeout-reversal.json<br>TC-022757 → TD-TC-022757.step1.auth-only.json, TD-TC-022757.step2.completion.json<br>TC-022758 → TD-TC-022758.step1.auth-only.json, TD-TC-022758.step2.completion.json<br>TC-022760 → TD-TC-022760.step1.auth-only.json, TD-TC-022760.step2.cancellation.json, TD-TC-022760.step3.totals.json<br>TC-022761 → TD-TC-022761.step1.auth-only.json, TD-TC-022761.step2.completion.json, TD-TC-022761.step3.totals.json<br>TC-022762 → TD-TC-022762.step1.auth-only.json, TD-TC-022762.step2.totals.json<br>TC-022763 → TD-TC-022763.json<br>TC-022765 → TD-TC-022765.json<br>TC-022766 → TD-TC-022766.json<br>TC-022769 → TD-TC-022769.json<br>TC-022770 → TD-TC-022770.step1.return.json, TD-TC-022770.step2.totals.json<br>TC-022771 → TD-TC-022771.json<br>TC-022773 → TD-TC-022773.json<br>TC-022774 → TD-TC-022774.step1.return.json, TD-TC-022774.step2.totals.json<br>TC-022775 → TD-TC-022775.json<br>TC-022777 → TD-TC-022777.json<br>TC-022778 → TD-TC-022778.step1.return.json, TD-TC-022778.step2.totals.json<br>TC-022780 → TD-TC-022780.json<br>TC-022781 → TD-TC-022781.step1.return.json, TD-TC-022781.step2.totals.json<br>TC-022783 → TD-TC-022783.json<br>TC-022784 → TD-TC-022784.step1.return.json, TD-TC-022784.step2.totals.json<br>TC-022786 → TD-TC-022786.json<br>TC-022787 → TD-TC-022787.step1.return.json, TD-TC-022787.step2.totals.json<br>TC-022789 → TD-TC-022789.json<br>TC-022790 → TD-TC-022790.step1.return.json, TD-TC-022790.step2.totals.json<br>TC-022792 → TD-TC-022792.json<br>TC-022793 → TD-TC-022793.step1.return.json, TD-TC-022793.step2.totals.json<br>TC-022795 → TD-TC-022795.json<br>TC-022796 → TD-TC-022796.step1.balance-inquiry.json, TD-TC-022796.step2.totals.json<br>TC-022797 → TD-TC-022797.json<br>TC-022799 → TD-TC-022799.json<br>TC-022800 → TD-TC-022800.step1.balance-inquiry.json, TD-TC-022800.step2.totals.json<br>TC-022801 → TD-TC-022801.json<br>TC-022803 → TD-TC-022803.json<br>TC-022804 → TD-TC-022804.step1.balance-inquiry.json, TD-TC-022804.step2.totals.json<br>TC-022806 → TD-TC-022806.json<br>TC-022807 → TD-TC-022807.step1.balance-inquiry.json, TD-TC-022807.step2.totals.json<br>TC-022809 → TD-TC-022809.json<br>TC-022810 → TD-TC-022810.step1.balance-inquiry.json, TD-TC-022810.step2.totals.json<br>TC-022812 → TD-TC-022812.json<br>TC-022813 → TD-TC-022813.step1.balance-inquiry.json, TD-TC-022813.step2.totals.json<br>TC-022815 → TD-TC-022815.json<br>TC-022816 → TD-TC-022816.step1.balance-inquiry.json, TD-TC-022816.step2.totals.json<br>TC-022818 → TD-TC-022818.json<br>TC-022819 → TD-TC-022819.step1.balance-inquiry.json, TD-TC-022819.step2.totals.json<br>TC-022821 → TD-TC-022821.json<br>TC-022822 → TD-TC-022822.step1.sv-activation.json, TD-TC-022822.step2.totals.json<br>TC-022826 → TD-TC-022826.json<br>TC-022827 → TD-TC-022827.step1.sv-activation.json, TD-TC-022827.step2.totals.json<br>TC-022829 → TD-TC-022829.json<br>TC-022830 → TD-TC-022830.step1.sv-activation.json, TD-TC-022830.step2.totals.json<br>TC-022832 → TD-TC-022832.json<br>TC-022833 → TD-TC-022833.step1.sv-activation.json, TD-TC-022833.step2.totals.json<br>TC-022835 → TD-TC-022835.json<br>TC-022836 → TD-TC-022836.step1.sv-activation.json, TD-TC-022836.step2.totals.json<br>TC-022838 → TD-TC-022838.json<br>TC-022839 → TD-TC-022839.step1.sv-activation.json, TD-TC-022839.step2.totals.json<br>TC-022841 → TD-TC-022841.json<br>TC-022842 → TD-TC-022842.step1.sv-deactivation.json, TD-TC-022842.step2.totals.json<br>TC-022846 → TD-TC-022846.json<br>TC-022847 → TD-TC-022847.step1.sv-deactivation.json, TD-TC-022847.step2.totals.json<br>TC-022849 → TD-TC-022849.json<br>TC-022850 → TD-TC-022850.step1.sv-deactivation.json, TD-TC-022850.step2.totals.json<br>TC-022852 → TD-TC-022852.json<br>TC-022853 → TD-TC-022853.step1.sv-deactivation.json, TD-TC-022853.step2.totals.json<br>TC-022855 → TD-TC-022855.json<br>TC-022856 → TD-TC-022856.step1.sv-deactivation.json, TD-TC-022856.step2.totals.json<br>TC-022858 → TD-TC-022858.json<br>TC-022859 → TD-TC-022859.step1.sv-deactivation.json, TD-TC-022859.step2.totals.json<br>TC-022861 → TD-TC-022861.json<br>TC-022862 → TD-TC-022862.step1.sv-balance-merge.json, TD-TC-022862.step2.totals.json<br>TC-022866 → TD-TC-022866.json<br>TC-022867 → TD-TC-022867.step1.sv-balance-merge.json, TD-TC-022867.step2.totals.json<br>TC-022869 → TD-TC-022869.json<br>TC-022870 → TD-TC-022870.step1.sv-balance-merge.json, TD-TC-022870.step2.totals.json<br>TC-022872 → TD-TC-022872.json<br>TC-022873 → TD-TC-022873.step1.sv-balance-merge.json, TD-TC-022873.step2.totals.json<br>TC-022875 → TD-TC-022875.json<br>TC-022876 → TD-TC-022876.step1.sv-balance-merge.json, TD-TC-022876.step2.totals.json<br>TC-022878 → TD-TC-022878.json<br>TC-022879 → TD-TC-022879.step1.sv-balance-merge.json, TD-TC-022879.step2.totals.json<br>TC-022881 → TD-TC-022881.json<br>TC-022882 → TD-TC-022882.step1.sv-replace-card.json, TD-TC-022882.step2.totals.json<br>TC-022886 → TD-TC-022886.json<br>TC-022887 → TD-TC-022887.step1.sv-replace-card.json, TD-TC-022887.step2.totals.json<br>TC-022889 → TD-TC-022889.json<br>TC-022890 → TD-TC-022890.step1.sv-replace-card.json, TD-TC-022890.step2.totals.json<br>TC-022892 → TD-TC-022892.json<br>TC-022893 → TD-TC-022893.step1.sv-replace-card.json, TD-TC-022893.step2.totals.json<br>TC-022895 → TD-TC-022895.json<br>TC-022896 → TD-TC-022896.step1.sv-replace-card.json, TD-TC-022896.step2.totals.json<br>TC-022898 → TD-TC-022898.json<br>TC-022899 → TD-TC-022899.step1.sv-replace-card.json, TD-TC-022899.step2.totals.json<br>TC-022901 → TD-TC-022901.json<br>TC-022902 → TD-TC-022902.step1.sv-recharge.json, TD-TC-022902.step2.totals.json<br>TC-022906 → TD-TC-022906.json<br>TC-022907 → TD-TC-022907.step1.sv-recharge.json, TD-TC-022907.step2.totals.json<br>TC-022909 → TD-TC-022909.json<br>TC-022910 → TD-TC-022910.step1.sv-recharge.json, TD-TC-022910.step2.totals.json<br>TC-022912 → TD-TC-022912.json<br>TC-022913 → TD-TC-022913.step1.sv-recharge.json, TD-TC-022913.step2.totals.json<br>TC-022915 → TD-TC-022915.json<br>TC-022916 → TD-TC-022916.step1.sv-recharge.json, TD-TC-022916.step2.totals.json<br>TC-022918 → TD-TC-022918.json<br>TC-022919 → TD-TC-022919.step1.sv-recharge.json, TD-TC-022919.step2.totals.json<br>TC-022921 → TD-TC-022921.json<br>TC-022922 → TD-TC-022922.json<br>TC-022923 → TD-TC-022923.json<br>TC-022924 → TD-TC-022924.json<br>TC-022925 → TD-TC-022925.json<br>TC-022926 → TD-TC-022926.json<br>TC-022927 → TD-TC-022927.json<br>TC-022928 → TD-TC-022928.json<br>TC-022929 → TD-TC-022929.json<br>TC-022930 → TD-TC-022930.json<br>TC-022931 → TD-TC-022931.json<br>TC-022932 → TD-TC-022932.json<br>TC-022933 → TD-TC-022933.json<br>TC-022934 → TD-TC-022934.json<br>TC-022935 → TD-TC-022935.json<br>TC-022937 → TD-TC-022937.json<br>TC-022939 → TD-TC-022939.json<br>TC-022941 → TD-TC-022941.json<br>TC-022943 → TD-TC-022943.json<br>TC-022945 → TD-TC-022945.json<br>TC-022947 → TD-TC-022947.json<br>TC-022949 → TD-TC-022949.json<br>TC-022950 → TD-TC-022950.json<br>TC-022952 → TD-TC-022952.json<br>TC-022953 → TD-TC-022953.json<br>TC-022955 → TD-TC-022955.json<br>TC-022957 → TD-TC-022957.json<br>TC-022959 → TD-TC-022959.json<br>TC-022961 → TD-TC-022961.json<br>TC-022963 → TD-TC-022963.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-022356.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022361** (BR25_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-022361.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5532890389793506`**<br>• **Card Discretionary Block Data** = **`28022011513364186910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223611`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`9664`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-022361.json line 10](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022361.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-022455 → TD-TC-022455.json<br>TC-022460 → TD-TC-022460.json<br>TC-022461 → TD-TC-022461.step1.purchase.json, TD-TC-022461.step2.reversal.json<br>TC-022462 → TD-TC-022462.step1.purchase.json, TD-TC-022462.step2.timeout-reversal.json<br>TC-022465 → TD-TC-022465.step1.purchase.json, TD-TC-022465.step2.timeout-reversal.json<br>TC-022466 → TD-TC-022466.step1.purchase.json, TD-TC-022466.step2.timeout-reversal.json<br>TC-022467 → TD-TC-022467.step1.purchase.json, TD-TC-022467.step2.timeout-reversal.json, TD-TC-022467.step3.timeout-reversal.json, TD-TC-022467.step4.timeout-reversal.json<br>TC-022468 → TD-TC-022468.step1.purchase.json, TD-TC-022468.step2.reversal.json, TD-TC-022468.step3.totals.json<br>TC-022469 → TD-TC-022469.step1.purchase.json, TD-TC-022469.step2.totals.json<br>TC-022703 → TD-TC-022703.json<br>TC-022705 → TD-TC-022705.json<br>TC-022706 → TD-TC-022706.json<br>TC-022707 → TD-TC-022707.json<br>TC-022708 → TD-TC-022708.json<br>TC-022710 → TD-TC-022710.json<br>TC-022711 → TD-TC-022711.json<br>TC-022712 → TD-TC-022712.json<br>TC-022713 → TD-TC-022713.json<br>TC-022718 → TD-TC-022718.json<br>TC-022719 → TD-TC-022719.step1.auth-only.json, TD-TC-022719.step2.cancellation.json<br>TC-022720 → TD-TC-022720.step1.auth-only.json, TD-TC-022720.step2.completion.json<br>TC-022721 → TD-TC-022721.step1.auth-only.json, TD-TC-022721.step2.completion.json, TD-TC-022721.step3.reversal.json<br>TC-022722 → TD-TC-022722.step1.auth-only.json, TD-TC-022722.step2.completion.json, TD-TC-022722.step3.timeout-reversal.json<br>TC-022723 → TD-TC-022723.step1.auth-only.json, TD-TC-022723.step2.completion.json<br>TC-022724 → TD-TC-022724.step1.auth-only.json, TD-TC-022724.step2.completion.json<br>TC-022726 → TD-TC-022726.step1.auth-only.json, TD-TC-022726.step2.cancellation.json, TD-TC-022726.step3.totals.json<br>TC-022727 → TD-TC-022727.step1.auth-only.json, TD-TC-022727.step2.completion.json, TD-TC-022727.step3.totals.json<br>TC-022728 → TD-TC-022728.step1.auth-only.json, TD-TC-022728.step2.totals.json<br>TC-022730 → TD-TC-022730.json<br>TC-022731 → TD-TC-022731.json<br>TC-022735 → TD-TC-022735.json<br>TC-022789 → TD-TC-022789.json<br>TC-022790 → TD-TC-022790.step1.return.json, TD-TC-022790.step2.totals.json<br>TC-022815 → TD-TC-022815.json<br>TC-022816 → TD-TC-022816.step1.balance-inquiry.json, TD-TC-022816.step2.totals.json<br>TC-022835 → TD-TC-022835.json<br>TC-022836 → TD-TC-022836.step1.sv-activation.json, TD-TC-022836.step2.totals.json<br>TC-022855 → TD-TC-022855.json<br>TC-022856 → TD-TC-022856.step1.sv-deactivation.json, TD-TC-022856.step2.totals.json<br>TC-022875 → TD-TC-022875.json<br>TC-022876 → TD-TC-022876.step1.sv-balance-merge.json, TD-TC-022876.step2.totals.json<br>TC-022895 → TD-TC-022895.json<br>TC-022896 → TD-TC-022896.step1.sv-replace-card.json, TD-TC-022896.step2.totals.json<br>TC-022915 → TD-TC-022915.json<br>TC-022916 → TD-TC-022916.step1.sv-recharge.json, TD-TC-022916.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5562026596270631`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`224551`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-022455.json line 27](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022455.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-022516 → TD-TC-022516.step1.auth-only.json, TD-TC-022516.step2.totals.json<br>TC-022556 → TD-TC-022556.step1.auth-only.json, TD-TC-022556.step2.totals.json<br>TC-022592 → TD-TC-022592.step1.auth-only.json, TD-TC-022592.step2.totals.json<br>TC-022630 → TD-TC-022630.step1.auth-only.json, TD-TC-022630.step2.totals.json<br>TC-022663 → TD-TC-022663.step1.auth-only.json, TD-TC-022663.step2.totals.json<br>TC-022696 → TD-TC-022696.step1.auth-only.json, TD-TC-022696.step2.totals.json<br>TC-022728 → TD-TC-022728.step1.auth-only.json, TD-TC-022728.step2.totals.json<br>TC-022762 → TD-TC-022762.step1.auth-only.json, TD-TC-022762.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022516** (BR25_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-022516.step1.auth-only.json`, `TD-TC-022516.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022516.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5564828730120145`**<br>• **Card Discretionary Block Data** = **`29082015272908775510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`225161`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022516.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`UVF4GV0T`**<br>• **Software Version** = **`K63RZL9B`**<br>• **Firmware Version** = **`1A5J5JLQ`**<br>• **Sequence Number** = **`225162`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-022516.step2.totals.json line 20](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_data/TD-TC-022516.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-022362 → TD-TC-022362.step1.purchase.json, TD-TC-022362.step2.reversal.json<br>TC-022363 → TD-TC-022363.step1.purchase.json, TD-TC-022363.step2.timeout-reversal.json<br>TC-022364 → TD-TC-022364.step1.purchase.json, TD-TC-022364.step2.timeout-reversal.json, TD-TC-022364.step3.timeout-reversal.json<br>TC-022366 → TD-TC-022366.step1.purchase.json, TD-TC-022366.step2.timeout-reversal.json<br>TC-022367 → TD-TC-022367.step1.purchase.json, TD-TC-022367.step2.timeout-reversal.json<br>TC-022368 → TD-TC-022368.step1.purchase.json, TD-TC-022368.step2.timeout-reversal.json, TD-TC-022368.step3.timeout-reversal.json, TD-TC-022368.step4.timeout-reversal.json<br>TC-022379 → TD-TC-022379.step1.purchase.json, TD-TC-022379.step2.reversal.json<br>TC-022380 → TD-TC-022380.step1.purchase.json, TD-TC-022380.step2.timeout-reversal.json<br>TC-022381 → TD-TC-022381.step1.purchase.json, TD-TC-022381.step2.timeout-reversal.json, TD-TC-022381.step3.timeout-reversal.json<br>TC-022383 → TD-TC-022383.step1.purchase.json, TD-TC-022383.step2.timeout-reversal.json<br>TC-022384 → TD-TC-022384.step1.purchase.json, TD-TC-022384.step2.timeout-reversal.json<br>TC-022385 → TD-TC-022385.step1.purchase.json, TD-TC-022385.step2.timeout-reversal.json, TD-TC-022385.step3.timeout-reversal.json, TD-TC-022385.step4.timeout-reversal.json<br>TC-022386 → TD-TC-022386.step1.purchase.json, TD-TC-022386.step2.reversal.json, TD-TC-022386.step3.totals.json<br>TC-022390 → TD-TC-022390.step1.purchase.json, TD-TC-022390.step2.reversal.json<br>TC-022397 → TD-TC-022397.step1.purchase.json, TD-TC-022397.step2.reversal.json<br>TC-022398 → TD-TC-022398.step1.purchase.json, TD-TC-022398.step2.timeout-reversal.json<br>TC-022399 → TD-TC-022399.step1.purchase.json, TD-TC-022399.step2.timeout-reversal.json, TD-TC-022399.step3.timeout-reversal.json<br>TC-022401 → TD-TC-022401.step1.purchase.json, TD-TC-022401.step2.timeout-reversal.json<br>TC-022402 → TD-TC-022402.step1.purchase.json, TD-TC-022402.step2.timeout-reversal.json<br>TC-022403 → TD-TC-022403.step1.purchase.json, TD-TC-022403.step2.timeout-reversal.json, TD-TC-022403.step3.timeout-reversal.json, TD-TC-022403.step4.timeout-reversal.json<br>TC-022404 → TD-TC-022404.step1.purchase.json, TD-TC-022404.step2.reversal.json, TD-TC-022404.step3.totals.json<br>TC-022413 → TD-TC-022413.step1.purchase.json, TD-TC-022413.step2.reversal.json<br>TC-022414 → TD-TC-022414.step1.purchase.json, TD-TC-022414.step2.timeout-reversal.json<br>TC-022415 → TD-TC-022415.step1.purchase.json, TD-TC-022415.step2.timeout-reversal.json, TD-TC-022415.step3.timeout-reversal.json<br>TC-022417 → TD-TC-022417.step1.purchase.json, TD-TC-022417.step2.timeout-reversal.json<br>TC-022418 → TD-TC-022418.step1.purchase.json, TD-TC-022418.step2.timeout-reversal.json<br>TC-022419 → TD-TC-022419.step1.purchase.json, TD-TC-022419.step2.timeout-reversal.json, TD-TC-022419.step3.timeout-reversal.json, TD-TC-022419.step4.timeout-reversal.json<br>TC-022420 → TD-TC-022420.step1.purchase.json, TD-TC-022420.step2.reversal.json, TD-TC-022420.step3.totals.json<br>TC-022429 → TD-TC-022429.step1.purchase.json, TD-TC-022429.step2.reversal.json<br>TC-022430 → TD-TC-022430.step1.purchase.json, TD-TC-022430.step2.timeout-reversal.json<br>TC-022431 → TD-TC-022431.step1.purchase.json, TD-TC-022431.step2.timeout-reversal.json, TD-TC-022431.step3.timeout-reversal.json<br>TC-022433 → TD-TC-022433.step1.purchase.json, TD-TC-022433.step2.timeout-reversal.json<br>TC-022434 → TD-TC-022434.step1.purchase.json, TD-TC-022434.step2.timeout-reversal.json<br>TC-022435 → TD-TC-022435.step1.purchase.json, TD-TC-022435.step2.timeout-reversal.json, TD-TC-022435.step3.timeout-reversal.json, TD-TC-022435.step4.timeout-reversal.json<br>TC-022436 → TD-TC-022436.step1.purchase.json, TD-TC-022436.step2.reversal.json, TD-TC-022436.step3.totals.json<br>TC-022445 → TD-TC-022445.step1.purchase.json, TD-TC-022445.step2.reversal.json<br>TC-022446 → TD-TC-022446.step1.purchase.json, TD-TC-022446.step2.timeout-reversal.json<br>TC-022447 → TD-TC-022447.step1.purchase.json, TD-TC-022447.step2.timeout-reversal.json, TD-TC-022447.step3.timeout-reversal.json<br>TC-022449 → TD-TC-022449.step1.purchase.json, TD-TC-022449.step2.timeout-reversal.json<br>TC-022450 → TD-TC-022450.step1.purchase.json, TD-TC-022450.step2.timeout-reversal.json<br>TC-022451 → TD-TC-022451.step1.purchase.json, TD-TC-022451.step2.timeout-reversal.json, TD-TC-022451.step3.timeout-reversal.json, TD-TC-022451.step4.timeout-reversal.json<br>TC-022452 → TD-TC-022452.step1.purchase.json, TD-TC-022452.step2.reversal.json, TD-TC-022452.step3.totals.json<br>TC-022461 → TD-TC-022461.step1.purchase.json, TD-TC-022461.step2.reversal.json<br>TC-022462 → TD-TC-022462.step1.purchase.json, TD-TC-022462.step2.timeout-reversal.json<br>TC-022463 → TD-TC-022463.step1.purchase.json, TD-TC-022463.step2.timeout-reversal.json, TD-TC-022463.step3.timeout-reversal.json<br>TC-022465 → TD-TC-022465.step1.purchase.json, TD-TC-022465.step2.timeout-reversal.json<br>TC-022466 → TD-TC-022466.step1.purchase.json, TD-TC-022466.step2.timeout-reversal.json<br>TC-022467 → TD-TC-022467.step1.purchase.json, TD-TC-022467.step2.timeout-reversal.json, TD-TC-022467.step3.timeout-reversal.json, TD-TC-022467.step4.timeout-reversal.json<br>TC-022468 → TD-TC-022468.step1.purchase.json, TD-TC-022468.step2.reversal.json, TD-TC-022468.step3.totals.json<br>TC-022477 → TD-TC-022477.step1.purchase.json, TD-TC-022477.step2.reversal.json<br>TC-022478 → TD-TC-022478.step1.purchase.json, TD-TC-022478.step2.timeout-reversal.json<br>TC-022479 → TD-TC-022479.step1.purchase.json, TD-TC-022479.step2.timeout-reversal.json, TD-TC-022479.step3.timeout-reversal.json<br>TC-022481 → TD-TC-022481.step1.purchase.json, TD-TC-022481.step2.timeout-reversal.json<br>TC-022482 → TD-TC-022482.step1.purchase.json, TD-TC-022482.step2.timeout-reversal.json<br>TC-022483 → TD-TC-022483.step1.purchase.json, TD-TC-022483.step2.timeout-reversal.json, TD-TC-022483.step3.timeout-reversal.json, TD-TC-022483.step4.timeout-reversal.json<br>TC-022484 → TD-TC-022484.step1.purchase.json, TD-TC-022484.step2.reversal.json, TD-TC-022484.step3.totals.json<br>TC-022505 → TD-TC-022505.step1.auth-only.json, TD-TC-022505.step2.cancellation.json<br>TC-022507 → TD-TC-022507.step1.auth-only.json, TD-TC-022507.step2.completion.json, TD-TC-022507.step3.reversal.json<br>TC-022508 → TD-TC-022508.step1.auth-only.json, TD-TC-022508.step2.completion.json, TD-TC-022508.step3.timeout-reversal.json<br>TC-022513 → TD-TC-022513.step1.auth-only.json, TD-TC-022513.step2.cancellation.json, TD-TC-022513.step3.cancellation.json<br>TC-022514 → TD-TC-022514.step1.auth-only.json, TD-TC-022514.step2.cancellation.json, TD-TC-022514.step3.totals.json<br>TC-022545 → TD-TC-022545.step1.auth-only.json, TD-TC-022545.step2.cancellation.json<br>TC-022547 → TD-TC-022547.step1.auth-only.json, TD-TC-022547.step2.completion.json, TD-TC-022547.step3.reversal.json<br>TC-022548 → TD-TC-022548.step1.auth-only.json, TD-TC-022548.step2.completion.json, TD-TC-022548.step3.timeout-reversal.json<br>TC-022553 → TD-TC-022553.step1.auth-only.json, TD-TC-022553.step2.cancellation.json, TD-TC-022553.step3.cancellation.json<br>TC-022554 → TD-TC-022554.step1.auth-only.json, TD-TC-022554.step2.cancellation.json, TD-TC-022554.step3.totals.json<br>TC-022564 → TD-TC-022564.step1.auth-only.json, TD-TC-022564.step2.cancellation.json<br>TC-022583 → TD-TC-022583.step1.auth-only.json, TD-TC-022583.step2.cancellation.json<br>TC-022585 → TD-TC-022585.step1.auth-only.json, TD-TC-022585.step2.completion.json, TD-TC-022585.step3.reversal.json<br>TC-022586 → TD-TC-022586.step1.auth-only.json, TD-TC-022586.step2.completion.json, TD-TC-022586.step3.timeout-reversal.json<br>TC-022589 → TD-TC-022589.step1.auth-only.json, TD-TC-022589.step2.cancellation.json, TD-TC-022589.step3.cancellation.json<br>TC-022590 → TD-TC-022590.step1.auth-only.json, TD-TC-022590.step2.cancellation.json, TD-TC-022590.step3.totals.json<br>TC-022603 → TD-TC-022603.json<br>TC-022621 → TD-TC-022621.step1.auth-only.json, TD-TC-022621.step2.cancellation.json<br>TC-022623 → TD-TC-022623.step1.auth-only.json, TD-TC-022623.step2.completion.json, TD-TC-022623.step3.reversal.json<br>TC-022624 → TD-TC-022624.step1.auth-only.json, TD-TC-022624.step2.completion.json, TD-TC-022624.step3.timeout-reversal.json<br>TC-022627 → TD-TC-022627.step1.auth-only.json, TD-TC-022627.step2.cancellation.json, TD-TC-022627.step3.cancellation.json<br>TC-022628 → TD-TC-022628.step1.auth-only.json, TD-TC-022628.step2.cancellation.json, TD-TC-022628.step3.totals.json<br>TC-022654 → TD-TC-022654.step1.auth-only.json, TD-TC-022654.step2.cancellation.json<br>TC-022656 → TD-TC-022656.step1.auth-only.json, TD-TC-022656.step2.completion.json, TD-TC-022656.step3.reversal.json<br>TC-022657 → TD-TC-022657.step1.auth-only.json, TD-TC-022657.step2.completion.json, TD-TC-022657.step3.timeout-reversal.json<br>TC-022660 → TD-TC-022660.step1.auth-only.json, TD-TC-022660.step2.cancellation.json, TD-TC-022660.step3.cancellation.json<br>TC-022661 → TD-TC-022661.step1.auth-only.json, TD-TC-022661.step2.cancellation.json, TD-TC-022661.step3.totals.json<br>TC-022687 → TD-TC-022687.step1.auth-only.json, TD-TC-022687.step2.cancellation.json<br>TC-022689 → TD-TC-022689.step1.auth-only.json, TD-TC-022689.step2.completion.json, TD-TC-022689.step3.reversal.json<br>TC-022690 → TD-TC-022690.step1.auth-only.json, TD-TC-022690.step2.completion.json, TD-TC-022690.step3.timeout-reversal.json<br>TC-022693 → TD-TC-022693.step1.auth-only.json, TD-TC-022693.step2.cancellation.json, TD-TC-022693.step3.cancellation.json<br>TC-022694 → TD-TC-022694.step1.auth-only.json, TD-TC-022694.step2.cancellation.json, TD-TC-022694.step3.totals.json<br>TC-022719 → TD-TC-022719.step1.auth-only.json, TD-TC-022719.step2.cancellation.json<br>TC-022721 → TD-TC-022721.step1.auth-only.json, TD-TC-022721.step2.completion.json, TD-TC-022721.step3.reversal.json<br>TC-022722 → TD-TC-022722.step1.auth-only.json, TD-TC-022722.step2.completion.json, TD-TC-022722.step3.timeout-reversal.json<br>TC-022725 → TD-TC-022725.step1.auth-only.json, TD-TC-022725.step2.cancellation.json, TD-TC-022725.step3.cancellation.json<br>TC-022726 → TD-TC-022726.step1.auth-only.json, TD-TC-022726.step2.cancellation.json, TD-TC-022726.step3.totals.json<br>TC-022753 → TD-TC-022753.step1.auth-only.json, TD-TC-022753.step2.cancellation.json<br>TC-022755 → TD-TC-022755.step1.auth-only.json, TD-TC-022755.step2.completion.json, TD-TC-022755.step3.reversal.json<br>TC-022756 → TD-TC-022756.step1.auth-only.json, TD-TC-022756.step2.completion.json, TD-TC-022756.step3.timeout-reversal.json<br>TC-022759 → TD-TC-022759.step1.auth-only.json, TD-TC-022759.step2.cancellation.json, TD-TC-022759.step3.cancellation.json<br>TC-022760 → TD-TC-022760.step1.auth-only.json, TD-TC-022760.step2.cancellation.json, TD-TC-022760.step3.totals.json<br>TC-022769 → TD-TC-022769.json<br>TC-022770 → TD-TC-022770.step1.return.json, TD-TC-022770.step2.totals.json<br>TC-022771 → TD-TC-022771.json<br>TC-022773 → TD-TC-022773.json<br>TC-022774 → TD-TC-022774.step1.return.json, TD-TC-022774.step2.totals.json<br>TC-022775 → TD-TC-022775.json<br>TC-022777 → TD-TC-022777.json<br>TC-022778 → TD-TC-022778.step1.return.json, TD-TC-022778.step2.totals.json<br>TC-022780 → TD-TC-022780.json<br>TC-022781 → TD-TC-022781.step1.return.json, TD-TC-022781.step2.totals.json<br>TC-022783 → TD-TC-022783.json<br>TC-022784 → TD-TC-022784.step1.return.json, TD-TC-022784.step2.totals.json<br>TC-022786 → TD-TC-022786.json<br>TC-022787 → TD-TC-022787.step1.return.json, TD-TC-022787.step2.totals.json<br>TC-022789 → TD-TC-022789.json<br>TC-022790 → TD-TC-022790.step1.return.json, TD-TC-022790.step2.totals.json<br>TC-022792 → TD-TC-022792.json<br>TC-022793 → TD-TC-022793.step1.return.json, TD-TC-022793.step2.totals.json<br>TC-022795 → TD-TC-022795.json<br>TC-022796 → TD-TC-022796.step1.balance-inquiry.json, TD-TC-022796.step2.totals.json<br>TC-022797 → TD-TC-022797.json<br>TC-022799 → TD-TC-022799.json<br>TC-022800 → TD-TC-022800.step1.balance-inquiry.json, TD-TC-022800.step2.totals.json<br>TC-022801 → TD-TC-022801.json<br>TC-022803 → TD-TC-022803.json<br>TC-022804 → TD-TC-022804.step1.balance-inquiry.json, TD-TC-022804.step2.totals.json<br>TC-022806 → TD-TC-022806.json<br>TC-022807 → TD-TC-022807.step1.balance-inquiry.json, TD-TC-022807.step2.totals.json<br>TC-022809 → TD-TC-022809.json<br>TC-022810 → TD-TC-022810.step1.balance-inquiry.json, TD-TC-022810.step2.totals.json<br>TC-022812 → TD-TC-022812.json<br>TC-022813 → TD-TC-022813.step1.balance-inquiry.json, TD-TC-022813.step2.totals.json<br>TC-022815 → TD-TC-022815.json<br>TC-022816 → TD-TC-022816.step1.balance-inquiry.json, TD-TC-022816.step2.totals.json<br>TC-022818 → TD-TC-022818.json<br>TC-022819 → TD-TC-022819.step1.balance-inquiry.json, TD-TC-022819.step2.totals.json<br>TC-022821 → TD-TC-022821.json<br>TC-022822 → TD-TC-022822.step1.sv-activation.json, TD-TC-022822.step2.totals.json<br>TC-022826 → TD-TC-022826.json<br>TC-022827 → TD-TC-022827.step1.sv-activation.json, TD-TC-022827.step2.totals.json<br>TC-022829 → TD-TC-022829.json<br>TC-022830 → TD-TC-022830.step1.sv-activation.json, TD-TC-022830.step2.totals.json<br>TC-022832 → TD-TC-022832.json<br>TC-022833 → TD-TC-022833.step1.sv-activation.json, TD-TC-022833.step2.totals.json<br>TC-022835 → TD-TC-022835.json<br>TC-022836 → TD-TC-022836.step1.sv-activation.json, TD-TC-022836.step2.totals.json<br>TC-022838 → TD-TC-022838.json<br>TC-022839 → TD-TC-022839.step1.sv-activation.json, TD-TC-022839.step2.totals.json<br>TC-022841 → TD-TC-022841.json<br>TC-022842 → TD-TC-022842.step1.sv-deactivation.json, TD-TC-022842.step2.totals.json<br>TC-022846 → TD-TC-022846.json<br>TC-022847 → TD-TC-022847.step1.sv-deactivation.json, TD-TC-022847.step2.totals.json<br>TC-022849 → TD-TC-022849.json<br>TC-022850 → TD-TC-022850.step1.sv-deactivation.json, TD-TC-022850.step2.totals.json<br>TC-022852 → TD-TC-022852.json<br>TC-022853 → TD-TC-022853.step1.sv-deactivation.json, TD-TC-022853.step2.totals.json<br>TC-022855 → TD-TC-022855.json<br>TC-022856 → TD-TC-022856.step1.sv-deactivation.json, TD-TC-022856.step2.totals.json<br>TC-022858 → TD-TC-022858.json<br>TC-022859 → TD-TC-022859.step1.sv-deactivation.json, TD-TC-022859.step2.totals.json<br>TC-022861 → TD-TC-022861.json<br>TC-022862 → TD-TC-022862.step1.sv-balance-merge.json, TD-TC-022862.step2.totals.json<br>TC-022866 → TD-TC-022866.json<br>TC-022867 → TD-TC-022867.step1.sv-balance-merge.json, TD-TC-022867.step2.totals.json<br>TC-022869 → TD-TC-022869.json<br>TC-022870 → TD-TC-022870.step1.sv-balance-merge.json, TD-TC-022870.step2.totals.json<br>TC-022872 → TD-TC-022872.json<br>TC-022873 → TD-TC-022873.step1.sv-balance-merge.json, TD-TC-022873.step2.totals.json<br>TC-022875 → TD-TC-022875.json<br>TC-022876 → TD-TC-022876.step1.sv-balance-merge.json, TD-TC-022876.step2.totals.json<br>TC-022878 → TD-TC-022878.json<br>TC-022879 → TD-TC-022879.step1.sv-balance-merge.json, TD-TC-022879.step2.totals.json<br>TC-022881 → TD-TC-022881.json<br>TC-022882 → TD-TC-022882.step1.sv-replace-card.json, TD-TC-022882.step2.totals.json<br>TC-022886 → TD-TC-022886.json<br>TC-022887 → TD-TC-022887.step1.sv-replace-card.json, TD-TC-022887.step2.totals.json<br>TC-022889 → TD-TC-022889.json<br>TC-022890 → TD-TC-022890.step1.sv-replace-card.json, TD-TC-022890.step2.totals.json<br>TC-022892 → TD-TC-022892.json<br>TC-022893 → TD-TC-022893.step1.sv-replace-card.json, TD-TC-022893.step2.totals.json<br>TC-022895 → TD-TC-022895.json<br>TC-022896 → TD-TC-022896.step1.sv-replace-card.json, TD-TC-022896.step2.totals.json<br>TC-022898 → TD-TC-022898.json<br>TC-022899 → TD-TC-022899.step1.sv-replace-card.json, TD-TC-022899.step2.totals.json<br>TC-022901 → TD-TC-022901.json<br>TC-022902 → TD-TC-022902.step1.sv-recharge.json, TD-TC-022902.step2.totals.json<br>TC-022906 → TD-TC-022906.json<br>TC-022907 → TD-TC-022907.step1.sv-recharge.json, TD-TC-022907.step2.totals.json<br>TC-022909 → TD-TC-022909.json<br>TC-022910 → TD-TC-022910.step1.sv-recharge.json, TD-TC-022910.step2.totals.json<br>TC-022912 → TD-TC-022912.json<br>TC-022913 → TD-TC-022913.step1.sv-recharge.json, TD-TC-022913.step2.totals.json<br>TC-022915 → TD-TC-022915.json<br>TC-022916 → TD-TC-022916.step1.sv-recharge.json, TD-TC-022916.step2.totals.json<br>TC-022918 → TD-TC-022918.json<br>TC-022919 → TD-TC-022919.step1.sv-recharge.json, TD-TC-022919.step2.totals.json<br>TC-022936 → TD-TC-022936.step1.purchase.json, TD-TC-022936.step2.reversal.json, TD-TC-022936.step3.reversal.json<br>TC-022938 → TD-TC-022938.step1.purchase.json, TD-TC-022938.step2.reversal.json, TD-TC-022938.step3.reversal.json<br>TC-022940 → TD-TC-022940.step1.purchase.json, TD-TC-022940.step2.reversal.json, TD-TC-022940.step3.reversal.json<br>TC-022942 → TD-TC-022942.step1.purchase.json, TD-TC-022942.step2.reversal.json, TD-TC-022942.step3.reversal.json<br>TC-022944 → TD-TC-022944.step1.purchase.json, TD-TC-022944.step2.reversal.json, TD-TC-022944.step3.reversal.json<br>TC-022946 → TD-TC-022946.step1.purchase.json, TD-TC-022946.step2.reversal.json, TD-TC-022946.step3.reversal.json<br>TC-022948 → TD-TC-022948.step1.purchase.json, TD-TC-022948.step2.reversal.json, TD-TC-022948.step3.reversal.json<br>TC-022965 → TD-TC-022965.json<br>TC-022966 → TD-TC-022966.json<br>TC-022967 → TD-TC-022967.json<br>TC-022968 → TD-TC-022968.json<br>TC-022969 → TD-TC-022969.json<br>TC-022970 → TD-TC-022970.json<br>TC-022971 → TD-TC-022971.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-022369.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022362** (BR25_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-022362.step1.purchase.json`, `TD-TC-022362.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-022362.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563050278313948`**<br>• **Card Discretionary Block Data** = **`30122010022262345410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-022362.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563050278313948`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223621`**<br>• **Approval Number** = **`VKTIEA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-022488 → TD-TC-022488.json<br>TC-022494 → TD-TC-022494.json<br>TC-022495 → TD-TC-022495.json<br>TC-022503 → TD-TC-022503.json<br>TC-022527 → TD-TC-022527.json<br>TC-022533 → TD-TC-022533.json<br>TC-022534 → TD-TC-022534.json<br>TC-022542 → TD-TC-022542.json<br>TC-022566 → TD-TC-022566.json<br>TC-022573 → TD-TC-022573.json<br>TC-022581 → TD-TC-022581.json<br>TC-022604 → TD-TC-022604.json<br>TC-022611 → TD-TC-022611.json<br>TC-022619 → TD-TC-022619.json<br>TC-022637 → TD-TC-022637.json<br>TC-022644 → TD-TC-022644.json<br>TC-022652 → TD-TC-022652.json<br>TC-022670 → TD-TC-022670.json<br>TC-022677 → TD-TC-022677.json<br>TC-022685 → TD-TC-022685.json<br>TC-022703 → TD-TC-022703.json<br>TC-022710 → TD-TC-022710.json<br>TC-022718 → TD-TC-022718.json<br>TC-022736 → TD-TC-022736.json<br>TC-022743 → TD-TC-022743.json<br>TC-022751 → TD-TC-022751.json<br>TC-022979 → TD-TC-022979.json<br>TC-022980 → TD-TC-022980.json<br>TC-022981 → TD-TC-022981.json<br>TC-022982 → TD-TC-022982.json<br>TC-022983 → TD-TC-022983.json<br>TC-022984 → TD-TC-022984.json<br>TC-022986 → TD-TC-022986.json<br>TC-022987 → TD-TC-022987.json<br>TC-022990 → TD-TC-022990.json<br>TC-022991 → TD-TC-022991.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022488** (BR25_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-022488.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5561769683806129`**<br>• **Card Discretionary Block Data** = **`31052011919316730810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`224881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022989 → TD-TC-022989.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022989** (BR25_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-022989.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5532330162527953`**<br>• **Card Discretionary Block Data** = **`30122016026437372810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`229891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/everywhere_gift_card_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 034.**<br><br>Worklist main A7 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `3a90836c`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/18)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 038.**<br><br>Worklist main A8 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `b7b81a1f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/22)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 039.**<br><br>Worklist main A9 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `690c6849`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/26)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 044.**<br><br>Worklist main A10 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `3237ab53`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/25)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 045.**<br><br>Worklist main A11 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `38aa1bbb`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/27)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 046.**<br><br>Worklist main A12 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `5f360eff`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/28)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 047.**<br><br>Worklist main A13 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `4f081214`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/30)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened the TD files of 022455/022456/022457 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-022602`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-022602.json and searched the spec (spec-find) - no ATL105 list of supported stored-value transactions was found to state that Mail/Phone Reversal is unsupported, but absence could not be proven; SME to confirm.<br><br>**Action:** -<br><br>**Recorded review:** `52d154e0`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022602** (BR25_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Everywhere Gift Card Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-022602.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on stored value Card Type 078 - 'transaction not supported'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-022602.json and searched the spec (spec-find) - no ATL105 list of supported stored-value transactions was found to state that Mail/Phone Reversal is unsupported, but absence could not be proven; SME to confirm. ⚠️<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-022369`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-022369 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `dad66685`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022369** (BR25_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-022369.step1.purchase.json`, `TD-TC-022369.step2.reversal.json`, `TD-TC-022369.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case step 2 expected_response`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG) - no Response Code stated for the reversal step` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-022369 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-022455`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-022455.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `2c454206`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022455** (BR25_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022455.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1231 with Table 005 entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-022455.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-022501`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened both TD files of TC-022501 - completion of an EMV Auth Only carries no chip data; no compendium rule found that requires Segment 130 on completions.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `ed5ddca7`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022501** (BR25_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022501.step1.auth-only.json`, `TD-TC-022501.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-022501.step2.completion.json → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `completion sent without Segment 130` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both TD files of TC-022501 - completion of an EMV Auth Only carries no chip data; no compendium rule found that requires Segment 130 on completions. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-022515`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened the three TD files of TC-022515 - CODE-RULE-053 excludes AO from the grand total but does not say whether an AO bucket is sent after completion.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `bc0924e0`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022515** (BR25_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-022515.step1.auth-only.json`, `TD-TC-022515.step2.completion.json`, `TD-TC-022515.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `only card label 'CC  ' bucket, no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened the three TD files of TC-022515 - CODE-RULE-053 excludes AO from the grand total but does not say whether an AO bucket is sent after completion. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-022770`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened both TD files of TC-022770 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `53bb2a46`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022770** (BR25_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-022770.step1.return.json`, `TD-TC-022770.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened both TD files of TC-022770 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-022358 → TD-TC-022358.step1.purchase.json, TD-TC-022358.step2.reversal.json<br>TC-022360 → TD-TC-022360.step1.purchase.json, TD-TC-022360.step2.timeout-reversal.json<br>TC-022375 → TD-TC-022375.step1.purchase.json, TD-TC-022375.step2.reversal.json<br>TC-022377 → TD-TC-022377.step1.purchase.json, TD-TC-022377.step2.timeout-reversal.json<br>TC-022393 → TD-TC-022393.step1.purchase.json, TD-TC-022393.step2.reversal.json<br>TC-022395 → TD-TC-022395.step1.purchase.json, TD-TC-022395.step2.timeout-reversal.json<br>TC-022409 → TD-TC-022409.step1.purchase.json, TD-TC-022409.step2.reversal.json<br>TC-022411 → TD-TC-022411.step1.purchase.json, TD-TC-022411.step2.timeout-reversal.json<br>TC-022425 → TD-TC-022425.step1.purchase.json, TD-TC-022425.step2.reversal.json<br>TC-022427 → TD-TC-022427.step1.purchase.json, TD-TC-022427.step2.timeout-reversal.json<br>TC-022441 → TD-TC-022441.step1.purchase.json, TD-TC-022441.step2.reversal.json<br>TC-022443 → TD-TC-022443.step1.purchase.json, TD-TC-022443.step2.timeout-reversal.json<br>TC-022457 → TD-TC-022457.step1.purchase.json, TD-TC-022457.step2.reversal.json<br>TC-022459 → TD-TC-022459.step1.purchase.json, TD-TC-022459.step2.timeout-reversal.json<br>TC-022473 → TD-TC-022473.step1.purchase.json, TD-TC-022473.step2.reversal.json<br>TC-022475 → TD-TC-022475.step1.purchase.json, TD-TC-022475.step2.timeout-reversal.json<br>TC-022500 → TD-TC-022500.step1.auth-only.json, TD-TC-022500.step2.cancellation.json<br>TC-022502 → TD-TC-022502.step1.auth-only.json, TD-TC-022502.step2.completion.json<br>TC-022539 → TD-TC-022539.step1.auth-only.json, TD-TC-022539.step2.cancellation.json<br>TC-022541 → TD-TC-022541.step1.auth-only.json, TD-TC-022541.step2.completion.json<br>TC-022578 → TD-TC-022578.step1.auth-only.json, TD-TC-022578.step2.cancellation.json<br>TC-022580 → TD-TC-022580.step1.auth-only.json, TD-TC-022580.step2.completion.json<br>TC-022616 → TD-TC-022616.step1.auth-only.json, TD-TC-022616.step2.cancellation.json<br>TC-022618 → TD-TC-022618.step1.auth-only.json, TD-TC-022618.step2.completion.json<br>TC-022649 → TD-TC-022649.step1.auth-only.json, TD-TC-022649.step2.cancellation.json<br>TC-022651 → TD-TC-022651.step1.auth-only.json, TD-TC-022651.step2.completion.json<br>TC-022682 → TD-TC-022682.step1.auth-only.json, TD-TC-022682.step2.cancellation.json<br>TC-022684 → TD-TC-022684.step1.auth-only.json, TD-TC-022684.step2.completion.json<br>TC-022715 → TD-TC-022715.step1.auth-only.json, TD-TC-022715.step2.cancellation.json<br>TC-022717 → TD-TC-022717.step1.auth-only.json, TD-TC-022717.step2.completion.json<br>TC-022748 → TD-TC-022748.step1.auth-only.json, TD-TC-022748.step2.cancellation.json<br>TC-022750 → TD-TC-022750.step1.auth-only.json, TD-TC-022750.step2.completion.json<br>TC-022982 → TD-TC-022982.json<br>TC-022988 → TD-TC-022988.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022358** (BR25_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-022358.step1.purchase.json`, `TD-TC-022358.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-022358.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-022357`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both TD files of TC-022357 - a Everywhere Gift Card Stored Value test sends Card Type 078, an Appendix E stored-value card type; the validator's demand for Credit 020 does not fit (whether 078 or 079 is the program's code is for the SME).<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `3ccecfe3`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022357** (BR25_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-022357.step1.purchase.json`, `TD-TC-022357.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (Card Type 078)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both TD files of TC-022357 - a Everywhere Gift Card Stored Value test sends Card Type 078, an Appendix E stored-value card type; the validator's demand for Credit 020 does not fit (whether 078 or 079 is the program's code is for the SME).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-022356`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-022356.json - Card Type 078 is an Appendix E stored-value card type, fitting a Everywhere Gift Card Stored Value purchase; the Credit 020 expectation is wrong.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `1bb806a8`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022356** (BR25_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-022356.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 (Card Type 078)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-022356.json - Card Type 078 is an Appendix E stored-value card type, fitting a Everywhere Gift Card Stored Value purchase; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-022981`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-022981.json - the test's objective is omission of the Terminal Identifier, so no 'different terminal' is involved; per precedent C-07 is rejected.<br><br>**Conclusion:** -<br><br>**Recorded review:** `5a37bde4`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/everywhere_gift_card_stored_value/Everywhere_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022981** (BR25_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-022981.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Terminal Identifier omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-022981.json - the test's objective is omission of the Terminal Identifier, so no 'different terminal' is involved; per precedent C-07 is rejected.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
</tbody>
</table>
