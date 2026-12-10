# Run Set 30-11-2026: Defect Sheet (Texaco Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/texaco_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/texaco_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-ed5f2d076d`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `texaco_proprietary:main:20261201-155710-11395f` (status `finalized`)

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

**Main:** [Texaco_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Texaco_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-28

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for BUYPASS / SME

</td>
<td align="left" valign="top">

SME / client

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (16 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (0 results)

</td>
<td align="left" valign="top">

-

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `texaco_proprietary@20261201-155710-11395f`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-020354 → TD-TC-020354.step1.purchase.json, TD-TC-020354.step2.reversal.json<br>TC-020355 → TD-TC-020355.step1.purchase.json, TD-TC-020355.step2.reversal.json<br>TC-020356 → TD-TC-020356.step1.purchase.json, TD-TC-020356.step2.timeout-reversal.json<br>TC-020357 → TD-TC-020357.step1.purchase.json, TD-TC-020357.step2.timeout-reversal.json<br>TC-020362 → TD-TC-020362.step1.purchase.json, TD-TC-020362.step2.reversal.json<br>TC-020363 → TD-TC-020363.step1.purchase.json, TD-TC-020363.step2.timeout-reversal.json<br>TC-020364 → TD-TC-020364.step1.purchase.json, TD-TC-020364.step2.timeout-reversal.json, TD-TC-020364.step3.timeout-reversal.json<br>TC-020365 → TD-TC-020365.step1.purchase.json, TD-TC-020365.step2.timeout-reversal.json<br>TC-020366 → TD-TC-020366.step1.purchase.json, TD-TC-020366.step2.timeout-reversal.json<br>TC-020367 → TD-TC-020367.step1.purchase.json, TD-TC-020367.step2.timeout-reversal.json<br>TC-020368 → TD-TC-020368.step1.purchase.json, TD-TC-020368.step2.timeout-reversal.json, TD-TC-020368.step3.timeout-reversal.json, TD-TC-020368.step4.timeout-reversal.json<br>TC-020369 → TD-TC-020369.step1.purchase.json, TD-TC-020369.step2.reversal.json, TD-TC-020369.step3.totals.json<br>TC-020384 → TD-TC-020384.step1.purchase.json, TD-TC-020384.step2.reversal.json<br>TC-020385 → TD-TC-020385.step1.purchase.json, TD-TC-020385.step2.reversal.json<br>TC-020386 → TD-TC-020386.step1.purchase.json, TD-TC-020386.step2.timeout-reversal.json<br>TC-020387 → TD-TC-020387.step1.purchase.json, TD-TC-020387.step2.timeout-reversal.json<br>TC-020392 → TD-TC-020392.step1.purchase.json, TD-TC-020392.step2.reversal.json<br>TC-020393 → TD-TC-020393.step1.purchase.json, TD-TC-020393.step2.timeout-reversal.json<br>TC-020394 → TD-TC-020394.step1.purchase.json, TD-TC-020394.step2.timeout-reversal.json, TD-TC-020394.step3.timeout-reversal.json<br>TC-020395 → TD-TC-020395.step1.purchase.json, TD-TC-020395.step2.timeout-reversal.json<br>TC-020396 → TD-TC-020396.step1.purchase.json, TD-TC-020396.step2.timeout-reversal.json<br>TC-020397 → TD-TC-020397.step1.purchase.json, TD-TC-020397.step2.timeout-reversal.json<br>TC-020398 → TD-TC-020398.step1.purchase.json, TD-TC-020398.step2.timeout-reversal.json, TD-TC-020398.step3.timeout-reversal.json, TD-TC-020398.step4.timeout-reversal.json<br>TC-020399 → TD-TC-020399.step1.purchase.json, TD-TC-020399.step2.reversal.json, TD-TC-020399.step3.totals.json<br>TC-020414 → TD-TC-020414.step1.purchase.json, TD-TC-020414.step2.reversal.json<br>TC-020415 → TD-TC-020415.step1.purchase.json, TD-TC-020415.step2.reversal.json<br>TC-020416 → TD-TC-020416.step1.purchase.json, TD-TC-020416.step2.timeout-reversal.json<br>TC-020417 → TD-TC-020417.step1.purchase.json, TD-TC-020417.step2.timeout-reversal.json<br>TC-020420 → TD-TC-020420.step1.purchase.json, TD-TC-020420.step2.reversal.json<br>TC-020421 → TD-TC-020421.step1.purchase.json, TD-TC-020421.step2.timeout-reversal.json<br>TC-020422 → TD-TC-020422.step1.purchase.json, TD-TC-020422.step2.timeout-reversal.json, TD-TC-020422.step3.timeout-reversal.json<br>TC-020423 → TD-TC-020423.step1.purchase.json, TD-TC-020423.step2.timeout-reversal.json<br>TC-020424 → TD-TC-020424.step1.purchase.json, TD-TC-020424.step2.timeout-reversal.json<br>TC-020425 → TD-TC-020425.step1.purchase.json, TD-TC-020425.step2.timeout-reversal.json<br>TC-020426 → TD-TC-020426.step1.purchase.json, TD-TC-020426.step2.timeout-reversal.json, TD-TC-020426.step3.timeout-reversal.json, TD-TC-020426.step4.timeout-reversal.json<br>TC-020427 → TD-TC-020427.step1.purchase.json, TD-TC-020427.step2.reversal.json, TD-TC-020427.step3.totals.json<br>TC-020464 → TD-TC-020464.step1.moto-purchase.json, TD-TC-020464.step2.moto-reversal.json<br>TC-020466 → TD-TC-020466.step1.moto-purchase.json, TD-TC-020466.step2.moto-reversal.json<br>TC-020467 → TD-TC-020467.step1.moto-purchase.json, TD-TC-020467.step2.moto-reversal.json<br>TC-020468 → TD-TC-020468.step1.moto-purchase.json, TD-TC-020468.step2.timeout-reversal.json<br>TC-020469 → TD-TC-020469.step1.moto-purchase.json, TD-TC-020469.step2.timeout-reversal.json<br>TC-020471 → TD-TC-020471.step1.moto-purchase.json, TD-TC-020471.step2.moto-reversal.json<br>TC-020472 → TD-TC-020472.step1.moto-purchase.json, TD-TC-020472.step2.timeout-reversal.json<br>TC-020473 → TD-TC-020473.step1.moto-purchase.json, TD-TC-020473.step2.moto-reversal.json, TD-TC-020473.step3.moto-reversal.json<br>TC-020474 → TD-TC-020474.step1.moto-purchase.json, TD-TC-020474.step2.timeout-reversal.json, TD-TC-020474.step3.timeout-reversal.json<br>TC-020475 → TD-TC-020475.step1.moto-purchase.json, TD-TC-020475.step2.timeout-reversal.json<br>TC-020476 → TD-TC-020476.step1.moto-purchase.json, TD-TC-020476.step2.moto-reversal.json, TD-TC-020476.step3.totals.json<br>TC-020481 → TD-TC-020481.step1.moto-purchase.json, TD-TC-020481.step2.moto-reversal.json<br>TC-020482 → TD-TC-020482.step1.moto-purchase.json, TD-TC-020482.step2.moto-reversal.json<br>TC-020483 → TD-TC-020483.step1.moto-purchase.json, TD-TC-020483.step2.timeout-reversal.json<br>TC-020484 → TD-TC-020484.step1.moto-purchase.json, TD-TC-020484.step2.timeout-reversal.json<br>TC-020486 → TD-TC-020486.step1.moto-purchase.json, TD-TC-020486.step2.moto-reversal.json<br>TC-020487 → TD-TC-020487.step1.moto-purchase.json, TD-TC-020487.step2.timeout-reversal.json<br>TC-020488 → TD-TC-020488.step1.moto-purchase.json, TD-TC-020488.step2.moto-reversal.json, TD-TC-020488.step3.moto-reversal.json<br>TC-020489 → TD-TC-020489.step1.moto-purchase.json, TD-TC-020489.step2.timeout-reversal.json, TD-TC-020489.step3.timeout-reversal.json<br>TC-020490 → TD-TC-020490.step1.moto-purchase.json, TD-TC-020490.step2.timeout-reversal.json<br>TC-020491 → TD-TC-020491.step1.moto-purchase.json, TD-TC-020491.step2.moto-reversal.json, TD-TC-020491.step3.totals.json<br>TC-020525 → TD-TC-020525.step1.auth-only.json, TD-TC-020525.step2.completion.json, TD-TC-020525.step3.reversal.json<br>TC-020526 → TD-TC-020526.step1.auth-only.json, TD-TC-020526.step2.completion.json, TD-TC-020526.step3.timeout-reversal.json<br>TC-020538 → TD-TC-020538.step1.auth-only.json, TD-TC-020538.step2.completion.json, TD-TC-020538.step3.reversal.json<br>TC-020539 → TD-TC-020539.step1.auth-only.json, TD-TC-020539.step2.completion.json, TD-TC-020539.step3.timeout-reversal.json<br>TC-020551 → TD-TC-020551.step1.auth-only.json, TD-TC-020551.step2.completion.json, TD-TC-020551.step3.reversal.json<br>TC-020552 → TD-TC-020552.step1.auth-only.json, TD-TC-020552.step2.completion.json, TD-TC-020552.step3.timeout-reversal.json<br>TC-020613 → TD-TC-020613.step1.return.json, TD-TC-020613.step2.void-return.json<br>TC-020614 → TD-TC-020614.step1.return.json, TD-TC-020614.step2.void-return.json<br>TC-020615 → TD-TC-020615.step1.return.json, TD-TC-020615.step2.void-return.json<br>TC-020616 → TD-TC-020616.step1.return.json, TD-TC-020616.step2.void-return.json, TD-TC-020616.step3.void-return.json<br>TC-020617 → TD-TC-020617.step1.return.json, TD-TC-020617.step2.void-return.json, TD-TC-020617.step3.totals.json<br>TC-020622 → TD-TC-020622.step1.return.json, TD-TC-020622.step2.void-return.json<br>TC-020623 → TD-TC-020623.step1.return.json, TD-TC-020623.step2.void-return.json<br>TC-020624 → TD-TC-020624.step1.return.json, TD-TC-020624.step2.void-return.json<br>TC-020625 → TD-TC-020625.step1.return.json, TD-TC-020625.step2.void-return.json, TD-TC-020625.step3.void-return.json<br>TC-020626 → TD-TC-020626.step1.return.json, TD-TC-020626.step2.void-return.json, TD-TC-020626.step3.totals.json<br>TC-020631 → TD-TC-020631.step1.return.json, TD-TC-020631.step2.void-return.json<br>TC-020632 → TD-TC-020632.step1.return.json, TD-TC-020632.step2.void-return.json<br>TC-020633 → TD-TC-020633.step1.return.json, TD-TC-020633.step2.void-return.json<br>TC-020634 → TD-TC-020634.step1.return.json, TD-TC-020634.step2.void-return.json, TD-TC-020634.step3.void-return.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020682 → TD-TC-020682.step1.purchase.json, TD-TC-020682.step2.reversal.json, TD-TC-020682.step3.reversal.json<br>TC-020685 → TD-TC-020685.step1.purchase.json, TD-TC-020685.step2.reversal.json, TD-TC-020685.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-020354.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0427' (April 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2704'; the file repeats '0427', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2704 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020354** (BR21_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020354.step1.purchase.json`, `TD-TC-020354.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020354.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569879220323827`**<br>• **Card Discretionary Block Data** = **`0427`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`203541`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020354.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5569879220323827`**<br>• **Card Discretionary Block Data** = **`0427`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`FOVG66`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-020354.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0427' (April 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2704'; the file repeats '0427', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `0427` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2704` - the expiry as YYMM (the original's MMYY `0427` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2704 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-020354.step2.reversal.json line 15](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020354.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-020503 → TD-TC-020503.step1.auth-only.json, TD-TC-020503.step2.completion.json, TD-TC-020503.step3.totals.json<br>TC-020504 → TD-TC-020504.step1.auth-only.json, TD-TC-020504.step2.totals.json<br>TC-020516 → TD-TC-020516.step1.auth-only.json, TD-TC-020516.step2.completion.json, TD-TC-020516.step3.totals.json<br>TC-020517 → TD-TC-020517.step1.auth-only.json, TD-TC-020517.step2.totals.json<br>TC-020529 → TD-TC-020529.step1.auth-only.json, TD-TC-020529.step2.completion.json, TD-TC-020529.step3.totals.json<br>TC-020530 → TD-TC-020530.step1.auth-only.json, TD-TC-020530.step2.totals.json<br>TC-020542 → TD-TC-020542.step1.auth-only.json, TD-TC-020542.step2.completion.json, TD-TC-020542.step3.totals.json<br>TC-020543 → TD-TC-020543.step1.auth-only.json, TD-TC-020543.step2.totals.json<br>TC-020555 → TD-TC-020555.step1.auth-only.json, TD-TC-020555.step2.completion.json, TD-TC-020555.step3.totals.json<br>TC-020556 → TD-TC-020556.step1.auth-only.json, TD-TC-020556.step2.totals.json<br>TC-020567 → TD-TC-020567.step1.auth-only.json, TD-TC-020567.step2.completion.json, TD-TC-020567.step3.totals.json<br>TC-020568 → TD-TC-020568.step1.auth-only.json, TD-TC-020568.step2.totals.json<br>TC-020576 → TD-TC-020576.step1.moto-auth-only.json, TD-TC-020576.step2.completion.json, TD-TC-020576.step3.totals.json<br>TC-020577 → TD-TC-020577.step1.moto-auth-only.json, TD-TC-020577.step2.totals.json<br>TC-020589 → TD-TC-020589.step1.moto-auth-only.json, TD-TC-020589.step2.completion.json, TD-TC-020589.step3.totals.json<br>TC-020590 → TD-TC-020590.step1.moto-auth-only.json, TD-TC-020590.step2.totals.json<br>TC-020599 → TD-TC-020599.step1.return.json, TD-TC-020599.step2.void-return.json, TD-TC-020599.step3.totals.json<br>TC-020608 → TD-TC-020608.step1.return.json, TD-TC-020608.step2.void-return.json, TD-TC-020608.step3.totals.json<br>TC-020617 → TD-TC-020617.step1.return.json, TD-TC-020617.step2.void-return.json, TD-TC-020617.step3.totals.json<br>TC-020626 → TD-TC-020626.step1.return.json, TD-TC-020626.step2.void-return.json, TD-TC-020626.step3.totals.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020643 → TD-TC-020643.step1.return.json, TD-TC-020643.step2.void-return.json, TD-TC-020643.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** PR count 00001; amount and grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020503** (BR21_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-020503.step1.auth-only.json`, `TD-TC-020503.step2.completion.json`, `TD-TC-020503.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020503.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5567217565447160`**<br>• **Card Discretionary Block Data** = **`27061016525387215710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`205031`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020503.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567217565447160`**<br>• **Card Discretionary Block Data** = **`2706`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`205031`**<br>• **Approval Number** = **`EHKW8U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-020503.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`1L35UO5T`**<br>• **Software Version** = **`KM2JGRKX`**<br>• **Firmware Version** = **`R3GZUFVZ`**<br>• **Sequence Number** = **`205032`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** PR count 00001; amount and grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-020503.step3.totals.json line 5](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020503.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-020293 → TD-TC-020293.step1.purchase.json, TD-TC-020293.step2.reversal.json<br>TC-020294 → TD-TC-020294.step1.purchase.json, TD-TC-020294.step2.timeout-reversal.json<br>TC-020295 → TD-TC-020295.step1.purchase.json, TD-TC-020295.step2.timeout-reversal.json<br>TC-020302 → TD-TC-020302.step1.purchase.json, TD-TC-020302.step2.timeout-reversal.json, TD-TC-020302.step3.timeout-reversal.json<br>TC-020303 → TD-TC-020303.step1.purchase.json, TD-TC-020303.step2.timeout-reversal.json<br>TC-020313 → TD-TC-020313.json<br>TC-020324 → TD-TC-020324.step1.purchase.json, TD-TC-020324.step2.reversal.json<br>TC-020325 → TD-TC-020325.step1.purchase.json, TD-TC-020325.step2.reversal.json<br>TC-020326 → TD-TC-020326.step1.purchase.json, TD-TC-020326.step2.timeout-reversal.json<br>TC-020327 → TD-TC-020327.step1.purchase.json, TD-TC-020327.step2.timeout-reversal.json<br>TC-020334 → TD-TC-020334.step1.purchase.json, TD-TC-020334.step2.timeout-reversal.json, TD-TC-020334.step3.timeout-reversal.json<br>TC-020335 → TD-TC-020335.step1.purchase.json, TD-TC-020335.step2.timeout-reversal.json<br>TC-020354 → TD-TC-020354.step1.purchase.json, TD-TC-020354.step2.reversal.json<br>TC-020355 → TD-TC-020355.step1.purchase.json, TD-TC-020355.step2.reversal.json<br>TC-020356 → TD-TC-020356.step1.purchase.json, TD-TC-020356.step2.timeout-reversal.json<br>TC-020357 → TD-TC-020357.step1.purchase.json, TD-TC-020357.step2.timeout-reversal.json<br>TC-020364 → TD-TC-020364.step1.purchase.json, TD-TC-020364.step2.timeout-reversal.json, TD-TC-020364.step3.timeout-reversal.json<br>TC-020365 → TD-TC-020365.step1.purchase.json, TD-TC-020365.step2.timeout-reversal.json<br>TC-020384 → TD-TC-020384.step1.purchase.json, TD-TC-020384.step2.reversal.json<br>TC-020385 → TD-TC-020385.step1.purchase.json, TD-TC-020385.step2.reversal.json<br>TC-020386 → TD-TC-020386.step1.purchase.json, TD-TC-020386.step2.timeout-reversal.json<br>TC-020387 → TD-TC-020387.step1.purchase.json, TD-TC-020387.step2.timeout-reversal.json<br>TC-020394 → TD-TC-020394.step1.purchase.json, TD-TC-020394.step2.timeout-reversal.json, TD-TC-020394.step3.timeout-reversal.json<br>TC-020395 → TD-TC-020395.step1.purchase.json, TD-TC-020395.step2.timeout-reversal.json<br>TC-020414 → TD-TC-020414.step1.purchase.json, TD-TC-020414.step2.reversal.json<br>TC-020415 → TD-TC-020415.step1.purchase.json, TD-TC-020415.step2.reversal.json<br>TC-020416 → TD-TC-020416.step1.purchase.json, TD-TC-020416.step2.timeout-reversal.json<br>TC-020417 → TD-TC-020417.step1.purchase.json, TD-TC-020417.step2.timeout-reversal.json<br>TC-020422 → TD-TC-020422.step1.purchase.json, TD-TC-020422.step2.timeout-reversal.json, TD-TC-020422.step3.timeout-reversal.json<br>TC-020423 → TD-TC-020423.step1.purchase.json, TD-TC-020423.step2.timeout-reversal.json<br>TC-020444 → TD-TC-020444.step1.purchase.json, TD-TC-020444.step2.reversal.json<br>TC-020445 → TD-TC-020445.step1.purchase.json, TD-TC-020445.step2.reversal.json<br>TC-020446 → TD-TC-020446.step1.purchase.json, TD-TC-020446.step2.timeout-reversal.json<br>TC-020447 → TD-TC-020447.step1.purchase.json, TD-TC-020447.step2.timeout-reversal.json<br>TC-020454 → TD-TC-020454.step1.purchase.json, TD-TC-020454.step2.timeout-reversal.json, TD-TC-020454.step3.timeout-reversal.json<br>TC-020455 → TD-TC-020455.step1.purchase.json, TD-TC-020455.step2.timeout-reversal.json<br>TC-020466 → TD-TC-020466.step1.moto-purchase.json, TD-TC-020466.step2.moto-reversal.json<br>TC-020467 → TD-TC-020467.step1.moto-purchase.json, TD-TC-020467.step2.moto-reversal.json<br>TC-020468 → TD-TC-020468.step1.moto-purchase.json, TD-TC-020468.step2.timeout-reversal.json<br>TC-020469 → TD-TC-020469.step1.moto-purchase.json, TD-TC-020469.step2.timeout-reversal.json<br>TC-020473 → TD-TC-020473.step1.moto-purchase.json, TD-TC-020473.step2.moto-reversal.json, TD-TC-020473.step3.moto-reversal.json<br>TC-020474 → TD-TC-020474.step1.moto-purchase.json, TD-TC-020474.step2.timeout-reversal.json, TD-TC-020474.step3.timeout-reversal.json<br>TC-020481 → TD-TC-020481.step1.moto-purchase.json, TD-TC-020481.step2.moto-reversal.json<br>TC-020482 → TD-TC-020482.step1.moto-purchase.json, TD-TC-020482.step2.moto-reversal.json<br>TC-020483 → TD-TC-020483.step1.moto-purchase.json, TD-TC-020483.step2.timeout-reversal.json<br>TC-020484 → TD-TC-020484.step1.moto-purchase.json, TD-TC-020484.step2.timeout-reversal.json<br>TC-020488 → TD-TC-020488.step1.moto-purchase.json, TD-TC-020488.step2.moto-reversal.json, TD-TC-020488.step3.moto-reversal.json<br>TC-020489 → TD-TC-020489.step1.moto-purchase.json, TD-TC-020489.step2.timeout-reversal.json, TD-TC-020489.step3.timeout-reversal.json<br>TC-020496 → TD-TC-020496.step1.auth-only.json, TD-TC-020496.step2.completion.json<br>TC-020497 → TD-TC-020497.step1.auth-only.json, TD-TC-020497.step2.completion.json<br>TC-020506 → TD-TC-020506.step1.auth-only.json, TD-TC-020506.step2.completion.json<br>TC-020509 → TD-TC-020509.step1.auth-only.json, TD-TC-020509.step2.completion.json<br>TC-020510 → TD-TC-020510.step1.auth-only.json, TD-TC-020510.step2.completion.json<br>TC-020519 → TD-TC-020519.step1.auth-only.json, TD-TC-020519.step2.completion.json<br>TC-020522 → TD-TC-020522.step1.auth-only.json, TD-TC-020522.step2.completion.json<br>TC-020523 → TD-TC-020523.step1.auth-only.json, TD-TC-020523.step2.completion.json<br>TC-020532 → TD-TC-020532.step1.auth-only.json, TD-TC-020532.step2.completion.json<br>TC-020535 → TD-TC-020535.step1.auth-only.json, TD-TC-020535.step2.completion.json<br>TC-020536 → TD-TC-020536.step1.auth-only.json, TD-TC-020536.step2.completion.json<br>TC-020545 → TD-TC-020545.step1.auth-only.json, TD-TC-020545.step2.completion.json<br>TC-020548 → TD-TC-020548.step1.auth-only.json, TD-TC-020548.step2.completion.json<br>TC-020549 → TD-TC-020549.step1.auth-only.json, TD-TC-020549.step2.completion.json<br>TC-020557 → TD-TC-020557.step1.auth-only.json, TD-TC-020557.step2.completion.json<br>TC-020560 → TD-TC-020560.step1.auth-only.json, TD-TC-020560.step2.completion.json<br>TC-020561 → TD-TC-020561.step1.auth-only.json, TD-TC-020561.step2.completion.json<br>TC-020570 → TD-TC-020570.step1.auth-only.json, TD-TC-020570.step2.completion.json<br>TC-020573 → TD-TC-020573.step1.moto-auth-only.json, TD-TC-020573.step2.completion.json<br>TC-020574 → TD-TC-020574.step1.moto-auth-only.json, TD-TC-020574.step2.completion.json<br>TC-020579 → TD-TC-020579.step1.moto-auth-only.json, TD-TC-020579.step2.completion.json<br>TC-020581 → TD-TC-020581.json<br>TC-020582 → TD-TC-020582.json<br>TC-020583 → TD-TC-020583.json<br>TC-020584 → TD-TC-020584.json<br>TC-020586 → TD-TC-020586.step1.moto-auth-only.json, TD-TC-020586.step2.completion.json<br>TC-020587 → TD-TC-020587.step1.moto-auth-only.json, TD-TC-020587.step2.completion.json<br>TC-020591 → TD-TC-020591.step1.moto-auth-only.json, TD-TC-020591.step2.completion.json<br>TC-020595 → TD-TC-020595.step1.return.json, TD-TC-020595.step2.void-return.json<br>TC-020596 → TD-TC-020596.step1.return.json, TD-TC-020596.step2.void-return.json<br>TC-020598 → TD-TC-020598.step1.return.json, TD-TC-020598.step2.void-return.json, TD-TC-020598.step3.void-return.json<br>TC-020604 → TD-TC-020604.step1.return.json, TD-TC-020604.step2.void-return.json<br>TC-020605 → TD-TC-020605.step1.return.json, TD-TC-020605.step2.void-return.json<br>TC-020607 → TD-TC-020607.step1.return.json, TD-TC-020607.step2.void-return.json, TD-TC-020607.step3.void-return.json<br>TC-020613 → TD-TC-020613.step1.return.json, TD-TC-020613.step2.void-return.json<br>TC-020614 → TD-TC-020614.step1.return.json, TD-TC-020614.step2.void-return.json<br>TC-020616 → TD-TC-020616.step1.return.json, TD-TC-020616.step2.void-return.json, TD-TC-020616.step3.void-return.json<br>TC-020622 → TD-TC-020622.step1.return.json, TD-TC-020622.step2.void-return.json<br>TC-020623 → TD-TC-020623.step1.return.json, TD-TC-020623.step2.void-return.json<br>TC-020625 → TD-TC-020625.step1.return.json, TD-TC-020625.step2.void-return.json, TD-TC-020625.step3.void-return.json<br>TC-020631 → TD-TC-020631.step1.return.json, TD-TC-020631.step2.void-return.json<br>TC-020632 → TD-TC-020632.step1.return.json, TD-TC-020632.step2.void-return.json<br>TC-020634 → TD-TC-020634.step1.return.json, TD-TC-020634.step2.void-return.json, TD-TC-020634.step3.void-return.json<br>TC-020639 → TD-TC-020639.step1.return.json, TD-TC-020639.step2.void-return.json<br>TC-020640 → TD-TC-020640.step1.return.json, TD-TC-020640.step2.void-return.json<br>TC-020642 → TD-TC-020642.step1.return.json, TD-TC-020642.step2.void-return.json, TD-TC-020642.step3.void-return.json<br>TC-020676 → TD-TC-020676.step1.purchase.json, TD-TC-020676.step2.reversal.json, TD-TC-020676.step3.reversal.json<br>TC-020679 → TD-TC-020679.step1.purchase.json, TD-TC-020679.step2.reversal.json, TD-TC-020679.step3.reversal.json<br>TC-020682 → TD-TC-020682.step1.purchase.json, TD-TC-020682.step2.reversal.json, TD-TC-020682.step3.reversal.json<br>TC-020685 → TD-TC-020685.step1.purchase.json, TD-TC-020685.step2.reversal.json, TD-TC-020685.step3.reversal.json<br>TC-020688 → TD-TC-020688.step1.purchase.json, TD-TC-020688.step2.reversal.json, TD-TC-020688.step3.reversal.json<br>TC-020705 → TD-TC-020705.json<br>TC-020706 → TD-TC-020706.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020292.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020293** (BR21_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-020293.step1.purchase.json`, `TD-TC-020293.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020293.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5533676587880529`**<br>• **Card Discretionary Block Data** = **`30071011133236292910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`202931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020293.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533676587880529`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`202931`**<br>• **Approval Number** = **`X4E8LI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-020293.step1.purchase.json line 10](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020293.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-020414 → TD-TC-020414.step1.purchase.json, TD-TC-020414.step2.reversal.json<br>TC-020415 → TD-TC-020415.step1.purchase.json, TD-TC-020415.step2.reversal.json<br>TC-020416 → TD-TC-020416.step1.purchase.json, TD-TC-020416.step2.timeout-reversal.json<br>TC-020417 → TD-TC-020417.step1.purchase.json, TD-TC-020417.step2.timeout-reversal.json<br>TC-020422 → TD-TC-020422.step1.purchase.json, TD-TC-020422.step2.timeout-reversal.json, TD-TC-020422.step3.timeout-reversal.json<br>TC-020423 → TD-TC-020423.step1.purchase.json, TD-TC-020423.step2.timeout-reversal.json<br>TC-020481 → TD-TC-020481.step1.moto-purchase.json, TD-TC-020481.step2.moto-reversal.json<br>TC-020482 → TD-TC-020482.step1.moto-purchase.json, TD-TC-020482.step2.moto-reversal.json<br>TC-020483 → TD-TC-020483.step1.moto-purchase.json, TD-TC-020483.step2.timeout-reversal.json<br>TC-020484 → TD-TC-020484.step1.moto-purchase.json, TD-TC-020484.step2.timeout-reversal.json<br>TC-020488 → TD-TC-020488.step1.moto-purchase.json, TD-TC-020488.step2.moto-reversal.json, TD-TC-020488.step3.moto-reversal.json<br>TC-020489 → TD-TC-020489.step1.moto-purchase.json, TD-TC-020489.step2.timeout-reversal.json, TD-TC-020489.step3.timeout-reversal.json<br>TC-020548 → TD-TC-020548.step1.auth-only.json, TD-TC-020548.step2.completion.json<br>TC-020549 → TD-TC-020549.step1.auth-only.json, TD-TC-020549.step2.completion.json<br>TC-020557 → TD-TC-020557.step1.auth-only.json, TD-TC-020557.step2.completion.json<br>TC-020586 → TD-TC-020586.step1.moto-auth-only.json, TD-TC-020586.step2.completion.json<br>TC-020587 → TD-TC-020587.step1.moto-auth-only.json, TD-TC-020587.step2.completion.json<br>TC-020591 → TD-TC-020591.step1.moto-auth-only.json, TD-TC-020591.step2.completion.json<br>TC-020631 → TD-TC-020631.step1.return.json, TD-TC-020631.step2.void-return.json<br>TC-020632 → TD-TC-020632.step1.return.json, TD-TC-020632.step2.void-return.json<br>TC-020634 → TD-TC-020634.step1.return.json, TD-TC-020634.step2.void-return.json, TD-TC-020634.step3.void-return.json<br>TC-020705 → TD-TC-020705.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020414** (BR21_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020414.step1.purchase.json`, `TD-TC-020414.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020414.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532470930071643`**<br>• **Card Discretionary Block Data** = **`1131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`204141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-020414.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532470930071643`**<br>• **Card Discretionary Block Data** = **`1131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8JNY0G`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020414.step1.purchase.json line 27](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020414.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-020705 → TD-TC-020705.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020705** (BR21_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-020705.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5560999212718104`**<br>• **Card Discretionary Block Data** = **`0928`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-020705.json line 27](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020705.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-020707 → TD-TC-020707.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020707** (BR21_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-020707.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5561722812450962`**<br>• **Card Discretionary Block Data** = **`30071019262446251210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207071`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-020707.json line 24](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020707.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-020282 → TD-TC-020282.json<br>TC-020283 → TD-TC-020283.json<br>TC-020284 → TD-TC-020284.json<br>TC-020285 → TD-TC-020285.json<br>TC-020286 → TD-TC-020286.json<br>TC-020288 → TD-TC-020288.json<br>TC-020289 → TD-TC-020289.json<br>TC-020290 → TD-TC-020290.json<br>TC-020291 → TD-TC-020291.json<br>TC-020296 → TD-TC-020296.json<br>TC-020298 → TD-TC-020298.json<br>TC-020299 → TD-TC-020299.json<br>TC-020300 → TD-TC-020300.step1.purchase.json, TD-TC-020300.step2.reversal.json<br>TC-020301 → TD-TC-020301.step1.purchase.json, TD-TC-020301.step2.timeout-reversal.json<br>TC-020304 → TD-TC-020304.step1.purchase.json, TD-TC-020304.step2.timeout-reversal.json<br>TC-020305 → TD-TC-020305.step1.purchase.json, TD-TC-020305.step2.timeout-reversal.json<br>TC-020306 → TD-TC-020306.step1.purchase.json, TD-TC-020306.step2.timeout-reversal.json, TD-TC-020306.step3.timeout-reversal.json, TD-TC-020306.step4.timeout-reversal.json<br>TC-020307 → TD-TC-020307.step1.purchase.json, TD-TC-020307.step2.reversal.json, TD-TC-020307.step3.totals.json<br>TC-020308 → TD-TC-020308.step1.purchase.json, TD-TC-020308.step2.totals.json<br>TC-020309 → TD-TC-020309.json<br>TC-020310 → TD-TC-020310.json<br>TC-020312 → TD-TC-020312.json<br>TC-020314 → TD-TC-020314.json<br>TC-020315 → TD-TC-020315.json<br>TC-020316 → TD-TC-020316.json<br>TC-020317 → TD-TC-020317.json<br>TC-020318 → TD-TC-020318.json<br>TC-020320 → TD-TC-020320.json<br>TC-020321 → TD-TC-020321.json<br>TC-020322 → TD-TC-020322.json<br>TC-020323 → TD-TC-020323.json<br>TC-020328 → TD-TC-020328.json<br>TC-020330 → TD-TC-020330.json<br>TC-020331 → TD-TC-020331.json<br>TC-020332 → TD-TC-020332.step1.purchase.json, TD-TC-020332.step2.reversal.json<br>TC-020333 → TD-TC-020333.step1.purchase.json, TD-TC-020333.step2.timeout-reversal.json<br>TC-020336 → TD-TC-020336.step1.purchase.json, TD-TC-020336.step2.timeout-reversal.json<br>TC-020337 → TD-TC-020337.step1.purchase.json, TD-TC-020337.step2.timeout-reversal.json<br>TC-020338 → TD-TC-020338.step1.purchase.json, TD-TC-020338.step2.timeout-reversal.json, TD-TC-020338.step3.timeout-reversal.json, TD-TC-020338.step4.timeout-reversal.json<br>TC-020339 → TD-TC-020339.step1.purchase.json, TD-TC-020339.step2.reversal.json, TD-TC-020339.step3.totals.json<br>TC-020340 → TD-TC-020340.step1.purchase.json, TD-TC-020340.step2.totals.json<br>TC-020341 → TD-TC-020341.json<br>TC-020342 → TD-TC-020342.json<br>TC-020344 → TD-TC-020344.json<br>TC-020345 → TD-TC-020345.json<br>TC-020346 → TD-TC-020346.json<br>TC-020347 → TD-TC-020347.json<br>TC-020348 → TD-TC-020348.json<br>TC-020350 → TD-TC-020350.json<br>TC-020351 → TD-TC-020351.json<br>TC-020352 → TD-TC-020352.json<br>TC-020353 → TD-TC-020353.json<br>TC-020358 → TD-TC-020358.json<br>TC-020360 → TD-TC-020360.json<br>TC-020361 → TD-TC-020361.json<br>TC-020362 → TD-TC-020362.step1.purchase.json, TD-TC-020362.step2.reversal.json<br>TC-020363 → TD-TC-020363.step1.purchase.json, TD-TC-020363.step2.timeout-reversal.json<br>TC-020366 → TD-TC-020366.step1.purchase.json, TD-TC-020366.step2.timeout-reversal.json<br>TC-020367 → TD-TC-020367.step1.purchase.json, TD-TC-020367.step2.timeout-reversal.json<br>TC-020368 → TD-TC-020368.step1.purchase.json, TD-TC-020368.step2.timeout-reversal.json, TD-TC-020368.step3.timeout-reversal.json, TD-TC-020368.step4.timeout-reversal.json<br>TC-020369 → TD-TC-020369.step1.purchase.json, TD-TC-020369.step2.reversal.json, TD-TC-020369.step3.totals.json<br>TC-020370 → TD-TC-020370.step1.purchase.json, TD-TC-020370.step2.totals.json<br>TC-020371 → TD-TC-020371.json<br>TC-020372 → TD-TC-020372.json<br>TC-020374 → TD-TC-020374.json<br>TC-020375 → TD-TC-020375.json<br>TC-020376 → TD-TC-020376.json<br>TC-020377 → TD-TC-020377.json<br>TC-020378 → TD-TC-020378.json<br>TC-020380 → TD-TC-020380.json<br>TC-020381 → TD-TC-020381.json<br>TC-020382 → TD-TC-020382.json<br>TC-020383 → TD-TC-020383.json<br>TC-020388 → TD-TC-020388.json<br>TC-020390 → TD-TC-020390.json<br>TC-020391 → TD-TC-020391.json<br>TC-020392 → TD-TC-020392.step1.purchase.json, TD-TC-020392.step2.reversal.json<br>TC-020393 → TD-TC-020393.step1.purchase.json, TD-TC-020393.step2.timeout-reversal.json<br>TC-020396 → TD-TC-020396.step1.purchase.json, TD-TC-020396.step2.timeout-reversal.json<br>TC-020397 → TD-TC-020397.step1.purchase.json, TD-TC-020397.step2.timeout-reversal.json<br>TC-020398 → TD-TC-020398.step1.purchase.json, TD-TC-020398.step2.timeout-reversal.json, TD-TC-020398.step3.timeout-reversal.json, TD-TC-020398.step4.timeout-reversal.json<br>TC-020399 → TD-TC-020399.step1.purchase.json, TD-TC-020399.step2.reversal.json, TD-TC-020399.step3.totals.json<br>TC-020400 → TD-TC-020400.step1.purchase.json, TD-TC-020400.step2.totals.json<br>TC-020401 → TD-TC-020401.json<br>TC-020402 → TD-TC-020402.json<br>TC-020404 → TD-TC-020404.json<br>TC-020405 → TD-TC-020405.json<br>TC-020406 → TD-TC-020406.json<br>TC-020407 → TD-TC-020407.json<br>TC-020408 → TD-TC-020408.json<br>TC-020410 → TD-TC-020410.json<br>TC-020411 → TD-TC-020411.json<br>TC-020412 → TD-TC-020412.json<br>TC-020413 → TD-TC-020413.json<br>TC-020418 → TD-TC-020418.json<br>TC-020419 → TD-TC-020419.json<br>TC-020420 → TD-TC-020420.step1.purchase.json, TD-TC-020420.step2.reversal.json<br>TC-020421 → TD-TC-020421.step1.purchase.json, TD-TC-020421.step2.timeout-reversal.json<br>TC-020424 → TD-TC-020424.step1.purchase.json, TD-TC-020424.step2.timeout-reversal.json<br>TC-020425 → TD-TC-020425.step1.purchase.json, TD-TC-020425.step2.timeout-reversal.json<br>TC-020426 → TD-TC-020426.step1.purchase.json, TD-TC-020426.step2.timeout-reversal.json, TD-TC-020426.step3.timeout-reversal.json, TD-TC-020426.step4.timeout-reversal.json<br>TC-020427 → TD-TC-020427.step1.purchase.json, TD-TC-020427.step2.reversal.json, TD-TC-020427.step3.totals.json<br>TC-020428 → TD-TC-020428.step1.purchase.json, TD-TC-020428.step2.totals.json<br>TC-020429 → TD-TC-020429.json<br>TC-020430 → TD-TC-020430.json<br>TC-020433 → TD-TC-020433.json<br>TC-020434 → TD-TC-020434.json<br>TC-020435 → TD-TC-020435.json<br>TC-020436 → TD-TC-020436.json<br>TC-020437 → TD-TC-020437.json<br>TC-020438 → TD-TC-020438.json<br>TC-020440 → TD-TC-020440.json<br>TC-020441 → TD-TC-020441.json<br>TC-020442 → TD-TC-020442.json<br>TC-020443 → TD-TC-020443.json<br>TC-020448 → TD-TC-020448.json<br>TC-020450 → TD-TC-020450.json<br>TC-020451 → TD-TC-020451.json<br>TC-020452 → TD-TC-020452.step1.purchase.json, TD-TC-020452.step2.reversal.json<br>TC-020453 → TD-TC-020453.step1.purchase.json, TD-TC-020453.step2.timeout-reversal.json<br>TC-020456 → TD-TC-020456.step1.purchase.json, TD-TC-020456.step2.timeout-reversal.json<br>TC-020457 → TD-TC-020457.step1.purchase.json, TD-TC-020457.step2.timeout-reversal.json<br>TC-020458 → TD-TC-020458.step1.purchase.json, TD-TC-020458.step2.timeout-reversal.json, TD-TC-020458.step3.timeout-reversal.json, TD-TC-020458.step4.timeout-reversal.json<br>TC-020459 → TD-TC-020459.step1.purchase.json, TD-TC-020459.step2.reversal.json, TD-TC-020459.step3.totals.json<br>TC-020460 → TD-TC-020460.step1.purchase.json, TD-TC-020460.step2.totals.json<br>TC-020461 → TD-TC-020461.json<br>TC-020462 → TD-TC-020462.json<br>TC-020464 → TD-TC-020464.step1.moto-purchase.json, TD-TC-020464.step2.moto-reversal.json<br>TC-020465 → TD-TC-020465.json<br>TC-020470 → TD-TC-020470.json<br>TC-020471 → TD-TC-020471.step1.moto-purchase.json, TD-TC-020471.step2.moto-reversal.json<br>TC-020472 → TD-TC-020472.step1.moto-purchase.json, TD-TC-020472.step2.timeout-reversal.json<br>TC-020475 → TD-TC-020475.step1.moto-purchase.json, TD-TC-020475.step2.timeout-reversal.json<br>TC-020476 → TD-TC-020476.step1.moto-purchase.json, TD-TC-020476.step2.moto-reversal.json, TD-TC-020476.step3.totals.json<br>TC-020477 → TD-TC-020477.step1.moto-purchase.json, TD-TC-020477.step2.totals.json<br>TC-020480 → TD-TC-020480.json<br>TC-020485 → TD-TC-020485.json<br>TC-020486 → TD-TC-020486.step1.moto-purchase.json, TD-TC-020486.step2.moto-reversal.json<br>TC-020487 → TD-TC-020487.step1.moto-purchase.json, TD-TC-020487.step2.timeout-reversal.json<br>TC-020490 → TD-TC-020490.step1.moto-purchase.json, TD-TC-020490.step2.timeout-reversal.json<br>TC-020491 → TD-TC-020491.step1.moto-purchase.json, TD-TC-020491.step2.moto-reversal.json, TD-TC-020491.step3.totals.json<br>TC-020492 → TD-TC-020492.step1.moto-purchase.json, TD-TC-020492.step2.totals.json<br>TC-020494 → TD-TC-020494.step1.auth-only.json, TD-TC-020494.step2.completion.json<br>TC-020495 → TD-TC-020495.json<br>TC-020498 → TD-TC-020498.step1.auth-only.json, TD-TC-020498.step2.completion.json<br>TC-020499 → TD-TC-020499.step1.auth-only.json, TD-TC-020499.step2.completion.json, TD-TC-020499.step3.reversal.json<br>TC-020500 → TD-TC-020500.step1.auth-only.json, TD-TC-020500.step2.completion.json, TD-TC-020500.step3.timeout-reversal.json<br>TC-020501 → TD-TC-020501.step1.auth-only.json, TD-TC-020501.step2.completion.json<br>TC-020502 → TD-TC-020502.step1.auth-only.json, TD-TC-020502.step2.completion.json<br>TC-020503 → TD-TC-020503.step1.auth-only.json, TD-TC-020503.step2.completion.json, TD-TC-020503.step3.totals.json<br>TC-020504 → TD-TC-020504.step1.auth-only.json, TD-TC-020504.step2.totals.json<br>TC-020508 → TD-TC-020508.json<br>TC-020511 → TD-TC-020511.step1.auth-only.json, TD-TC-020511.step2.completion.json<br>TC-020512 → TD-TC-020512.step1.auth-only.json, TD-TC-020512.step2.completion.json, TD-TC-020512.step3.reversal.json<br>TC-020513 → TD-TC-020513.step1.auth-only.json, TD-TC-020513.step2.completion.json, TD-TC-020513.step3.timeout-reversal.json<br>TC-020514 → TD-TC-020514.step1.auth-only.json, TD-TC-020514.step2.completion.json<br>TC-020515 → TD-TC-020515.step1.auth-only.json, TD-TC-020515.step2.completion.json<br>TC-020516 → TD-TC-020516.step1.auth-only.json, TD-TC-020516.step2.completion.json, TD-TC-020516.step3.totals.json<br>TC-020517 → TD-TC-020517.step1.auth-only.json, TD-TC-020517.step2.totals.json<br>TC-020521 → TD-TC-020521.json<br>TC-020524 → TD-TC-020524.step1.auth-only.json, TD-TC-020524.step2.completion.json<br>TC-020525 → TD-TC-020525.step1.auth-only.json, TD-TC-020525.step2.completion.json, TD-TC-020525.step3.reversal.json<br>TC-020526 → TD-TC-020526.step1.auth-only.json, TD-TC-020526.step2.completion.json, TD-TC-020526.step3.timeout-reversal.json<br>TC-020527 → TD-TC-020527.step1.auth-only.json, TD-TC-020527.step2.completion.json<br>TC-020528 → TD-TC-020528.step1.auth-only.json, TD-TC-020528.step2.completion.json<br>TC-020529 → TD-TC-020529.step1.auth-only.json, TD-TC-020529.step2.completion.json, TD-TC-020529.step3.totals.json<br>TC-020530 → TD-TC-020530.step1.auth-only.json, TD-TC-020530.step2.totals.json<br>TC-020534 → TD-TC-020534.json<br>TC-020537 → TD-TC-020537.step1.auth-only.json, TD-TC-020537.step2.completion.json<br>TC-020538 → TD-TC-020538.step1.auth-only.json, TD-TC-020538.step2.completion.json, TD-TC-020538.step3.reversal.json<br>TC-020539 → TD-TC-020539.step1.auth-only.json, TD-TC-020539.step2.completion.json, TD-TC-020539.step3.timeout-reversal.json<br>TC-020540 → TD-TC-020540.step1.auth-only.json, TD-TC-020540.step2.completion.json<br>TC-020541 → TD-TC-020541.step1.auth-only.json, TD-TC-020541.step2.completion.json<br>TC-020542 → TD-TC-020542.step1.auth-only.json, TD-TC-020542.step2.completion.json, TD-TC-020542.step3.totals.json<br>TC-020543 → TD-TC-020543.step1.auth-only.json, TD-TC-020543.step2.totals.json<br>TC-020547 → TD-TC-020547.json<br>TC-020550 → TD-TC-020550.step1.auth-only.json, TD-TC-020550.step2.completion.json<br>TC-020551 → TD-TC-020551.step1.auth-only.json, TD-TC-020551.step2.completion.json, TD-TC-020551.step3.reversal.json<br>TC-020552 → TD-TC-020552.step1.auth-only.json, TD-TC-020552.step2.completion.json, TD-TC-020552.step3.timeout-reversal.json<br>TC-020553 → TD-TC-020553.step1.auth-only.json, TD-TC-020553.step2.completion.json<br>TC-020554 → TD-TC-020554.step1.auth-only.json, TD-TC-020554.step2.completion.json<br>TC-020555 → TD-TC-020555.step1.auth-only.json, TD-TC-020555.step2.completion.json, TD-TC-020555.step3.totals.json<br>TC-020556 → TD-TC-020556.step1.auth-only.json, TD-TC-020556.step2.totals.json<br>TC-020559 → TD-TC-020559.json<br>TC-020562 → TD-TC-020562.step1.auth-only.json, TD-TC-020562.step2.completion.json<br>TC-020563 → TD-TC-020563.step1.auth-only.json, TD-TC-020563.step2.completion.json, TD-TC-020563.step3.reversal.json<br>TC-020564 → TD-TC-020564.step1.auth-only.json, TD-TC-020564.step2.completion.json, TD-TC-020564.step3.timeout-reversal.json<br>TC-020565 → TD-TC-020565.step1.auth-only.json, TD-TC-020565.step2.completion.json<br>TC-020566 → TD-TC-020566.step1.auth-only.json, TD-TC-020566.step2.completion.json<br>TC-020567 → TD-TC-020567.step1.auth-only.json, TD-TC-020567.step2.completion.json, TD-TC-020567.step3.totals.json<br>TC-020568 → TD-TC-020568.step1.auth-only.json, TD-TC-020568.step2.totals.json<br>TC-020572 → TD-TC-020572.json<br>TC-020575 → TD-TC-020575.step1.moto-auth-only.json, TD-TC-020575.step2.completion.json<br>TC-020576 → TD-TC-020576.step1.moto-auth-only.json, TD-TC-020576.step2.completion.json, TD-TC-020576.step3.totals.json<br>TC-020577 → TD-TC-020577.step1.moto-auth-only.json, TD-TC-020577.step2.totals.json<br>TC-020585 → TD-TC-020585.json<br>TC-020588 → TD-TC-020588.step1.moto-auth-only.json, TD-TC-020588.step2.completion.json<br>TC-020589 → TD-TC-020589.step1.moto-auth-only.json, TD-TC-020589.step2.completion.json, TD-TC-020589.step3.totals.json<br>TC-020590 → TD-TC-020590.step1.moto-auth-only.json, TD-TC-020590.step2.totals.json<br>TC-020593 → TD-TC-020593.step1.return.json, TD-TC-020593.step2.void-return.json<br>TC-020594 → TD-TC-020594.json<br>TC-020597 → TD-TC-020597.step1.return.json, TD-TC-020597.step2.void-return.json<br>TC-020599 → TD-TC-020599.step1.return.json, TD-TC-020599.step2.void-return.json, TD-TC-020599.step3.totals.json<br>TC-020600 → TD-TC-020600.step1.return.json, TD-TC-020600.step2.totals.json<br>TC-020603 → TD-TC-020603.json<br>TC-020606 → TD-TC-020606.step1.return.json, TD-TC-020606.step2.void-return.json<br>TC-020608 → TD-TC-020608.step1.return.json, TD-TC-020608.step2.void-return.json, TD-TC-020608.step3.totals.json<br>TC-020609 → TD-TC-020609.step1.return.json, TD-TC-020609.step2.totals.json<br>TC-020612 → TD-TC-020612.json<br>TC-020615 → TD-TC-020615.step1.return.json, TD-TC-020615.step2.void-return.json<br>TC-020617 → TD-TC-020617.step1.return.json, TD-TC-020617.step2.void-return.json, TD-TC-020617.step3.totals.json<br>TC-020618 → TD-TC-020618.step1.return.json, TD-TC-020618.step2.totals.json<br>TC-020621 → TD-TC-020621.json<br>TC-020624 → TD-TC-020624.step1.return.json, TD-TC-020624.step2.void-return.json<br>TC-020626 → TD-TC-020626.step1.return.json, TD-TC-020626.step2.void-return.json, TD-TC-020626.step3.totals.json<br>TC-020627 → TD-TC-020627.step1.return.json, TD-TC-020627.step2.totals.json<br>TC-020630 → TD-TC-020630.json<br>TC-020633 → TD-TC-020633.step1.return.json, TD-TC-020633.step2.void-return.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020636 → TD-TC-020636.step1.return.json, TD-TC-020636.step2.totals.json<br>TC-020638 → TD-TC-020638.json<br>TC-020641 → TD-TC-020641.step1.return.json, TD-TC-020641.step2.void-return.json<br>TC-020643 → TD-TC-020643.step1.return.json, TD-TC-020643.step2.void-return.json, TD-TC-020643.step3.totals.json<br>TC-020644 → TD-TC-020644.step1.return.json, TD-TC-020644.step2.totals.json<br>TC-020647 → TD-TC-020647.json<br>TC-020648 → TD-TC-020648.step1.account-verification.json, TD-TC-020648.step2.totals.json<br>TC-020651 → TD-TC-020651.json<br>TC-020652 → TD-TC-020652.step1.account-verification.json, TD-TC-020652.step2.totals.json<br>TC-020655 → TD-TC-020655.json<br>TC-020656 → TD-TC-020656.step1.account-verification.json, TD-TC-020656.step2.totals.json<br>TC-020659 → TD-TC-020659.json<br>TC-020660 → TD-TC-020660.step1.account-verification.json, TD-TC-020660.step2.totals.json<br>TC-020663 → TD-TC-020663.json<br>TC-020664 → TD-TC-020664.step1.account-verification.json, TD-TC-020664.step2.totals.json<br>TC-020666 → TD-TC-020666.json<br>TC-020667 → TD-TC-020667.step1.account-verification.json, TD-TC-020667.step2.totals.json<br>TC-020670 → TD-TC-020670.json<br>TC-020671 → TD-TC-020671.json<br>TC-020672 → TD-TC-020672.json<br>TC-020673 → TD-TC-020673.json<br>TC-020674 → TD-TC-020674.json<br>TC-020675 → TD-TC-020675.json<br>TC-020678 → TD-TC-020678.json<br>TC-020681 → TD-TC-020681.json<br>TC-020684 → TD-TC-020684.json<br>TC-020687 → TD-TC-020687.json<br>TC-020690 → TD-TC-020690.json<br>TC-020692 → TD-TC-020692.json<br>TC-020694 → TD-TC-020694.json<br>TC-020696 → TD-TC-020696.json<br>TC-020698 → TD-TC-020698.json<br>TC-020700 → TD-TC-020700.json<br>TC-020701 → TD-TC-020701.json<br>TC-020702 → TD-TC-020702.json<br>TC-020703 → TD-TC-020703.json<br>TC-020704 → TD-TC-020704.json<br>TC-020711 → TD-TC-020711.json<br>TC-020712 → TD-TC-020712.json<br>TC-020713 → TD-TC-020713.json<br>TC-020714 → TD-TC-020714.json<br>TC-020715 → TD-TC-020715.json<br>TC-020716 → TD-TC-020716.json<br>TC-020717 → TD-TC-020717.json<br>TC-020718 → TD-TC-020718.json<br>TC-020719 → TD-TC-020719.json<br>TC-020720 → TD-TC-020720.json<br>TC-020721 → TD-TC-020721.json<br>TC-020722 → TD-TC-020722.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020281.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020282** (BR21_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020282.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5532353391425955`**<br>• **Card Discretionary Block Data** = **`31061017999859019910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`202821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-020282.json line 10](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020282.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-020404 → TD-TC-020404.json<br>TC-020405 → TD-TC-020405.json<br>TC-020406 → TD-TC-020406.json<br>TC-020407 → TD-TC-020407.json<br>TC-020408 → TD-TC-020408.json<br>TC-020410 → TD-TC-020410.json<br>TC-020411 → TD-TC-020411.json<br>TC-020412 → TD-TC-020412.json<br>TC-020413 → TD-TC-020413.json<br>TC-020418 → TD-TC-020418.json<br>TC-020419 → TD-TC-020419.json<br>TC-020420 → TD-TC-020420.step1.purchase.json, TD-TC-020420.step2.reversal.json<br>TC-020421 → TD-TC-020421.step1.purchase.json, TD-TC-020421.step2.timeout-reversal.json<br>TC-020424 → TD-TC-020424.step1.purchase.json, TD-TC-020424.step2.timeout-reversal.json<br>TC-020425 → TD-TC-020425.step1.purchase.json, TD-TC-020425.step2.timeout-reversal.json<br>TC-020426 → TD-TC-020426.step1.purchase.json, TD-TC-020426.step2.timeout-reversal.json, TD-TC-020426.step3.timeout-reversal.json, TD-TC-020426.step4.timeout-reversal.json<br>TC-020427 → TD-TC-020427.step1.purchase.json, TD-TC-020427.step2.reversal.json, TD-TC-020427.step3.totals.json<br>TC-020428 → TD-TC-020428.step1.purchase.json, TD-TC-020428.step2.totals.json<br>TC-020429 → TD-TC-020429.json<br>TC-020430 → TD-TC-020430.json<br>TC-020433 → TD-TC-020433.json<br>TC-020480 → TD-TC-020480.json<br>TC-020485 → TD-TC-020485.json<br>TC-020486 → TD-TC-020486.step1.moto-purchase.json, TD-TC-020486.step2.moto-reversal.json<br>TC-020487 → TD-TC-020487.step1.moto-purchase.json, TD-TC-020487.step2.timeout-reversal.json<br>TC-020490 → TD-TC-020490.step1.moto-purchase.json, TD-TC-020490.step2.timeout-reversal.json<br>TC-020491 → TD-TC-020491.step1.moto-purchase.json, TD-TC-020491.step2.moto-reversal.json, TD-TC-020491.step3.totals.json<br>TC-020492 → TD-TC-020492.step1.moto-purchase.json, TD-TC-020492.step2.totals.json<br>TC-020547 → TD-TC-020547.json<br>TC-020550 → TD-TC-020550.step1.auth-only.json, TD-TC-020550.step2.completion.json<br>TC-020551 → TD-TC-020551.step1.auth-only.json, TD-TC-020551.step2.completion.json, TD-TC-020551.step3.reversal.json<br>TC-020552 → TD-TC-020552.step1.auth-only.json, TD-TC-020552.step2.completion.json, TD-TC-020552.step3.timeout-reversal.json<br>TC-020553 → TD-TC-020553.step1.auth-only.json, TD-TC-020553.step2.completion.json<br>TC-020554 → TD-TC-020554.step1.auth-only.json, TD-TC-020554.step2.completion.json<br>TC-020555 → TD-TC-020555.step1.auth-only.json, TD-TC-020555.step2.completion.json, TD-TC-020555.step3.totals.json<br>TC-020556 → TD-TC-020556.step1.auth-only.json, TD-TC-020556.step2.totals.json<br>TC-020585 → TD-TC-020585.json<br>TC-020588 → TD-TC-020588.step1.moto-auth-only.json, TD-TC-020588.step2.completion.json<br>TC-020589 → TD-TC-020589.step1.moto-auth-only.json, TD-TC-020589.step2.completion.json, TD-TC-020589.step3.totals.json<br>TC-020590 → TD-TC-020590.step1.moto-auth-only.json, TD-TC-020590.step2.totals.json<br>TC-020630 → TD-TC-020630.json<br>TC-020633 → TD-TC-020633.step1.return.json, TD-TC-020633.step2.void-return.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020636 → TD-TC-020636.step1.return.json, TD-TC-020636.step2.totals.json<br>TC-020663 → TD-TC-020663.json<br>TC-020664 → TD-TC-020664.step1.account-verification.json, TD-TC-020664.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560856447168234`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`204041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020404.json line 27](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020404.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-020308 → TD-TC-020308.step1.purchase.json, TD-TC-020308.step2.totals.json<br>TC-020340 → TD-TC-020340.step1.purchase.json, TD-TC-020340.step2.totals.json<br>TC-020370 → TD-TC-020370.step1.purchase.json, TD-TC-020370.step2.totals.json<br>TC-020400 → TD-TC-020400.step1.purchase.json, TD-TC-020400.step2.totals.json<br>TC-020428 → TD-TC-020428.step1.purchase.json, TD-TC-020428.step2.totals.json<br>TC-020460 → TD-TC-020460.step1.purchase.json, TD-TC-020460.step2.totals.json<br>TC-020477 → TD-TC-020477.step1.moto-purchase.json, TD-TC-020477.step2.totals.json<br>TC-020492 → TD-TC-020492.step1.moto-purchase.json, TD-TC-020492.step2.totals.json<br>TC-020503 → TD-TC-020503.step1.auth-only.json, TD-TC-020503.step2.completion.json, TD-TC-020503.step3.totals.json<br>TC-020504 → TD-TC-020504.step1.auth-only.json, TD-TC-020504.step2.totals.json<br>TC-020516 → TD-TC-020516.step1.auth-only.json, TD-TC-020516.step2.completion.json, TD-TC-020516.step3.totals.json<br>TC-020517 → TD-TC-020517.step1.auth-only.json, TD-TC-020517.step2.totals.json<br>TC-020529 → TD-TC-020529.step1.auth-only.json, TD-TC-020529.step2.completion.json, TD-TC-020529.step3.totals.json<br>TC-020530 → TD-TC-020530.step1.auth-only.json, TD-TC-020530.step2.totals.json<br>TC-020542 → TD-TC-020542.step1.auth-only.json, TD-TC-020542.step2.completion.json, TD-TC-020542.step3.totals.json<br>TC-020543 → TD-TC-020543.step1.auth-only.json, TD-TC-020543.step2.totals.json<br>TC-020555 → TD-TC-020555.step1.auth-only.json, TD-TC-020555.step2.completion.json, TD-TC-020555.step3.totals.json<br>TC-020556 → TD-TC-020556.step1.auth-only.json, TD-TC-020556.step2.totals.json<br>TC-020567 → TD-TC-020567.step1.auth-only.json, TD-TC-020567.step2.completion.json, TD-TC-020567.step3.totals.json<br>TC-020568 → TD-TC-020568.step1.auth-only.json, TD-TC-020568.step2.totals.json<br>TC-020576 → TD-TC-020576.step1.moto-auth-only.json, TD-TC-020576.step2.completion.json, TD-TC-020576.step3.totals.json<br>TC-020577 → TD-TC-020577.step1.moto-auth-only.json, TD-TC-020577.step2.totals.json<br>TC-020589 → TD-TC-020589.step1.moto-auth-only.json, TD-TC-020589.step2.completion.json, TD-TC-020589.step3.totals.json<br>TC-020590 → TD-TC-020590.step1.moto-auth-only.json, TD-TC-020590.step2.totals.json<br>TC-020599 → TD-TC-020599.step1.return.json, TD-TC-020599.step2.void-return.json, TD-TC-020599.step3.totals.json<br>TC-020600 → TD-TC-020600.step1.return.json, TD-TC-020600.step2.totals.json<br>TC-020608 → TD-TC-020608.step1.return.json, TD-TC-020608.step2.void-return.json, TD-TC-020608.step3.totals.json<br>TC-020609 → TD-TC-020609.step1.return.json, TD-TC-020609.step2.totals.json<br>TC-020617 → TD-TC-020617.step1.return.json, TD-TC-020617.step2.void-return.json, TD-TC-020617.step3.totals.json<br>TC-020618 → TD-TC-020618.step1.return.json, TD-TC-020618.step2.totals.json<br>TC-020626 → TD-TC-020626.step1.return.json, TD-TC-020626.step2.void-return.json, TD-TC-020626.step3.totals.json<br>TC-020627 → TD-TC-020627.step1.return.json, TD-TC-020627.step2.totals.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020636 → TD-TC-020636.step1.return.json, TD-TC-020636.step2.totals.json<br>TC-020643 → TD-TC-020643.step1.return.json, TD-TC-020643.step2.void-return.json, TD-TC-020643.step3.totals.json<br>TC-020644 → TD-TC-020644.step1.return.json, TD-TC-020644.step2.totals.json<br>TC-020648 → TD-TC-020648.step1.account-verification.json, TD-TC-020648.step2.totals.json<br>TC-020652 → TD-TC-020652.step1.account-verification.json, TD-TC-020652.step2.totals.json<br>TC-020656 → TD-TC-020656.step1.account-verification.json, TD-TC-020656.step2.totals.json<br>TC-020660 → TD-TC-020660.step1.account-verification.json, TD-TC-020660.step2.totals.json<br>TC-020664 → TD-TC-020664.step1.account-verification.json, TD-TC-020664.step2.totals.json<br>TC-020667 → TD-TC-020667.step1.account-verification.json, TD-TC-020667.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020308** (BR21_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-020308.step1.purchase.json`, `TD-TC-020308.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020308.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569138846327922`**<br>• **Card Discretionary Block Data** = **`30111017100003793610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`203081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020308.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`GPEYU4UX`**<br>• **Software Version** = **`IK2H9Y3M`**<br>• **Firmware Version** = **`4GZ8ANVC`**<br>• **Sequence Number** = **`203082`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-020308.step2.totals.json line 20](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020308.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-020312 → TD-TC-020312.json<br>TC-020712 → TD-TC-020712.json<br>TC-020718 → TD-TC-020718.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020312** (BR21_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-020312.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5532934516781990`**<br>• **Card Discretionary Block Data** = **`2912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`203121`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-020312.json line 23](<../../../../30_11_11_full_run/texaco_proprietary/test_data/TD-TC-020312.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-020300 → TD-TC-020300.step1.purchase.json, TD-TC-020300.step2.reversal.json<br>TC-020301 → TD-TC-020301.step1.purchase.json, TD-TC-020301.step2.timeout-reversal.json<br>TC-020302 → TD-TC-020302.step1.purchase.json, TD-TC-020302.step2.timeout-reversal.json, TD-TC-020302.step3.timeout-reversal.json<br>TC-020304 → TD-TC-020304.step1.purchase.json, TD-TC-020304.step2.timeout-reversal.json<br>TC-020305 → TD-TC-020305.step1.purchase.json, TD-TC-020305.step2.timeout-reversal.json<br>TC-020306 → TD-TC-020306.step1.purchase.json, TD-TC-020306.step2.timeout-reversal.json, TD-TC-020306.step3.timeout-reversal.json, TD-TC-020306.step4.timeout-reversal.json<br>TC-020307 → TD-TC-020307.step1.purchase.json, TD-TC-020307.step2.reversal.json, TD-TC-020307.step3.totals.json<br>TC-020312 → TD-TC-020312.json<br>TC-020332 → TD-TC-020332.step1.purchase.json, TD-TC-020332.step2.reversal.json<br>TC-020333 → TD-TC-020333.step1.purchase.json, TD-TC-020333.step2.timeout-reversal.json<br>TC-020334 → TD-TC-020334.step1.purchase.json, TD-TC-020334.step2.timeout-reversal.json, TD-TC-020334.step3.timeout-reversal.json<br>TC-020336 → TD-TC-020336.step1.purchase.json, TD-TC-020336.step2.timeout-reversal.json<br>TC-020337 → TD-TC-020337.step1.purchase.json, TD-TC-020337.step2.timeout-reversal.json<br>TC-020338 → TD-TC-020338.step1.purchase.json, TD-TC-020338.step2.timeout-reversal.json, TD-TC-020338.step3.timeout-reversal.json, TD-TC-020338.step4.timeout-reversal.json<br>TC-020339 → TD-TC-020339.step1.purchase.json, TD-TC-020339.step2.reversal.json, TD-TC-020339.step3.totals.json<br>TC-020362 → TD-TC-020362.step1.purchase.json, TD-TC-020362.step2.reversal.json<br>TC-020363 → TD-TC-020363.step1.purchase.json, TD-TC-020363.step2.timeout-reversal.json<br>TC-020364 → TD-TC-020364.step1.purchase.json, TD-TC-020364.step2.timeout-reversal.json, TD-TC-020364.step3.timeout-reversal.json<br>TC-020366 → TD-TC-020366.step1.purchase.json, TD-TC-020366.step2.timeout-reversal.json<br>TC-020367 → TD-TC-020367.step1.purchase.json, TD-TC-020367.step2.timeout-reversal.json<br>TC-020368 → TD-TC-020368.step1.purchase.json, TD-TC-020368.step2.timeout-reversal.json, TD-TC-020368.step3.timeout-reversal.json, TD-TC-020368.step4.timeout-reversal.json<br>TC-020369 → TD-TC-020369.step1.purchase.json, TD-TC-020369.step2.reversal.json, TD-TC-020369.step3.totals.json<br>TC-020392 → TD-TC-020392.step1.purchase.json, TD-TC-020392.step2.reversal.json<br>TC-020393 → TD-TC-020393.step1.purchase.json, TD-TC-020393.step2.timeout-reversal.json<br>TC-020394 → TD-TC-020394.step1.purchase.json, TD-TC-020394.step2.timeout-reversal.json, TD-TC-020394.step3.timeout-reversal.json<br>TC-020396 → TD-TC-020396.step1.purchase.json, TD-TC-020396.step2.timeout-reversal.json<br>TC-020397 → TD-TC-020397.step1.purchase.json, TD-TC-020397.step2.timeout-reversal.json<br>TC-020398 → TD-TC-020398.step1.purchase.json, TD-TC-020398.step2.timeout-reversal.json, TD-TC-020398.step3.timeout-reversal.json, TD-TC-020398.step4.timeout-reversal.json<br>TC-020399 → TD-TC-020399.step1.purchase.json, TD-TC-020399.step2.reversal.json, TD-TC-020399.step3.totals.json<br>TC-020420 → TD-TC-020420.step1.purchase.json, TD-TC-020420.step2.reversal.json<br>TC-020421 → TD-TC-020421.step1.purchase.json, TD-TC-020421.step2.timeout-reversal.json<br>TC-020422 → TD-TC-020422.step1.purchase.json, TD-TC-020422.step2.timeout-reversal.json, TD-TC-020422.step3.timeout-reversal.json<br>TC-020424 → TD-TC-020424.step1.purchase.json, TD-TC-020424.step2.timeout-reversal.json<br>TC-020425 → TD-TC-020425.step1.purchase.json, TD-TC-020425.step2.timeout-reversal.json<br>TC-020426 → TD-TC-020426.step1.purchase.json, TD-TC-020426.step2.timeout-reversal.json, TD-TC-020426.step3.timeout-reversal.json, TD-TC-020426.step4.timeout-reversal.json<br>TC-020427 → TD-TC-020427.step1.purchase.json, TD-TC-020427.step2.reversal.json, TD-TC-020427.step3.totals.json<br>TC-020452 → TD-TC-020452.step1.purchase.json, TD-TC-020452.step2.reversal.json<br>TC-020453 → TD-TC-020453.step1.purchase.json, TD-TC-020453.step2.timeout-reversal.json<br>TC-020454 → TD-TC-020454.step1.purchase.json, TD-TC-020454.step2.timeout-reversal.json, TD-TC-020454.step3.timeout-reversal.json<br>TC-020456 → TD-TC-020456.step1.purchase.json, TD-TC-020456.step2.timeout-reversal.json<br>TC-020457 → TD-TC-020457.step1.purchase.json, TD-TC-020457.step2.timeout-reversal.json<br>TC-020458 → TD-TC-020458.step1.purchase.json, TD-TC-020458.step2.timeout-reversal.json, TD-TC-020458.step3.timeout-reversal.json, TD-TC-020458.step4.timeout-reversal.json<br>TC-020459 → TD-TC-020459.step1.purchase.json, TD-TC-020459.step2.reversal.json, TD-TC-020459.step3.totals.json<br>TC-020464 → TD-TC-020464.step1.moto-purchase.json, TD-TC-020464.step2.moto-reversal.json<br>TC-020471 → TD-TC-020471.step1.moto-purchase.json, TD-TC-020471.step2.moto-reversal.json<br>TC-020472 → TD-TC-020472.step1.moto-purchase.json, TD-TC-020472.step2.timeout-reversal.json<br>TC-020473 → TD-TC-020473.step1.moto-purchase.json, TD-TC-020473.step2.moto-reversal.json, TD-TC-020473.step3.moto-reversal.json<br>TC-020474 → TD-TC-020474.step1.moto-purchase.json, TD-TC-020474.step2.timeout-reversal.json, TD-TC-020474.step3.timeout-reversal.json<br>TC-020475 → TD-TC-020475.step1.moto-purchase.json, TD-TC-020475.step2.timeout-reversal.json<br>TC-020476 → TD-TC-020476.step1.moto-purchase.json, TD-TC-020476.step2.moto-reversal.json, TD-TC-020476.step3.totals.json<br>TC-020486 → TD-TC-020486.step1.moto-purchase.json, TD-TC-020486.step2.moto-reversal.json<br>TC-020487 → TD-TC-020487.step1.moto-purchase.json, TD-TC-020487.step2.timeout-reversal.json<br>TC-020488 → TD-TC-020488.step1.moto-purchase.json, TD-TC-020488.step2.moto-reversal.json, TD-TC-020488.step3.moto-reversal.json<br>TC-020489 → TD-TC-020489.step1.moto-purchase.json, TD-TC-020489.step2.timeout-reversal.json, TD-TC-020489.step3.timeout-reversal.json<br>TC-020490 → TD-TC-020490.step1.moto-purchase.json, TD-TC-020490.step2.timeout-reversal.json<br>TC-020491 → TD-TC-020491.step1.moto-purchase.json, TD-TC-020491.step2.moto-reversal.json, TD-TC-020491.step3.totals.json<br>TC-020499 → TD-TC-020499.step1.auth-only.json, TD-TC-020499.step2.completion.json, TD-TC-020499.step3.reversal.json<br>TC-020500 → TD-TC-020500.step1.auth-only.json, TD-TC-020500.step2.completion.json, TD-TC-020500.step3.timeout-reversal.json<br>TC-020512 → TD-TC-020512.step1.auth-only.json, TD-TC-020512.step2.completion.json, TD-TC-020512.step3.reversal.json<br>TC-020513 → TD-TC-020513.step1.auth-only.json, TD-TC-020513.step2.completion.json, TD-TC-020513.step3.timeout-reversal.json<br>TC-020525 → TD-TC-020525.step1.auth-only.json, TD-TC-020525.step2.completion.json, TD-TC-020525.step3.reversal.json<br>TC-020526 → TD-TC-020526.step1.auth-only.json, TD-TC-020526.step2.completion.json, TD-TC-020526.step3.timeout-reversal.json<br>TC-020538 → TD-TC-020538.step1.auth-only.json, TD-TC-020538.step2.completion.json, TD-TC-020538.step3.reversal.json<br>TC-020539 → TD-TC-020539.step1.auth-only.json, TD-TC-020539.step2.completion.json, TD-TC-020539.step3.timeout-reversal.json<br>TC-020551 → TD-TC-020551.step1.auth-only.json, TD-TC-020551.step2.completion.json, TD-TC-020551.step3.reversal.json<br>TC-020552 → TD-TC-020552.step1.auth-only.json, TD-TC-020552.step2.completion.json, TD-TC-020552.step3.timeout-reversal.json<br>TC-020563 → TD-TC-020563.step1.auth-only.json, TD-TC-020563.step2.completion.json, TD-TC-020563.step3.reversal.json<br>TC-020564 → TD-TC-020564.step1.auth-only.json, TD-TC-020564.step2.completion.json, TD-TC-020564.step3.timeout-reversal.json<br>TC-020593 → TD-TC-020593.step1.return.json, TD-TC-020593.step2.void-return.json<br>TC-020594 → TD-TC-020594.json<br>TC-020595 → TD-TC-020595.step1.return.json, TD-TC-020595.step2.void-return.json<br>TC-020596 → TD-TC-020596.step1.return.json, TD-TC-020596.step2.void-return.json<br>TC-020597 → TD-TC-020597.step1.return.json, TD-TC-020597.step2.void-return.json<br>TC-020598 → TD-TC-020598.step1.return.json, TD-TC-020598.step2.void-return.json, TD-TC-020598.step3.void-return.json<br>TC-020599 → TD-TC-020599.step1.return.json, TD-TC-020599.step2.void-return.json, TD-TC-020599.step3.totals.json<br>TC-020600 → TD-TC-020600.step1.return.json, TD-TC-020600.step2.totals.json<br>TC-020603 → TD-TC-020603.json<br>TC-020604 → TD-TC-020604.step1.return.json, TD-TC-020604.step2.void-return.json<br>TC-020605 → TD-TC-020605.step1.return.json, TD-TC-020605.step2.void-return.json<br>TC-020606 → TD-TC-020606.step1.return.json, TD-TC-020606.step2.void-return.json<br>TC-020607 → TD-TC-020607.step1.return.json, TD-TC-020607.step2.void-return.json, TD-TC-020607.step3.void-return.json<br>TC-020608 → TD-TC-020608.step1.return.json, TD-TC-020608.step2.void-return.json, TD-TC-020608.step3.totals.json<br>TC-020609 → TD-TC-020609.step1.return.json, TD-TC-020609.step2.totals.json<br>TC-020612 → TD-TC-020612.json<br>TC-020613 → TD-TC-020613.step1.return.json, TD-TC-020613.step2.void-return.json<br>TC-020614 → TD-TC-020614.step1.return.json, TD-TC-020614.step2.void-return.json<br>TC-020615 → TD-TC-020615.step1.return.json, TD-TC-020615.step2.void-return.json<br>TC-020616 → TD-TC-020616.step1.return.json, TD-TC-020616.step2.void-return.json, TD-TC-020616.step3.void-return.json<br>TC-020617 → TD-TC-020617.step1.return.json, TD-TC-020617.step2.void-return.json, TD-TC-020617.step3.totals.json<br>TC-020618 → TD-TC-020618.step1.return.json, TD-TC-020618.step2.totals.json<br>TC-020621 → TD-TC-020621.json<br>TC-020622 → TD-TC-020622.step1.return.json, TD-TC-020622.step2.void-return.json<br>TC-020623 → TD-TC-020623.step1.return.json, TD-TC-020623.step2.void-return.json<br>TC-020624 → TD-TC-020624.step1.return.json, TD-TC-020624.step2.void-return.json<br>TC-020625 → TD-TC-020625.step1.return.json, TD-TC-020625.step2.void-return.json, TD-TC-020625.step3.void-return.json<br>TC-020626 → TD-TC-020626.step1.return.json, TD-TC-020626.step2.void-return.json, TD-TC-020626.step3.totals.json<br>TC-020627 → TD-TC-020627.step1.return.json, TD-TC-020627.step2.totals.json<br>TC-020630 → TD-TC-020630.json<br>TC-020631 → TD-TC-020631.step1.return.json, TD-TC-020631.step2.void-return.json<br>TC-020632 → TD-TC-020632.step1.return.json, TD-TC-020632.step2.void-return.json<br>TC-020633 → TD-TC-020633.step1.return.json, TD-TC-020633.step2.void-return.json<br>TC-020634 → TD-TC-020634.step1.return.json, TD-TC-020634.step2.void-return.json, TD-TC-020634.step3.void-return.json<br>TC-020635 → TD-TC-020635.step1.return.json, TD-TC-020635.step2.void-return.json, TD-TC-020635.step3.totals.json<br>TC-020636 → TD-TC-020636.step1.return.json, TD-TC-020636.step2.totals.json<br>TC-020638 → TD-TC-020638.json<br>TC-020639 → TD-TC-020639.step1.return.json, TD-TC-020639.step2.void-return.json<br>TC-020640 → TD-TC-020640.step1.return.json, TD-TC-020640.step2.void-return.json<br>TC-020641 → TD-TC-020641.step1.return.json, TD-TC-020641.step2.void-return.json<br>TC-020642 → TD-TC-020642.step1.return.json, TD-TC-020642.step2.void-return.json, TD-TC-020642.step3.void-return.json<br>TC-020643 → TD-TC-020643.step1.return.json, TD-TC-020643.step2.void-return.json, TD-TC-020643.step3.totals.json<br>TC-020644 → TD-TC-020644.step1.return.json, TD-TC-020644.step2.totals.json<br>TC-020647 → TD-TC-020647.json<br>TC-020648 → TD-TC-020648.step1.account-verification.json, TD-TC-020648.step2.totals.json<br>TC-020651 → TD-TC-020651.json<br>TC-020652 → TD-TC-020652.step1.account-verification.json, TD-TC-020652.step2.totals.json<br>TC-020655 → TD-TC-020655.json<br>TC-020656 → TD-TC-020656.step1.account-verification.json, TD-TC-020656.step2.totals.json<br>TC-020659 → TD-TC-020659.json<br>TC-020660 → TD-TC-020660.step1.account-verification.json, TD-TC-020660.step2.totals.json<br>TC-020663 → TD-TC-020663.json<br>TC-020664 → TD-TC-020664.step1.account-verification.json, TD-TC-020664.step2.totals.json<br>TC-020666 → TD-TC-020666.json<br>TC-020667 → TD-TC-020667.step1.account-verification.json, TD-TC-020667.step2.totals.json<br>TC-020676 → TD-TC-020676.step1.purchase.json, TD-TC-020676.step2.reversal.json, TD-TC-020676.step3.reversal.json<br>TC-020679 → TD-TC-020679.step1.purchase.json, TD-TC-020679.step2.reversal.json, TD-TC-020679.step3.reversal.json<br>TC-020682 → TD-TC-020682.step1.purchase.json, TD-TC-020682.step2.reversal.json, TD-TC-020682.step3.reversal.json<br>TC-020685 → TD-TC-020685.step1.purchase.json, TD-TC-020685.step2.reversal.json, TD-TC-020685.step3.reversal.json<br>TC-020688 → TD-TC-020688.step1.purchase.json, TD-TC-020688.step2.reversal.json, TD-TC-020688.step3.reversal.json<br>TC-020700 → TD-TC-020700.json<br>TC-020701 → TD-TC-020701.json<br>TC-020702 → TD-TC-020702.json<br>TC-020703 → TD-TC-020703.json<br>TC-020704 → TD-TC-020704.json<br>TC-020712 → TD-TC-020712.json<br>TC-020718 → TD-TC-020718.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020281.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020300** (BR21_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-020300.step1.purchase.json`, `TD-TC-020300.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020300.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532887443970021`**<br>• **Card Discretionary Block Data** = **`27031017243633006210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`203001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020300.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532887443970021`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`203001`**<br>• **Approval Number** = **`L7HAIE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/texaco_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-020282 → TD-TC-020282.json<br>TC-020288 → TD-TC-020288.json<br>TC-020296 → TD-TC-020296.json<br>TC-020314 → TD-TC-020314.json<br>TC-020320 → TD-TC-020320.json<br>TC-020328 → TD-TC-020328.json<br>TC-020344 → TD-TC-020344.json<br>TC-020350 → TD-TC-020350.json<br>TC-020358 → TD-TC-020358.json<br>TC-020374 → TD-TC-020374.json<br>TC-020380 → TD-TC-020380.json<br>TC-020388 → TD-TC-020388.json<br>TC-020404 → TD-TC-020404.json<br>TC-020410 → TD-TC-020410.json<br>TC-020418 → TD-TC-020418.json<br>TC-020434 → TD-TC-020434.json<br>TC-020440 → TD-TC-020440.json<br>TC-020448 → TD-TC-020448.json<br>TC-020705 → TD-TC-020705.json<br>TC-020706 → TD-TC-020706.json<br>TC-020707 → TD-TC-020707.json<br>TC-020708 → TD-TC-020708.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020282** (BR21_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020282.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532353391425955`**<br>• **Card Discretionary Block Data** = **`31061017999859019910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`202821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/texaco_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-020299`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-020299.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `4ccc9ab2`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020299** (BR21_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-020299.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `8605; declared awaiting_client_value in the sidecar` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-020299.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; returned Appendix K table.**<br><br>Worklist main A7 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `9574d4c4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; returned Appendix K table.**<br><br>Worklist main A8 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `d395f3fb`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; returned Appendix K table.**<br><br>Worklist main A9 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `e74b4d8c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; returned Appendix K table.**<br><br>Worklist main A10 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `cad933ba`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; returned Appendix K table.**<br><br>Worklist main A11 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `f8f538a1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; returned Appendix K table.**<br><br>Worklist main A12 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `7759608c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; returned Appendix K table.**<br><br>Worklist main A13 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `63752352`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-020404.json (Texaco Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-020292`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-020292 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E has no Texaco entry (Texaco is only Appendix C authorizer 20), so the right code needs BUYPASS. The test is a negative Sequence Number test, so a second invalid field would also matter.<br><br>**Action:** BUYPASS-confirmed Appendix E card type for Texaco<br><br>**Recorded review:** `366f8bd5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020292** (BR21_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020292.step1.purchase.json`, `TD-TC-020292.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050 = Valero Energy Corporation)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-020292 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E has no Texaco entry (Texaco is only Appendix C authorizer 20), so the right code needs BUYPASS. The test is a negative Sequence Number test, so a second invalid field would also matter. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Appendix E card type for Texaco

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-020281`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened TD-TC-020281 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E has no Texaco entry (Texaco is only Appendix C authorizer 20), so the right code needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed Appendix E card type for Texaco<br><br>**Recorded review:** `15c7b0b8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020281** (BR21_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-020281.step1.purchase.json`, `TD-TC-020281.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050 = Valero Energy Corporation)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-020281 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E has no Texaco entry (Texaco is only Appendix C authorizer 20), so the right code needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Appendix E card type for Texaco

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-020293`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened both legs: a real different-terminal reversal test whose step 2 terminal is generated. The recorded BA/dev decision treats it as an environment value, so BUYPASS must supply the second terminal.<br><br>**Action:** A second terminal set up at BUYPASS<br><br>**Recorded review:** `724b22f1`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020293** (BR21_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-020293.step1.purchase.json`, `TD-TC-020293.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both legs: a real different-terminal reversal test whose step 2 terminal is generated. The recorded BA/dev decision treats it as an environment value, so BUYPASS must supply the second terminal. ⚠️<br><br>**Step 4: Action.** A second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-020573`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened both legs: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own SME_QUESTION says the spec does not state this completion code.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>**Recorded review:** `e40b723a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020573** (BR21_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020573.step1.moto-auth-only.json`, `TD-TC-020573.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own SME_QUESTION says the spec does not state this completion code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-020281`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup (30-11 precedent).<br><br>**Action:** One BUYPASS-confirmed reversal Response Code<br><br>**Recorded review:** `56cca3ea`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020281** (BR21_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-020281.step1.purchase.json`, `TD-TC-020281.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable codes 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup (30-11 precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed reversal Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-020404`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-020404.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `e4b27ddf`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020404** (BR21_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020404.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0231; Table 005 = 101 (stored credential)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-020404.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-020503`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: only a PR bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `4b623f7b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020503** (BR21_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-020503.step1.auth-only.json`, `TD-TC-020503.step2.completion.json`, `TD-TC-020503.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only PR bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: only a PR bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-020600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `144bafb5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/texaco_proprietary/Texaco_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020600** (BR21_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Texaco Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-020600.step1.return.json`, `TD-TC-020600.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `Count 00001; amount/grand total 00000000; sidecar says the negative representation is not stated` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
</tbody>
</table>
