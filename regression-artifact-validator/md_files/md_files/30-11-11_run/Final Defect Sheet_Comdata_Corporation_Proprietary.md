# Run Set 30-11-2026: Defect Sheet (Comdata Corporation Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-0851c32ed6`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `comdata_corporation_proprietary:main:20261130-222148-66be2c` (status `finalized`)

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

**Main:** [Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-23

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

24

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (10 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

24

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

1 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `comdata_corporation_proprietary@20261130-222148-66be2c`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-048425 → TD-TC-048425.step1.purchase.json, TD-TC-048425.step2.reversal.json<br>TC-048426 → TD-TC-048426.step1.purchase.json, TD-TC-048426.step2.reversal.json<br>TC-048427 → TD-TC-048427.step1.purchase.json, TD-TC-048427.step2.timeout-reversal.json<br>TC-048428 → TD-TC-048428.step1.purchase.json, TD-TC-048428.step2.timeout-reversal.json<br>TC-048433 → TD-TC-048433.step1.purchase.json, TD-TC-048433.step2.reversal.json<br>TC-048434 → TD-TC-048434.step1.purchase.json, TD-TC-048434.step2.timeout-reversal.json<br>TC-048435 → TD-TC-048435.step1.purchase.json, TD-TC-048435.step2.timeout-reversal.json, TD-TC-048435.step3.timeout-reversal.json<br>TC-048436 → TD-TC-048436.step1.purchase.json, TD-TC-048436.step2.timeout-reversal.json<br>TC-048437 → TD-TC-048437.step1.purchase.json, TD-TC-048437.step2.timeout-reversal.json<br>TC-048438 → TD-TC-048438.step1.purchase.json, TD-TC-048438.step2.timeout-reversal.json<br>TC-048439 → TD-TC-048439.step1.purchase.json, TD-TC-048439.step2.timeout-reversal.json, TD-TC-048439.step3.timeout-reversal.json, TD-TC-048439.step4.timeout-reversal.json<br>TC-048440 → TD-TC-048440.step1.purchase.json, TD-TC-048440.step2.reversal.json, TD-TC-048440.step3.totals.json<br>TC-048455 → TD-TC-048455.step1.purchase.json, TD-TC-048455.step2.reversal.json<br>TC-048456 → TD-TC-048456.step1.purchase.json, TD-TC-048456.step2.reversal.json<br>TC-048457 → TD-TC-048457.step1.purchase.json, TD-TC-048457.step2.timeout-reversal.json<br>TC-048458 → TD-TC-048458.step1.purchase.json, TD-TC-048458.step2.timeout-reversal.json<br>TC-048463 → TD-TC-048463.step1.purchase.json, TD-TC-048463.step2.reversal.json<br>TC-048464 → TD-TC-048464.step1.purchase.json, TD-TC-048464.step2.timeout-reversal.json<br>TC-048465 → TD-TC-048465.step1.purchase.json, TD-TC-048465.step2.timeout-reversal.json, TD-TC-048465.step3.timeout-reversal.json<br>TC-048466 → TD-TC-048466.step1.purchase.json, TD-TC-048466.step2.timeout-reversal.json<br>TC-048467 → TD-TC-048467.step1.purchase.json, TD-TC-048467.step2.timeout-reversal.json<br>TC-048468 → TD-TC-048468.step1.purchase.json, TD-TC-048468.step2.timeout-reversal.json<br>TC-048469 → TD-TC-048469.step1.purchase.json, TD-TC-048469.step2.timeout-reversal.json, TD-TC-048469.step3.timeout-reversal.json, TD-TC-048469.step4.timeout-reversal.json<br>TC-048470 → TD-TC-048470.step1.purchase.json, TD-TC-048470.step2.reversal.json, TD-TC-048470.step3.totals.json<br>TC-048485 → TD-TC-048485.step1.purchase.json, TD-TC-048485.step2.reversal.json<br>TC-048486 → TD-TC-048486.step1.purchase.json, TD-TC-048486.step2.reversal.json<br>TC-048487 → TD-TC-048487.step1.purchase.json, TD-TC-048487.step2.timeout-reversal.json<br>TC-048488 → TD-TC-048488.step1.purchase.json, TD-TC-048488.step2.timeout-reversal.json<br>TC-048491 → TD-TC-048491.step1.purchase.json, TD-TC-048491.step2.reversal.json<br>TC-048492 → TD-TC-048492.step1.purchase.json, TD-TC-048492.step2.timeout-reversal.json<br>TC-048493 → TD-TC-048493.step1.purchase.json, TD-TC-048493.step2.timeout-reversal.json, TD-TC-048493.step3.timeout-reversal.json<br>TC-048494 → TD-TC-048494.step1.purchase.json, TD-TC-048494.step2.timeout-reversal.json<br>TC-048495 → TD-TC-048495.step1.purchase.json, TD-TC-048495.step2.timeout-reversal.json<br>TC-048496 → TD-TC-048496.step1.purchase.json, TD-TC-048496.step2.timeout-reversal.json<br>TC-048497 → TD-TC-048497.step1.purchase.json, TD-TC-048497.step2.timeout-reversal.json, TD-TC-048497.step3.timeout-reversal.json, TD-TC-048497.step4.timeout-reversal.json<br>TC-048498 → TD-TC-048498.step1.purchase.json, TD-TC-048498.step2.reversal.json, TD-TC-048498.step3.totals.json<br>TC-048535 → TD-TC-048535.step1.moto-purchase.json, TD-TC-048535.step2.moto-reversal.json<br>TC-048537 → TD-TC-048537.step1.moto-purchase.json, TD-TC-048537.step2.moto-reversal.json<br>TC-048538 → TD-TC-048538.step1.moto-purchase.json, TD-TC-048538.step2.moto-reversal.json<br>TC-048539 → TD-TC-048539.step1.moto-purchase.json, TD-TC-048539.step2.timeout-reversal.json<br>TC-048540 → TD-TC-048540.step1.moto-purchase.json, TD-TC-048540.step2.timeout-reversal.json<br>TC-048542 → TD-TC-048542.step1.moto-purchase.json, TD-TC-048542.step2.moto-reversal.json<br>TC-048543 → TD-TC-048543.step1.moto-purchase.json, TD-TC-048543.step2.timeout-reversal.json<br>TC-048544 → TD-TC-048544.step1.moto-purchase.json, TD-TC-048544.step2.moto-reversal.json, TD-TC-048544.step3.moto-reversal.json<br>TC-048545 → TD-TC-048545.step1.moto-purchase.json, TD-TC-048545.step2.timeout-reversal.json, TD-TC-048545.step3.timeout-reversal.json<br>TC-048546 → TD-TC-048546.step1.moto-purchase.json, TD-TC-048546.step2.timeout-reversal.json<br>TC-048547 → TD-TC-048547.step1.moto-purchase.json, TD-TC-048547.step2.moto-reversal.json, TD-TC-048547.step3.totals.json<br>TC-048552 → TD-TC-048552.step1.moto-purchase.json, TD-TC-048552.step2.moto-reversal.json<br>TC-048553 → TD-TC-048553.step1.moto-purchase.json, TD-TC-048553.step2.moto-reversal.json<br>TC-048554 → TD-TC-048554.step1.moto-purchase.json, TD-TC-048554.step2.timeout-reversal.json<br>TC-048555 → TD-TC-048555.step1.moto-purchase.json, TD-TC-048555.step2.timeout-reversal.json<br>TC-048557 → TD-TC-048557.step1.moto-purchase.json, TD-TC-048557.step2.moto-reversal.json<br>TC-048558 → TD-TC-048558.step1.moto-purchase.json, TD-TC-048558.step2.timeout-reversal.json<br>TC-048559 → TD-TC-048559.step1.moto-purchase.json, TD-TC-048559.step2.moto-reversal.json, TD-TC-048559.step3.moto-reversal.json<br>TC-048560 → TD-TC-048560.step1.moto-purchase.json, TD-TC-048560.step2.timeout-reversal.json, TD-TC-048560.step3.timeout-reversal.json<br>TC-048561 → TD-TC-048561.step1.moto-purchase.json, TD-TC-048561.step2.timeout-reversal.json<br>TC-048562 → TD-TC-048562.step1.moto-purchase.json, TD-TC-048562.step2.moto-reversal.json, TD-TC-048562.step3.totals.json<br>TC-048596 → TD-TC-048596.step1.auth-only.json, TD-TC-048596.step2.completion.json, TD-TC-048596.step3.reversal.json<br>TC-048597 → TD-TC-048597.step1.auth-only.json, TD-TC-048597.step2.completion.json, TD-TC-048597.step3.timeout-reversal.json<br>TC-048609 → TD-TC-048609.step1.auth-only.json, TD-TC-048609.step2.completion.json, TD-TC-048609.step3.reversal.json<br>TC-048610 → TD-TC-048610.step1.auth-only.json, TD-TC-048610.step2.completion.json, TD-TC-048610.step3.timeout-reversal.json<br>TC-048622 → TD-TC-048622.step1.auth-only.json, TD-TC-048622.step2.completion.json, TD-TC-048622.step3.reversal.json<br>TC-048623 → TD-TC-048623.step1.auth-only.json, TD-TC-048623.step2.completion.json, TD-TC-048623.step3.timeout-reversal.json<br>TC-048684 → TD-TC-048684.step1.return.json, TD-TC-048684.step2.void-return.json<br>TC-048685 → TD-TC-048685.step1.return.json, TD-TC-048685.step2.void-return.json<br>TC-048686 → TD-TC-048686.step1.return.json, TD-TC-048686.step2.void-return.json<br>TC-048687 → TD-TC-048687.step1.return.json, TD-TC-048687.step2.void-return.json, TD-TC-048687.step3.void-return.json<br>TC-048688 → TD-TC-048688.step1.return.json, TD-TC-048688.step2.void-return.json, TD-TC-048688.step3.totals.json<br>TC-048693 → TD-TC-048693.step1.return.json, TD-TC-048693.step2.void-return.json<br>TC-048694 → TD-TC-048694.step1.return.json, TD-TC-048694.step2.void-return.json<br>TC-048695 → TD-TC-048695.step1.return.json, TD-TC-048695.step2.void-return.json<br>TC-048696 → TD-TC-048696.step1.return.json, TD-TC-048696.step2.void-return.json, TD-TC-048696.step3.void-return.json<br>TC-048697 → TD-TC-048697.step1.return.json, TD-TC-048697.step2.void-return.json, TD-TC-048697.step3.totals.json<br>TC-048702 → TD-TC-048702.step1.return.json, TD-TC-048702.step2.void-return.json<br>TC-048703 → TD-TC-048703.step1.return.json, TD-TC-048703.step2.void-return.json<br>TC-048704 → TD-TC-048704.step1.return.json, TD-TC-048704.step2.void-return.json<br>TC-048705 → TD-TC-048705.step1.return.json, TD-TC-048705.step2.void-return.json, TD-TC-048705.step3.void-return.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048753 → TD-TC-048753.step1.purchase.json, TD-TC-048753.step2.reversal.json, TD-TC-048753.step3.reversal.json<br>TC-048756 → TD-TC-048756.step1.purchase.json, TD-TC-048756.step2.reversal.json, TD-TC-048756.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-048425.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0528' (May 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2805'; the file repeats '0528', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2805 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048425** (BR89_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048425.step1.purchase.json`, `TD-TC-048425.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048425.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532420561376738`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`484251`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048425.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532420561376738`**<br>• **Card Discretionary Block Data** = **`0528`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`WBD1ZM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-048425.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0528' (May 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2805'; the file repeats '0528', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0528` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2805` - the expiry as YYMM (the original's MMYY `0528` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2805 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-048425.step2.reversal.json line 15](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048425.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-048574 → TD-TC-048574.step1.auth-only.json, TD-TC-048574.step2.completion.json, TD-TC-048574.step3.totals.json<br>TC-048575 → TD-TC-048575.step1.auth-only.json, TD-TC-048575.step2.totals.json<br>TC-048587 → TD-TC-048587.step1.auth-only.json, TD-TC-048587.step2.completion.json, TD-TC-048587.step3.totals.json<br>TC-048588 → TD-TC-048588.step1.auth-only.json, TD-TC-048588.step2.totals.json<br>TC-048600 → TD-TC-048600.step1.auth-only.json, TD-TC-048600.step2.completion.json, TD-TC-048600.step3.totals.json<br>TC-048601 → TD-TC-048601.step1.auth-only.json, TD-TC-048601.step2.totals.json<br>TC-048613 → TD-TC-048613.step1.auth-only.json, TD-TC-048613.step2.completion.json, TD-TC-048613.step3.totals.json<br>TC-048614 → TD-TC-048614.step1.auth-only.json, TD-TC-048614.step2.totals.json<br>TC-048626 → TD-TC-048626.step1.auth-only.json, TD-TC-048626.step2.completion.json, TD-TC-048626.step3.totals.json<br>TC-048627 → TD-TC-048627.step1.auth-only.json, TD-TC-048627.step2.totals.json<br>TC-048638 → TD-TC-048638.step1.auth-only.json, TD-TC-048638.step2.completion.json, TD-TC-048638.step3.totals.json<br>TC-048639 → TD-TC-048639.step1.auth-only.json, TD-TC-048639.step2.totals.json<br>TC-048647 → TD-TC-048647.step1.moto-auth-only.json, TD-TC-048647.step2.completion.json, TD-TC-048647.step3.totals.json<br>TC-048648 → TD-TC-048648.step1.moto-auth-only.json, TD-TC-048648.step2.totals.json<br>TC-048660 → TD-TC-048660.step1.moto-auth-only.json, TD-TC-048660.step2.completion.json, TD-TC-048660.step3.totals.json<br>TC-048661 → TD-TC-048661.step1.moto-auth-only.json, TD-TC-048661.step2.totals.json<br>TC-048670 → TD-TC-048670.step1.return.json, TD-TC-048670.step2.void-return.json, TD-TC-048670.step3.totals.json<br>TC-048679 → TD-TC-048679.step1.return.json, TD-TC-048679.step2.void-return.json, TD-TC-048679.step3.totals.json<br>TC-048688 → TD-TC-048688.step1.return.json, TD-TC-048688.step2.void-return.json, TD-TC-048688.step3.totals.json<br>TC-048697 → TD-TC-048697.step1.return.json, TD-TC-048697.step2.void-return.json, TD-TC-048697.step3.totals.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048714 → TD-TC-048714.step1.return.json, TD-TC-048714.step2.void-return.json, TD-TC-048714.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048574** (BR89_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048574.step1.auth-only.json`, `TD-TC-048574.step2.completion.json`, `TD-TC-048574.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048574.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5533379225735433`**<br>• **Card Discretionary Block Data** = **`30091012916492596310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`485741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048574.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533379225735433`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`485741`**<br>• **Approval Number** = **`4A8C9Q`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-048574.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7HS4FRJZ`**<br>• **Software Version** = **`UZFMMBZM`**<br>• **Firmware Version** = **`ADEM26ZL`**<br>• **Sequence Number** = **`485742`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-048574.step3.totals.json line 5](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048574.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-048364 → TD-TC-048364.step1.purchase.json, TD-TC-048364.step2.reversal.json<br>TC-048365 → TD-TC-048365.step1.purchase.json, TD-TC-048365.step2.timeout-reversal.json<br>TC-048366 → TD-TC-048366.step1.purchase.json, TD-TC-048366.step2.timeout-reversal.json<br>TC-048373 → TD-TC-048373.step1.purchase.json, TD-TC-048373.step2.timeout-reversal.json, TD-TC-048373.step3.timeout-reversal.json<br>TC-048374 → TD-TC-048374.step1.purchase.json, TD-TC-048374.step2.timeout-reversal.json<br>TC-048384 → TD-TC-048384.json<br>TC-048395 → TD-TC-048395.step1.purchase.json, TD-TC-048395.step2.reversal.json<br>TC-048396 → TD-TC-048396.step1.purchase.json, TD-TC-048396.step2.reversal.json<br>TC-048397 → TD-TC-048397.step1.purchase.json, TD-TC-048397.step2.timeout-reversal.json<br>TC-048398 → TD-TC-048398.step1.purchase.json, TD-TC-048398.step2.timeout-reversal.json<br>TC-048405 → TD-TC-048405.step1.purchase.json, TD-TC-048405.step2.timeout-reversal.json, TD-TC-048405.step3.timeout-reversal.json<br>TC-048406 → TD-TC-048406.step1.purchase.json, TD-TC-048406.step2.timeout-reversal.json<br>TC-048425 → TD-TC-048425.step1.purchase.json, TD-TC-048425.step2.reversal.json<br>TC-048426 → TD-TC-048426.step1.purchase.json, TD-TC-048426.step2.reversal.json<br>TC-048427 → TD-TC-048427.step1.purchase.json, TD-TC-048427.step2.timeout-reversal.json<br>TC-048428 → TD-TC-048428.step1.purchase.json, TD-TC-048428.step2.timeout-reversal.json<br>TC-048435 → TD-TC-048435.step1.purchase.json, TD-TC-048435.step2.timeout-reversal.json, TD-TC-048435.step3.timeout-reversal.json<br>TC-048436 → TD-TC-048436.step1.purchase.json, TD-TC-048436.step2.timeout-reversal.json<br>TC-048455 → TD-TC-048455.step1.purchase.json, TD-TC-048455.step2.reversal.json<br>TC-048456 → TD-TC-048456.step1.purchase.json, TD-TC-048456.step2.reversal.json<br>TC-048457 → TD-TC-048457.step1.purchase.json, TD-TC-048457.step2.timeout-reversal.json<br>TC-048458 → TD-TC-048458.step1.purchase.json, TD-TC-048458.step2.timeout-reversal.json<br>TC-048465 → TD-TC-048465.step1.purchase.json, TD-TC-048465.step2.timeout-reversal.json, TD-TC-048465.step3.timeout-reversal.json<br>TC-048466 → TD-TC-048466.step1.purchase.json, TD-TC-048466.step2.timeout-reversal.json<br>TC-048485 → TD-TC-048485.step1.purchase.json, TD-TC-048485.step2.reversal.json<br>TC-048486 → TD-TC-048486.step1.purchase.json, TD-TC-048486.step2.reversal.json<br>TC-048487 → TD-TC-048487.step1.purchase.json, TD-TC-048487.step2.timeout-reversal.json<br>TC-048488 → TD-TC-048488.step1.purchase.json, TD-TC-048488.step2.timeout-reversal.json<br>TC-048493 → TD-TC-048493.step1.purchase.json, TD-TC-048493.step2.timeout-reversal.json, TD-TC-048493.step3.timeout-reversal.json<br>TC-048494 → TD-TC-048494.step1.purchase.json, TD-TC-048494.step2.timeout-reversal.json<br>TC-048515 → TD-TC-048515.step1.purchase.json, TD-TC-048515.step2.reversal.json<br>TC-048516 → TD-TC-048516.step1.purchase.json, TD-TC-048516.step2.reversal.json<br>TC-048517 → TD-TC-048517.step1.purchase.json, TD-TC-048517.step2.timeout-reversal.json<br>TC-048518 → TD-TC-048518.step1.purchase.json, TD-TC-048518.step2.timeout-reversal.json<br>TC-048525 → TD-TC-048525.step1.purchase.json, TD-TC-048525.step2.timeout-reversal.json, TD-TC-048525.step3.timeout-reversal.json<br>TC-048526 → TD-TC-048526.step1.purchase.json, TD-TC-048526.step2.timeout-reversal.json<br>TC-048537 → TD-TC-048537.step1.moto-purchase.json, TD-TC-048537.step2.moto-reversal.json<br>TC-048538 → TD-TC-048538.step1.moto-purchase.json, TD-TC-048538.step2.moto-reversal.json<br>TC-048539 → TD-TC-048539.step1.moto-purchase.json, TD-TC-048539.step2.timeout-reversal.json<br>TC-048540 → TD-TC-048540.step1.moto-purchase.json, TD-TC-048540.step2.timeout-reversal.json<br>TC-048544 → TD-TC-048544.step1.moto-purchase.json, TD-TC-048544.step2.moto-reversal.json, TD-TC-048544.step3.moto-reversal.json<br>TC-048545 → TD-TC-048545.step1.moto-purchase.json, TD-TC-048545.step2.timeout-reversal.json, TD-TC-048545.step3.timeout-reversal.json<br>TC-048552 → TD-TC-048552.step1.moto-purchase.json, TD-TC-048552.step2.moto-reversal.json<br>TC-048553 → TD-TC-048553.step1.moto-purchase.json, TD-TC-048553.step2.moto-reversal.json<br>TC-048554 → TD-TC-048554.step1.moto-purchase.json, TD-TC-048554.step2.timeout-reversal.json<br>TC-048555 → TD-TC-048555.step1.moto-purchase.json, TD-TC-048555.step2.timeout-reversal.json<br>TC-048559 → TD-TC-048559.step1.moto-purchase.json, TD-TC-048559.step2.moto-reversal.json, TD-TC-048559.step3.moto-reversal.json<br>TC-048560 → TD-TC-048560.step1.moto-purchase.json, TD-TC-048560.step2.timeout-reversal.json, TD-TC-048560.step3.timeout-reversal.json<br>TC-048567 → TD-TC-048567.step1.auth-only.json, TD-TC-048567.step2.completion.json<br>TC-048568 → TD-TC-048568.step1.auth-only.json, TD-TC-048568.step2.completion.json<br>TC-048577 → TD-TC-048577.step1.auth-only.json, TD-TC-048577.step2.completion.json<br>TC-048580 → TD-TC-048580.step1.auth-only.json, TD-TC-048580.step2.completion.json<br>TC-048581 → TD-TC-048581.step1.auth-only.json, TD-TC-048581.step2.completion.json<br>TC-048590 → TD-TC-048590.step1.auth-only.json, TD-TC-048590.step2.completion.json<br>TC-048593 → TD-TC-048593.step1.auth-only.json, TD-TC-048593.step2.completion.json<br>TC-048594 → TD-TC-048594.step1.auth-only.json, TD-TC-048594.step2.completion.json<br>TC-048603 → TD-TC-048603.step1.auth-only.json, TD-TC-048603.step2.completion.json<br>TC-048606 → TD-TC-048606.step1.auth-only.json, TD-TC-048606.step2.completion.json<br>TC-048607 → TD-TC-048607.step1.auth-only.json, TD-TC-048607.step2.completion.json<br>TC-048616 → TD-TC-048616.step1.auth-only.json, TD-TC-048616.step2.completion.json<br>TC-048619 → TD-TC-048619.step1.auth-only.json, TD-TC-048619.step2.completion.json<br>TC-048620 → TD-TC-048620.step1.auth-only.json, TD-TC-048620.step2.completion.json<br>TC-048628 → TD-TC-048628.step1.auth-only.json, TD-TC-048628.step2.completion.json<br>TC-048631 → TD-TC-048631.step1.auth-only.json, TD-TC-048631.step2.completion.json<br>TC-048632 → TD-TC-048632.step1.auth-only.json, TD-TC-048632.step2.completion.json<br>TC-048641 → TD-TC-048641.step1.auth-only.json, TD-TC-048641.step2.completion.json<br>TC-048644 → TD-TC-048644.step1.moto-auth-only.json, TD-TC-048644.step2.completion.json<br>TC-048645 → TD-TC-048645.step1.moto-auth-only.json, TD-TC-048645.step2.completion.json<br>TC-048650 → TD-TC-048650.step1.moto-auth-only.json, TD-TC-048650.step2.completion.json<br>TC-048652 → TD-TC-048652.json<br>TC-048653 → TD-TC-048653.json<br>TC-048654 → TD-TC-048654.json<br>TC-048655 → TD-TC-048655.json<br>TC-048657 → TD-TC-048657.step1.moto-auth-only.json, TD-TC-048657.step2.completion.json<br>TC-048658 → TD-TC-048658.step1.moto-auth-only.json, TD-TC-048658.step2.completion.json<br>TC-048662 → TD-TC-048662.step1.moto-auth-only.json, TD-TC-048662.step2.completion.json<br>TC-048666 → TD-TC-048666.step1.return.json, TD-TC-048666.step2.void-return.json<br>TC-048667 → TD-TC-048667.step1.return.json, TD-TC-048667.step2.void-return.json<br>TC-048669 → TD-TC-048669.step1.return.json, TD-TC-048669.step2.void-return.json, TD-TC-048669.step3.void-return.json<br>TC-048675 → TD-TC-048675.step1.return.json, TD-TC-048675.step2.void-return.json<br>TC-048676 → TD-TC-048676.step1.return.json, TD-TC-048676.step2.void-return.json<br>TC-048678 → TD-TC-048678.step1.return.json, TD-TC-048678.step2.void-return.json, TD-TC-048678.step3.void-return.json<br>TC-048684 → TD-TC-048684.step1.return.json, TD-TC-048684.step2.void-return.json<br>TC-048685 → TD-TC-048685.step1.return.json, TD-TC-048685.step2.void-return.json<br>TC-048687 → TD-TC-048687.step1.return.json, TD-TC-048687.step2.void-return.json, TD-TC-048687.step3.void-return.json<br>TC-048693 → TD-TC-048693.step1.return.json, TD-TC-048693.step2.void-return.json<br>TC-048694 → TD-TC-048694.step1.return.json, TD-TC-048694.step2.void-return.json<br>TC-048696 → TD-TC-048696.step1.return.json, TD-TC-048696.step2.void-return.json, TD-TC-048696.step3.void-return.json<br>TC-048702 → TD-TC-048702.step1.return.json, TD-TC-048702.step2.void-return.json<br>TC-048703 → TD-TC-048703.step1.return.json, TD-TC-048703.step2.void-return.json<br>TC-048705 → TD-TC-048705.step1.return.json, TD-TC-048705.step2.void-return.json, TD-TC-048705.step3.void-return.json<br>TC-048710 → TD-TC-048710.step1.return.json, TD-TC-048710.step2.void-return.json<br>TC-048711 → TD-TC-048711.step1.return.json, TD-TC-048711.step2.void-return.json<br>TC-048713 → TD-TC-048713.step1.return.json, TD-TC-048713.step2.void-return.json, TD-TC-048713.step3.void-return.json<br>TC-048747 → TD-TC-048747.step1.purchase.json, TD-TC-048747.step2.reversal.json, TD-TC-048747.step3.reversal.json<br>TC-048750 → TD-TC-048750.step1.purchase.json, TD-TC-048750.step2.reversal.json, TD-TC-048750.step3.reversal.json<br>TC-048753 → TD-TC-048753.step1.purchase.json, TD-TC-048753.step2.reversal.json, TD-TC-048753.step3.reversal.json<br>TC-048756 → TD-TC-048756.step1.purchase.json, TD-TC-048756.step2.reversal.json, TD-TC-048756.step3.reversal.json<br>TC-048759 → TD-TC-048759.step1.purchase.json, TD-TC-048759.step2.reversal.json, TD-TC-048759.step3.reversal.json<br>TC-048776 → TD-TC-048776.json<br>TC-048777 → TD-TC-048777.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-048363.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048364** (BR89_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048364.step1.purchase.json`, `TD-TC-048364.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048364.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5567523712917900`**<br>• **Card Discretionary Block Data** = **`32061017979809107410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048364.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567523712917900`**<br>• **Card Discretionary Block Data** = **`3206`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483641`**<br>• **Approval Number** = **`6EEJRU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-048364.step1.purchase.json line 10](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048364.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-048485 → TD-TC-048485.step1.purchase.json, TD-TC-048485.step2.reversal.json<br>TC-048486 → TD-TC-048486.step1.purchase.json, TD-TC-048486.step2.reversal.json<br>TC-048487 → TD-TC-048487.step1.purchase.json, TD-TC-048487.step2.timeout-reversal.json<br>TC-048488 → TD-TC-048488.step1.purchase.json, TD-TC-048488.step2.timeout-reversal.json<br>TC-048493 → TD-TC-048493.step1.purchase.json, TD-TC-048493.step2.timeout-reversal.json, TD-TC-048493.step3.timeout-reversal.json<br>TC-048494 → TD-TC-048494.step1.purchase.json, TD-TC-048494.step2.timeout-reversal.json<br>TC-048552 → TD-TC-048552.step1.moto-purchase.json, TD-TC-048552.step2.moto-reversal.json<br>TC-048553 → TD-TC-048553.step1.moto-purchase.json, TD-TC-048553.step2.moto-reversal.json<br>TC-048554 → TD-TC-048554.step1.moto-purchase.json, TD-TC-048554.step2.timeout-reversal.json<br>TC-048555 → TD-TC-048555.step1.moto-purchase.json, TD-TC-048555.step2.timeout-reversal.json<br>TC-048559 → TD-TC-048559.step1.moto-purchase.json, TD-TC-048559.step2.moto-reversal.json, TD-TC-048559.step3.moto-reversal.json<br>TC-048560 → TD-TC-048560.step1.moto-purchase.json, TD-TC-048560.step2.timeout-reversal.json, TD-TC-048560.step3.timeout-reversal.json<br>TC-048619 → TD-TC-048619.step1.auth-only.json, TD-TC-048619.step2.completion.json<br>TC-048620 → TD-TC-048620.step1.auth-only.json, TD-TC-048620.step2.completion.json<br>TC-048628 → TD-TC-048628.step1.auth-only.json, TD-TC-048628.step2.completion.json<br>TC-048657 → TD-TC-048657.step1.moto-auth-only.json, TD-TC-048657.step2.completion.json<br>TC-048658 → TD-TC-048658.step1.moto-auth-only.json, TD-TC-048658.step2.completion.json<br>TC-048662 → TD-TC-048662.step1.moto-auth-only.json, TD-TC-048662.step2.completion.json<br>TC-048702 → TD-TC-048702.step1.return.json, TD-TC-048702.step2.void-return.json<br>TC-048703 → TD-TC-048703.step1.return.json, TD-TC-048703.step2.void-return.json<br>TC-048705 → TD-TC-048705.step1.return.json, TD-TC-048705.step2.void-return.json, TD-TC-048705.step3.void-return.json<br>TC-048776 → TD-TC-048776.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048485** (BR89_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048485.step1.purchase.json`, `TD-TC-048485.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048485.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532813825421912`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`484851`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-048485.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532813825421912`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`CXZVIY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-048485.step1.purchase.json line 27](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048485.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-048776 → TD-TC-048776.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048776** (BR89_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-048776.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5533215285471198`**<br>• **Card Discretionary Block Data** = **`0430`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-048776.json line 27](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048776.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-048778 → TD-TC-048778.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048778** (BR89_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-048778.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5561534098852682`**<br>• **Card Discretionary Block Data** = **`31011015006557645310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`487781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-048778.json line 24](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048778.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-048353 → TD-TC-048353.json<br>TC-048354 → TD-TC-048354.json<br>TC-048355 → TD-TC-048355.json<br>TC-048356 → TD-TC-048356.json<br>TC-048357 → TD-TC-048357.json<br>TC-048359 → TD-TC-048359.json<br>TC-048360 → TD-TC-048360.json<br>TC-048361 → TD-TC-048361.json<br>TC-048362 → TD-TC-048362.json<br>TC-048367 → TD-TC-048367.json<br>TC-048369 → TD-TC-048369.json<br>TC-048370 → TD-TC-048370.json<br>TC-048371 → TD-TC-048371.step1.purchase.json, TD-TC-048371.step2.reversal.json<br>TC-048372 → TD-TC-048372.step1.purchase.json, TD-TC-048372.step2.timeout-reversal.json<br>TC-048375 → TD-TC-048375.step1.purchase.json, TD-TC-048375.step2.timeout-reversal.json<br>TC-048376 → TD-TC-048376.step1.purchase.json, TD-TC-048376.step2.timeout-reversal.json<br>TC-048377 → TD-TC-048377.step1.purchase.json, TD-TC-048377.step2.timeout-reversal.json, TD-TC-048377.step3.timeout-reversal.json, TD-TC-048377.step4.timeout-reversal.json<br>TC-048378 → TD-TC-048378.step1.purchase.json, TD-TC-048378.step2.reversal.json, TD-TC-048378.step3.totals.json<br>TC-048379 → TD-TC-048379.step1.purchase.json, TD-TC-048379.step2.totals.json<br>TC-048380 → TD-TC-048380.json<br>TC-048381 → TD-TC-048381.json<br>TC-048383 → TD-TC-048383.json<br>TC-048385 → TD-TC-048385.json<br>TC-048386 → TD-TC-048386.json<br>TC-048387 → TD-TC-048387.json<br>TC-048388 → TD-TC-048388.json<br>TC-048389 → TD-TC-048389.json<br>TC-048391 → TD-TC-048391.json<br>TC-048392 → TD-TC-048392.json<br>TC-048393 → TD-TC-048393.json<br>TC-048394 → TD-TC-048394.json<br>TC-048399 → TD-TC-048399.json<br>TC-048401 → TD-TC-048401.json<br>TC-048402 → TD-TC-048402.json<br>TC-048403 → TD-TC-048403.step1.purchase.json, TD-TC-048403.step2.reversal.json<br>TC-048404 → TD-TC-048404.step1.purchase.json, TD-TC-048404.step2.timeout-reversal.json<br>TC-048407 → TD-TC-048407.step1.purchase.json, TD-TC-048407.step2.timeout-reversal.json<br>TC-048408 → TD-TC-048408.step1.purchase.json, TD-TC-048408.step2.timeout-reversal.json<br>TC-048409 → TD-TC-048409.step1.purchase.json, TD-TC-048409.step2.timeout-reversal.json, TD-TC-048409.step3.timeout-reversal.json, TD-TC-048409.step4.timeout-reversal.json<br>TC-048410 → TD-TC-048410.step1.purchase.json, TD-TC-048410.step2.reversal.json, TD-TC-048410.step3.totals.json<br>TC-048411 → TD-TC-048411.step1.purchase.json, TD-TC-048411.step2.totals.json<br>TC-048412 → TD-TC-048412.json<br>TC-048413 → TD-TC-048413.json<br>TC-048415 → TD-TC-048415.json<br>TC-048416 → TD-TC-048416.json<br>TC-048417 → TD-TC-048417.json<br>TC-048418 → TD-TC-048418.json<br>TC-048419 → TD-TC-048419.json<br>TC-048421 → TD-TC-048421.json<br>TC-048422 → TD-TC-048422.json<br>TC-048423 → TD-TC-048423.json<br>TC-048424 → TD-TC-048424.json<br>TC-048429 → TD-TC-048429.json<br>TC-048431 → TD-TC-048431.json<br>TC-048432 → TD-TC-048432.json<br>TC-048433 → TD-TC-048433.step1.purchase.json, TD-TC-048433.step2.reversal.json<br>TC-048434 → TD-TC-048434.step1.purchase.json, TD-TC-048434.step2.timeout-reversal.json<br>TC-048437 → TD-TC-048437.step1.purchase.json, TD-TC-048437.step2.timeout-reversal.json<br>TC-048438 → TD-TC-048438.step1.purchase.json, TD-TC-048438.step2.timeout-reversal.json<br>TC-048439 → TD-TC-048439.step1.purchase.json, TD-TC-048439.step2.timeout-reversal.json, TD-TC-048439.step3.timeout-reversal.json, TD-TC-048439.step4.timeout-reversal.json<br>TC-048440 → TD-TC-048440.step1.purchase.json, TD-TC-048440.step2.reversal.json, TD-TC-048440.step3.totals.json<br>TC-048441 → TD-TC-048441.step1.purchase.json, TD-TC-048441.step2.totals.json<br>TC-048442 → TD-TC-048442.json<br>TC-048443 → TD-TC-048443.json<br>TC-048445 → TD-TC-048445.json<br>TC-048446 → TD-TC-048446.json<br>TC-048447 → TD-TC-048447.json<br>TC-048448 → TD-TC-048448.json<br>TC-048449 → TD-TC-048449.json<br>TC-048451 → TD-TC-048451.json<br>TC-048452 → TD-TC-048452.json<br>TC-048453 → TD-TC-048453.json<br>TC-048454 → TD-TC-048454.json<br>TC-048459 → TD-TC-048459.json<br>TC-048461 → TD-TC-048461.json<br>TC-048462 → TD-TC-048462.json<br>TC-048463 → TD-TC-048463.step1.purchase.json, TD-TC-048463.step2.reversal.json<br>TC-048464 → TD-TC-048464.step1.purchase.json, TD-TC-048464.step2.timeout-reversal.json<br>TC-048467 → TD-TC-048467.step1.purchase.json, TD-TC-048467.step2.timeout-reversal.json<br>TC-048468 → TD-TC-048468.step1.purchase.json, TD-TC-048468.step2.timeout-reversal.json<br>TC-048469 → TD-TC-048469.step1.purchase.json, TD-TC-048469.step2.timeout-reversal.json, TD-TC-048469.step3.timeout-reversal.json, TD-TC-048469.step4.timeout-reversal.json<br>TC-048470 → TD-TC-048470.step1.purchase.json, TD-TC-048470.step2.reversal.json, TD-TC-048470.step3.totals.json<br>TC-048471 → TD-TC-048471.step1.purchase.json, TD-TC-048471.step2.totals.json<br>TC-048472 → TD-TC-048472.json<br>TC-048473 → TD-TC-048473.json<br>TC-048475 → TD-TC-048475.json<br>TC-048476 → TD-TC-048476.json<br>TC-048477 → TD-TC-048477.json<br>TC-048478 → TD-TC-048478.json<br>TC-048479 → TD-TC-048479.json<br>TC-048481 → TD-TC-048481.json<br>TC-048482 → TD-TC-048482.json<br>TC-048483 → TD-TC-048483.json<br>TC-048484 → TD-TC-048484.json<br>TC-048489 → TD-TC-048489.json<br>TC-048490 → TD-TC-048490.json<br>TC-048491 → TD-TC-048491.step1.purchase.json, TD-TC-048491.step2.reversal.json<br>TC-048492 → TD-TC-048492.step1.purchase.json, TD-TC-048492.step2.timeout-reversal.json<br>TC-048495 → TD-TC-048495.step1.purchase.json, TD-TC-048495.step2.timeout-reversal.json<br>TC-048496 → TD-TC-048496.step1.purchase.json, TD-TC-048496.step2.timeout-reversal.json<br>TC-048497 → TD-TC-048497.step1.purchase.json, TD-TC-048497.step2.timeout-reversal.json, TD-TC-048497.step3.timeout-reversal.json, TD-TC-048497.step4.timeout-reversal.json<br>TC-048498 → TD-TC-048498.step1.purchase.json, TD-TC-048498.step2.reversal.json, TD-TC-048498.step3.totals.json<br>TC-048499 → TD-TC-048499.step1.purchase.json, TD-TC-048499.step2.totals.json<br>TC-048500 → TD-TC-048500.json<br>TC-048501 → TD-TC-048501.json<br>TC-048504 → TD-TC-048504.json<br>TC-048505 → TD-TC-048505.json<br>TC-048506 → TD-TC-048506.json<br>TC-048507 → TD-TC-048507.json<br>TC-048508 → TD-TC-048508.json<br>TC-048509 → TD-TC-048509.json<br>TC-048511 → TD-TC-048511.json<br>TC-048512 → TD-TC-048512.json<br>TC-048513 → TD-TC-048513.json<br>TC-048514 → TD-TC-048514.json<br>TC-048519 → TD-TC-048519.json<br>TC-048521 → TD-TC-048521.json<br>TC-048522 → TD-TC-048522.json<br>TC-048523 → TD-TC-048523.step1.purchase.json, TD-TC-048523.step2.reversal.json<br>TC-048524 → TD-TC-048524.step1.purchase.json, TD-TC-048524.step2.timeout-reversal.json<br>TC-048527 → TD-TC-048527.step1.purchase.json, TD-TC-048527.step2.timeout-reversal.json<br>TC-048528 → TD-TC-048528.step1.purchase.json, TD-TC-048528.step2.timeout-reversal.json<br>TC-048529 → TD-TC-048529.step1.purchase.json, TD-TC-048529.step2.timeout-reversal.json, TD-TC-048529.step3.timeout-reversal.json, TD-TC-048529.step4.timeout-reversal.json<br>TC-048530 → TD-TC-048530.step1.purchase.json, TD-TC-048530.step2.reversal.json, TD-TC-048530.step3.totals.json<br>TC-048531 → TD-TC-048531.step1.purchase.json, TD-TC-048531.step2.totals.json<br>TC-048532 → TD-TC-048532.json<br>TC-048533 → TD-TC-048533.json<br>TC-048535 → TD-TC-048535.step1.moto-purchase.json, TD-TC-048535.step2.moto-reversal.json<br>TC-048536 → TD-TC-048536.json<br>TC-048541 → TD-TC-048541.json<br>TC-048542 → TD-TC-048542.step1.moto-purchase.json, TD-TC-048542.step2.moto-reversal.json<br>TC-048543 → TD-TC-048543.step1.moto-purchase.json, TD-TC-048543.step2.timeout-reversal.json<br>TC-048546 → TD-TC-048546.step1.moto-purchase.json, TD-TC-048546.step2.timeout-reversal.json<br>TC-048547 → TD-TC-048547.step1.moto-purchase.json, TD-TC-048547.step2.moto-reversal.json, TD-TC-048547.step3.totals.json<br>TC-048548 → TD-TC-048548.step1.moto-purchase.json, TD-TC-048548.step2.totals.json<br>TC-048551 → TD-TC-048551.json<br>TC-048556 → TD-TC-048556.json<br>TC-048557 → TD-TC-048557.step1.moto-purchase.json, TD-TC-048557.step2.moto-reversal.json<br>TC-048558 → TD-TC-048558.step1.moto-purchase.json, TD-TC-048558.step2.timeout-reversal.json<br>TC-048561 → TD-TC-048561.step1.moto-purchase.json, TD-TC-048561.step2.timeout-reversal.json<br>TC-048562 → TD-TC-048562.step1.moto-purchase.json, TD-TC-048562.step2.moto-reversal.json, TD-TC-048562.step3.totals.json<br>TC-048563 → TD-TC-048563.step1.moto-purchase.json, TD-TC-048563.step2.totals.json<br>TC-048565 → TD-TC-048565.step1.auth-only.json, TD-TC-048565.step2.completion.json<br>TC-048566 → TD-TC-048566.json<br>TC-048569 → TD-TC-048569.step1.auth-only.json, TD-TC-048569.step2.completion.json<br>TC-048570 → TD-TC-048570.step1.auth-only.json, TD-TC-048570.step2.completion.json, TD-TC-048570.step3.reversal.json<br>TC-048571 → TD-TC-048571.step1.auth-only.json, TD-TC-048571.step2.completion.json, TD-TC-048571.step3.timeout-reversal.json<br>TC-048572 → TD-TC-048572.step1.auth-only.json, TD-TC-048572.step2.completion.json<br>TC-048573 → TD-TC-048573.step1.auth-only.json, TD-TC-048573.step2.completion.json<br>TC-048574 → TD-TC-048574.step1.auth-only.json, TD-TC-048574.step2.completion.json, TD-TC-048574.step3.totals.json<br>TC-048575 → TD-TC-048575.step1.auth-only.json, TD-TC-048575.step2.totals.json<br>TC-048579 → TD-TC-048579.json<br>TC-048582 → TD-TC-048582.step1.auth-only.json, TD-TC-048582.step2.completion.json<br>TC-048583 → TD-TC-048583.step1.auth-only.json, TD-TC-048583.step2.completion.json, TD-TC-048583.step3.reversal.json<br>TC-048584 → TD-TC-048584.step1.auth-only.json, TD-TC-048584.step2.completion.json, TD-TC-048584.step3.timeout-reversal.json<br>TC-048585 → TD-TC-048585.step1.auth-only.json, TD-TC-048585.step2.completion.json<br>TC-048586 → TD-TC-048586.step1.auth-only.json, TD-TC-048586.step2.completion.json<br>TC-048587 → TD-TC-048587.step1.auth-only.json, TD-TC-048587.step2.completion.json, TD-TC-048587.step3.totals.json<br>TC-048588 → TD-TC-048588.step1.auth-only.json, TD-TC-048588.step2.totals.json<br>TC-048592 → TD-TC-048592.json<br>TC-048595 → TD-TC-048595.step1.auth-only.json, TD-TC-048595.step2.completion.json<br>TC-048596 → TD-TC-048596.step1.auth-only.json, TD-TC-048596.step2.completion.json, TD-TC-048596.step3.reversal.json<br>TC-048597 → TD-TC-048597.step1.auth-only.json, TD-TC-048597.step2.completion.json, TD-TC-048597.step3.timeout-reversal.json<br>TC-048598 → TD-TC-048598.step1.auth-only.json, TD-TC-048598.step2.completion.json<br>TC-048599 → TD-TC-048599.step1.auth-only.json, TD-TC-048599.step2.completion.json<br>TC-048600 → TD-TC-048600.step1.auth-only.json, TD-TC-048600.step2.completion.json, TD-TC-048600.step3.totals.json<br>TC-048601 → TD-TC-048601.step1.auth-only.json, TD-TC-048601.step2.totals.json<br>TC-048605 → TD-TC-048605.json<br>TC-048608 → TD-TC-048608.step1.auth-only.json, TD-TC-048608.step2.completion.json<br>TC-048609 → TD-TC-048609.step1.auth-only.json, TD-TC-048609.step2.completion.json, TD-TC-048609.step3.reversal.json<br>TC-048610 → TD-TC-048610.step1.auth-only.json, TD-TC-048610.step2.completion.json, TD-TC-048610.step3.timeout-reversal.json<br>TC-048611 → TD-TC-048611.step1.auth-only.json, TD-TC-048611.step2.completion.json<br>TC-048612 → TD-TC-048612.step1.auth-only.json, TD-TC-048612.step2.completion.json<br>TC-048613 → TD-TC-048613.step1.auth-only.json, TD-TC-048613.step2.completion.json, TD-TC-048613.step3.totals.json<br>TC-048614 → TD-TC-048614.step1.auth-only.json, TD-TC-048614.step2.totals.json<br>TC-048618 → TD-TC-048618.json<br>TC-048621 → TD-TC-048621.step1.auth-only.json, TD-TC-048621.step2.completion.json<br>TC-048622 → TD-TC-048622.step1.auth-only.json, TD-TC-048622.step2.completion.json, TD-TC-048622.step3.reversal.json<br>TC-048623 → TD-TC-048623.step1.auth-only.json, TD-TC-048623.step2.completion.json, TD-TC-048623.step3.timeout-reversal.json<br>TC-048624 → TD-TC-048624.step1.auth-only.json, TD-TC-048624.step2.completion.json<br>TC-048625 → TD-TC-048625.step1.auth-only.json, TD-TC-048625.step2.completion.json<br>TC-048626 → TD-TC-048626.step1.auth-only.json, TD-TC-048626.step2.completion.json, TD-TC-048626.step3.totals.json<br>TC-048627 → TD-TC-048627.step1.auth-only.json, TD-TC-048627.step2.totals.json<br>TC-048630 → TD-TC-048630.json<br>TC-048633 → TD-TC-048633.step1.auth-only.json, TD-TC-048633.step2.completion.json<br>TC-048634 → TD-TC-048634.step1.auth-only.json, TD-TC-048634.step2.completion.json, TD-TC-048634.step3.reversal.json<br>TC-048635 → TD-TC-048635.step1.auth-only.json, TD-TC-048635.step2.completion.json, TD-TC-048635.step3.timeout-reversal.json<br>TC-048636 → TD-TC-048636.step1.auth-only.json, TD-TC-048636.step2.completion.json<br>TC-048637 → TD-TC-048637.step1.auth-only.json, TD-TC-048637.step2.completion.json<br>TC-048638 → TD-TC-048638.step1.auth-only.json, TD-TC-048638.step2.completion.json, TD-TC-048638.step3.totals.json<br>TC-048639 → TD-TC-048639.step1.auth-only.json, TD-TC-048639.step2.totals.json<br>TC-048643 → TD-TC-048643.json<br>TC-048646 → TD-TC-048646.step1.moto-auth-only.json, TD-TC-048646.step2.completion.json<br>TC-048647 → TD-TC-048647.step1.moto-auth-only.json, TD-TC-048647.step2.completion.json, TD-TC-048647.step3.totals.json<br>TC-048648 → TD-TC-048648.step1.moto-auth-only.json, TD-TC-048648.step2.totals.json<br>TC-048656 → TD-TC-048656.json<br>TC-048659 → TD-TC-048659.step1.moto-auth-only.json, TD-TC-048659.step2.completion.json<br>TC-048660 → TD-TC-048660.step1.moto-auth-only.json, TD-TC-048660.step2.completion.json, TD-TC-048660.step3.totals.json<br>TC-048661 → TD-TC-048661.step1.moto-auth-only.json, TD-TC-048661.step2.totals.json<br>TC-048664 → TD-TC-048664.step1.return.json, TD-TC-048664.step2.void-return.json<br>TC-048665 → TD-TC-048665.json<br>TC-048668 → TD-TC-048668.step1.return.json, TD-TC-048668.step2.void-return.json<br>TC-048670 → TD-TC-048670.step1.return.json, TD-TC-048670.step2.void-return.json, TD-TC-048670.step3.totals.json<br>TC-048671 → TD-TC-048671.step1.return.json, TD-TC-048671.step2.totals.json<br>TC-048674 → TD-TC-048674.json<br>TC-048677 → TD-TC-048677.step1.return.json, TD-TC-048677.step2.void-return.json<br>TC-048679 → TD-TC-048679.step1.return.json, TD-TC-048679.step2.void-return.json, TD-TC-048679.step3.totals.json<br>TC-048680 → TD-TC-048680.step1.return.json, TD-TC-048680.step2.totals.json<br>TC-048683 → TD-TC-048683.json<br>TC-048686 → TD-TC-048686.step1.return.json, TD-TC-048686.step2.void-return.json<br>TC-048688 → TD-TC-048688.step1.return.json, TD-TC-048688.step2.void-return.json, TD-TC-048688.step3.totals.json<br>TC-048689 → TD-TC-048689.step1.return.json, TD-TC-048689.step2.totals.json<br>TC-048692 → TD-TC-048692.json<br>TC-048695 → TD-TC-048695.step1.return.json, TD-TC-048695.step2.void-return.json<br>TC-048697 → TD-TC-048697.step1.return.json, TD-TC-048697.step2.void-return.json, TD-TC-048697.step3.totals.json<br>TC-048698 → TD-TC-048698.step1.return.json, TD-TC-048698.step2.totals.json<br>TC-048701 → TD-TC-048701.json<br>TC-048704 → TD-TC-048704.step1.return.json, TD-TC-048704.step2.void-return.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048707 → TD-TC-048707.step1.return.json, TD-TC-048707.step2.totals.json<br>TC-048709 → TD-TC-048709.json<br>TC-048712 → TD-TC-048712.step1.return.json, TD-TC-048712.step2.void-return.json<br>TC-048714 → TD-TC-048714.step1.return.json, TD-TC-048714.step2.void-return.json, TD-TC-048714.step3.totals.json<br>TC-048715 → TD-TC-048715.step1.return.json, TD-TC-048715.step2.totals.json<br>TC-048718 → TD-TC-048718.json<br>TC-048719 → TD-TC-048719.step1.account-verification.json, TD-TC-048719.step2.totals.json<br>TC-048722 → TD-TC-048722.json<br>TC-048723 → TD-TC-048723.step1.account-verification.json, TD-TC-048723.step2.totals.json<br>TC-048726 → TD-TC-048726.json<br>TC-048727 → TD-TC-048727.step1.account-verification.json, TD-TC-048727.step2.totals.json<br>TC-048730 → TD-TC-048730.json<br>TC-048731 → TD-TC-048731.step1.account-verification.json, TD-TC-048731.step2.totals.json<br>TC-048734 → TD-TC-048734.json<br>TC-048735 → TD-TC-048735.step1.account-verification.json, TD-TC-048735.step2.totals.json<br>TC-048737 → TD-TC-048737.json<br>TC-048738 → TD-TC-048738.step1.account-verification.json, TD-TC-048738.step2.totals.json<br>TC-048741 → TD-TC-048741.json<br>TC-048742 → TD-TC-048742.json<br>TC-048743 → TD-TC-048743.json<br>TC-048744 → TD-TC-048744.json<br>TC-048745 → TD-TC-048745.json<br>TC-048746 → TD-TC-048746.json<br>TC-048749 → TD-TC-048749.json<br>TC-048752 → TD-TC-048752.json<br>TC-048755 → TD-TC-048755.json<br>TC-048758 → TD-TC-048758.json<br>TC-048761 → TD-TC-048761.json<br>TC-048763 → TD-TC-048763.json<br>TC-048765 → TD-TC-048765.json<br>TC-048767 → TD-TC-048767.json<br>TC-048769 → TD-TC-048769.json<br>TC-048771 → TD-TC-048771.json<br>TC-048772 → TD-TC-048772.json<br>TC-048773 → TD-TC-048773.json<br>TC-048774 → TD-TC-048774.json<br>TC-048775 → TD-TC-048775.json<br>TC-048782 → TD-TC-048782.json<br>TC-048783 → TD-TC-048783.json<br>TC-048784 → TD-TC-048784.json<br>TC-048785 → TD-TC-048785.json<br>TC-048786 → TD-TC-048786.json<br>TC-048787 → TD-TC-048787.json<br>TC-048788 → TD-TC-048788.json<br>TC-048789 → TD-TC-048789.json<br>TC-048790 → TD-TC-048790.json<br>TC-048791 → TD-TC-048791.json<br>TC-048792 → TD-TC-048792.json<br>TC-048793 → TD-TC-048793.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-048352.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048353** (BR89_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048353.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5560981902791443`**<br>• **Card Discretionary Block Data** = **`30121010311610837710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-048353.json line 10](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048353.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-048475 → TD-TC-048475.json<br>TC-048476 → TD-TC-048476.json<br>TC-048477 → TD-TC-048477.json<br>TC-048478 → TD-TC-048478.json<br>TC-048479 → TD-TC-048479.json<br>TC-048481 → TD-TC-048481.json<br>TC-048482 → TD-TC-048482.json<br>TC-048483 → TD-TC-048483.json<br>TC-048484 → TD-TC-048484.json<br>TC-048489 → TD-TC-048489.json<br>TC-048490 → TD-TC-048490.json<br>TC-048491 → TD-TC-048491.step1.purchase.json, TD-TC-048491.step2.reversal.json<br>TC-048492 → TD-TC-048492.step1.purchase.json, TD-TC-048492.step2.timeout-reversal.json<br>TC-048495 → TD-TC-048495.step1.purchase.json, TD-TC-048495.step2.timeout-reversal.json<br>TC-048496 → TD-TC-048496.step1.purchase.json, TD-TC-048496.step2.timeout-reversal.json<br>TC-048497 → TD-TC-048497.step1.purchase.json, TD-TC-048497.step2.timeout-reversal.json, TD-TC-048497.step3.timeout-reversal.json, TD-TC-048497.step4.timeout-reversal.json<br>TC-048498 → TD-TC-048498.step1.purchase.json, TD-TC-048498.step2.reversal.json, TD-TC-048498.step3.totals.json<br>TC-048499 → TD-TC-048499.step1.purchase.json, TD-TC-048499.step2.totals.json<br>TC-048500 → TD-TC-048500.json<br>TC-048501 → TD-TC-048501.json<br>TC-048504 → TD-TC-048504.json<br>TC-048551 → TD-TC-048551.json<br>TC-048556 → TD-TC-048556.json<br>TC-048557 → TD-TC-048557.step1.moto-purchase.json, TD-TC-048557.step2.moto-reversal.json<br>TC-048558 → TD-TC-048558.step1.moto-purchase.json, TD-TC-048558.step2.timeout-reversal.json<br>TC-048561 → TD-TC-048561.step1.moto-purchase.json, TD-TC-048561.step2.timeout-reversal.json<br>TC-048562 → TD-TC-048562.step1.moto-purchase.json, TD-TC-048562.step2.moto-reversal.json, TD-TC-048562.step3.totals.json<br>TC-048563 → TD-TC-048563.step1.moto-purchase.json, TD-TC-048563.step2.totals.json<br>TC-048618 → TD-TC-048618.json<br>TC-048621 → TD-TC-048621.step1.auth-only.json, TD-TC-048621.step2.completion.json<br>TC-048622 → TD-TC-048622.step1.auth-only.json, TD-TC-048622.step2.completion.json, TD-TC-048622.step3.reversal.json<br>TC-048623 → TD-TC-048623.step1.auth-only.json, TD-TC-048623.step2.completion.json, TD-TC-048623.step3.timeout-reversal.json<br>TC-048624 → TD-TC-048624.step1.auth-only.json, TD-TC-048624.step2.completion.json<br>TC-048625 → TD-TC-048625.step1.auth-only.json, TD-TC-048625.step2.completion.json<br>TC-048626 → TD-TC-048626.step1.auth-only.json, TD-TC-048626.step2.completion.json, TD-TC-048626.step3.totals.json<br>TC-048627 → TD-TC-048627.step1.auth-only.json, TD-TC-048627.step2.totals.json<br>TC-048656 → TD-TC-048656.json<br>TC-048659 → TD-TC-048659.step1.moto-auth-only.json, TD-TC-048659.step2.completion.json<br>TC-048660 → TD-TC-048660.step1.moto-auth-only.json, TD-TC-048660.step2.completion.json, TD-TC-048660.step3.totals.json<br>TC-048661 → TD-TC-048661.step1.moto-auth-only.json, TD-TC-048661.step2.totals.json<br>TC-048701 → TD-TC-048701.json<br>TC-048704 → TD-TC-048704.step1.return.json, TD-TC-048704.step2.void-return.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048707 → TD-TC-048707.step1.return.json, TD-TC-048707.step2.totals.json<br>TC-048734 → TD-TC-048734.json<br>TC-048735 → TD-TC-048735.step1.account-verification.json, TD-TC-048735.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048475** (BR89_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048475.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560892363504789`**<br>• **Card Discretionary Block Data** = **`0128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`484751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-048475.json line 27](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048475.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-048379 → TD-TC-048379.step1.purchase.json, TD-TC-048379.step2.totals.json<br>TC-048411 → TD-TC-048411.step1.purchase.json, TD-TC-048411.step2.totals.json<br>TC-048441 → TD-TC-048441.step1.purchase.json, TD-TC-048441.step2.totals.json<br>TC-048471 → TD-TC-048471.step1.purchase.json, TD-TC-048471.step2.totals.json<br>TC-048499 → TD-TC-048499.step1.purchase.json, TD-TC-048499.step2.totals.json<br>TC-048531 → TD-TC-048531.step1.purchase.json, TD-TC-048531.step2.totals.json<br>TC-048548 → TD-TC-048548.step1.moto-purchase.json, TD-TC-048548.step2.totals.json<br>TC-048563 → TD-TC-048563.step1.moto-purchase.json, TD-TC-048563.step2.totals.json<br>TC-048574 → TD-TC-048574.step1.auth-only.json, TD-TC-048574.step2.completion.json, TD-TC-048574.step3.totals.json<br>TC-048575 → TD-TC-048575.step1.auth-only.json, TD-TC-048575.step2.totals.json<br>TC-048587 → TD-TC-048587.step1.auth-only.json, TD-TC-048587.step2.completion.json, TD-TC-048587.step3.totals.json<br>TC-048588 → TD-TC-048588.step1.auth-only.json, TD-TC-048588.step2.totals.json<br>TC-048600 → TD-TC-048600.step1.auth-only.json, TD-TC-048600.step2.completion.json, TD-TC-048600.step3.totals.json<br>TC-048601 → TD-TC-048601.step1.auth-only.json, TD-TC-048601.step2.totals.json<br>TC-048613 → TD-TC-048613.step1.auth-only.json, TD-TC-048613.step2.completion.json, TD-TC-048613.step3.totals.json<br>TC-048614 → TD-TC-048614.step1.auth-only.json, TD-TC-048614.step2.totals.json<br>TC-048626 → TD-TC-048626.step1.auth-only.json, TD-TC-048626.step2.completion.json, TD-TC-048626.step3.totals.json<br>TC-048627 → TD-TC-048627.step1.auth-only.json, TD-TC-048627.step2.totals.json<br>TC-048638 → TD-TC-048638.step1.auth-only.json, TD-TC-048638.step2.completion.json, TD-TC-048638.step3.totals.json<br>TC-048639 → TD-TC-048639.step1.auth-only.json, TD-TC-048639.step2.totals.json<br>TC-048647 → TD-TC-048647.step1.moto-auth-only.json, TD-TC-048647.step2.completion.json, TD-TC-048647.step3.totals.json<br>TC-048648 → TD-TC-048648.step1.moto-auth-only.json, TD-TC-048648.step2.totals.json<br>TC-048660 → TD-TC-048660.step1.moto-auth-only.json, TD-TC-048660.step2.completion.json, TD-TC-048660.step3.totals.json<br>TC-048661 → TD-TC-048661.step1.moto-auth-only.json, TD-TC-048661.step2.totals.json<br>TC-048670 → TD-TC-048670.step1.return.json, TD-TC-048670.step2.void-return.json, TD-TC-048670.step3.totals.json<br>TC-048671 → TD-TC-048671.step1.return.json, TD-TC-048671.step2.totals.json<br>TC-048679 → TD-TC-048679.step1.return.json, TD-TC-048679.step2.void-return.json, TD-TC-048679.step3.totals.json<br>TC-048680 → TD-TC-048680.step1.return.json, TD-TC-048680.step2.totals.json<br>TC-048688 → TD-TC-048688.step1.return.json, TD-TC-048688.step2.void-return.json, TD-TC-048688.step3.totals.json<br>TC-048689 → TD-TC-048689.step1.return.json, TD-TC-048689.step2.totals.json<br>TC-048697 → TD-TC-048697.step1.return.json, TD-TC-048697.step2.void-return.json, TD-TC-048697.step3.totals.json<br>TC-048698 → TD-TC-048698.step1.return.json, TD-TC-048698.step2.totals.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048707 → TD-TC-048707.step1.return.json, TD-TC-048707.step2.totals.json<br>TC-048714 → TD-TC-048714.step1.return.json, TD-TC-048714.step2.void-return.json, TD-TC-048714.step3.totals.json<br>TC-048715 → TD-TC-048715.step1.return.json, TD-TC-048715.step2.totals.json<br>TC-048719 → TD-TC-048719.step1.account-verification.json, TD-TC-048719.step2.totals.json<br>TC-048723 → TD-TC-048723.step1.account-verification.json, TD-TC-048723.step2.totals.json<br>TC-048727 → TD-TC-048727.step1.account-verification.json, TD-TC-048727.step2.totals.json<br>TC-048731 → TD-TC-048731.step1.account-verification.json, TD-TC-048731.step2.totals.json<br>TC-048735 → TD-TC-048735.step1.account-verification.json, TD-TC-048735.step2.totals.json<br>TC-048738 → TD-TC-048738.step1.account-verification.json, TD-TC-048738.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048379** (BR89_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-048379.step1.purchase.json`, `TD-TC-048379.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048379.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5565252523440413`**<br>• **Card Discretionary Block Data** = **`28021013307024490710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483791`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048379.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`OMBQDRNA`**<br>• **Software Version** = **`4ZJ0UY4W`**<br>• **Firmware Version** = **`3SLZVL4E`**<br>• **Sequence Number** = **`483792`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-048379.step2.totals.json line 20](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048379.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-048383 → TD-TC-048383.json<br>TC-048783 → TD-TC-048783.json<br>TC-048789 → TD-TC-048789.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048383** (BR89_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-048383.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560857535835734`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-048383.json line 23](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_data/TD-TC-048383.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-048371 → TD-TC-048371.step1.purchase.json, TD-TC-048371.step2.reversal.json<br>TC-048372 → TD-TC-048372.step1.purchase.json, TD-TC-048372.step2.timeout-reversal.json<br>TC-048373 → TD-TC-048373.step1.purchase.json, TD-TC-048373.step2.timeout-reversal.json, TD-TC-048373.step3.timeout-reversal.json<br>TC-048375 → TD-TC-048375.step1.purchase.json, TD-TC-048375.step2.timeout-reversal.json<br>TC-048376 → TD-TC-048376.step1.purchase.json, TD-TC-048376.step2.timeout-reversal.json<br>TC-048377 → TD-TC-048377.step1.purchase.json, TD-TC-048377.step2.timeout-reversal.json, TD-TC-048377.step3.timeout-reversal.json, TD-TC-048377.step4.timeout-reversal.json<br>TC-048378 → TD-TC-048378.step1.purchase.json, TD-TC-048378.step2.reversal.json, TD-TC-048378.step3.totals.json<br>TC-048383 → TD-TC-048383.json<br>TC-048403 → TD-TC-048403.step1.purchase.json, TD-TC-048403.step2.reversal.json<br>TC-048404 → TD-TC-048404.step1.purchase.json, TD-TC-048404.step2.timeout-reversal.json<br>TC-048405 → TD-TC-048405.step1.purchase.json, TD-TC-048405.step2.timeout-reversal.json, TD-TC-048405.step3.timeout-reversal.json<br>TC-048407 → TD-TC-048407.step1.purchase.json, TD-TC-048407.step2.timeout-reversal.json<br>TC-048408 → TD-TC-048408.step1.purchase.json, TD-TC-048408.step2.timeout-reversal.json<br>TC-048409 → TD-TC-048409.step1.purchase.json, TD-TC-048409.step2.timeout-reversal.json, TD-TC-048409.step3.timeout-reversal.json, TD-TC-048409.step4.timeout-reversal.json<br>TC-048410 → TD-TC-048410.step1.purchase.json, TD-TC-048410.step2.reversal.json, TD-TC-048410.step3.totals.json<br>TC-048433 → TD-TC-048433.step1.purchase.json, TD-TC-048433.step2.reversal.json<br>TC-048434 → TD-TC-048434.step1.purchase.json, TD-TC-048434.step2.timeout-reversal.json<br>TC-048435 → TD-TC-048435.step1.purchase.json, TD-TC-048435.step2.timeout-reversal.json, TD-TC-048435.step3.timeout-reversal.json<br>TC-048437 → TD-TC-048437.step1.purchase.json, TD-TC-048437.step2.timeout-reversal.json<br>TC-048438 → TD-TC-048438.step1.purchase.json, TD-TC-048438.step2.timeout-reversal.json<br>TC-048439 → TD-TC-048439.step1.purchase.json, TD-TC-048439.step2.timeout-reversal.json, TD-TC-048439.step3.timeout-reversal.json, TD-TC-048439.step4.timeout-reversal.json<br>TC-048440 → TD-TC-048440.step1.purchase.json, TD-TC-048440.step2.reversal.json, TD-TC-048440.step3.totals.json<br>TC-048463 → TD-TC-048463.step1.purchase.json, TD-TC-048463.step2.reversal.json<br>TC-048464 → TD-TC-048464.step1.purchase.json, TD-TC-048464.step2.timeout-reversal.json<br>TC-048465 → TD-TC-048465.step1.purchase.json, TD-TC-048465.step2.timeout-reversal.json, TD-TC-048465.step3.timeout-reversal.json<br>TC-048467 → TD-TC-048467.step1.purchase.json, TD-TC-048467.step2.timeout-reversal.json<br>TC-048468 → TD-TC-048468.step1.purchase.json, TD-TC-048468.step2.timeout-reversal.json<br>TC-048469 → TD-TC-048469.step1.purchase.json, TD-TC-048469.step2.timeout-reversal.json, TD-TC-048469.step3.timeout-reversal.json, TD-TC-048469.step4.timeout-reversal.json<br>TC-048470 → TD-TC-048470.step1.purchase.json, TD-TC-048470.step2.reversal.json, TD-TC-048470.step3.totals.json<br>TC-048491 → TD-TC-048491.step1.purchase.json, TD-TC-048491.step2.reversal.json<br>TC-048492 → TD-TC-048492.step1.purchase.json, TD-TC-048492.step2.timeout-reversal.json<br>TC-048493 → TD-TC-048493.step1.purchase.json, TD-TC-048493.step2.timeout-reversal.json, TD-TC-048493.step3.timeout-reversal.json<br>TC-048495 → TD-TC-048495.step1.purchase.json, TD-TC-048495.step2.timeout-reversal.json<br>TC-048496 → TD-TC-048496.step1.purchase.json, TD-TC-048496.step2.timeout-reversal.json<br>TC-048497 → TD-TC-048497.step1.purchase.json, TD-TC-048497.step2.timeout-reversal.json, TD-TC-048497.step3.timeout-reversal.json, TD-TC-048497.step4.timeout-reversal.json<br>TC-048498 → TD-TC-048498.step1.purchase.json, TD-TC-048498.step2.reversal.json, TD-TC-048498.step3.totals.json<br>TC-048523 → TD-TC-048523.step1.purchase.json, TD-TC-048523.step2.reversal.json<br>TC-048524 → TD-TC-048524.step1.purchase.json, TD-TC-048524.step2.timeout-reversal.json<br>TC-048525 → TD-TC-048525.step1.purchase.json, TD-TC-048525.step2.timeout-reversal.json, TD-TC-048525.step3.timeout-reversal.json<br>TC-048527 → TD-TC-048527.step1.purchase.json, TD-TC-048527.step2.timeout-reversal.json<br>TC-048528 → TD-TC-048528.step1.purchase.json, TD-TC-048528.step2.timeout-reversal.json<br>TC-048529 → TD-TC-048529.step1.purchase.json, TD-TC-048529.step2.timeout-reversal.json, TD-TC-048529.step3.timeout-reversal.json, TD-TC-048529.step4.timeout-reversal.json<br>TC-048530 → TD-TC-048530.step1.purchase.json, TD-TC-048530.step2.reversal.json, TD-TC-048530.step3.totals.json<br>TC-048535 → TD-TC-048535.step1.moto-purchase.json, TD-TC-048535.step2.moto-reversal.json<br>TC-048542 → TD-TC-048542.step1.moto-purchase.json, TD-TC-048542.step2.moto-reversal.json<br>TC-048543 → TD-TC-048543.step1.moto-purchase.json, TD-TC-048543.step2.timeout-reversal.json<br>TC-048544 → TD-TC-048544.step1.moto-purchase.json, TD-TC-048544.step2.moto-reversal.json, TD-TC-048544.step3.moto-reversal.json<br>TC-048545 → TD-TC-048545.step1.moto-purchase.json, TD-TC-048545.step2.timeout-reversal.json, TD-TC-048545.step3.timeout-reversal.json<br>TC-048546 → TD-TC-048546.step1.moto-purchase.json, TD-TC-048546.step2.timeout-reversal.json<br>TC-048547 → TD-TC-048547.step1.moto-purchase.json, TD-TC-048547.step2.moto-reversal.json, TD-TC-048547.step3.totals.json<br>TC-048557 → TD-TC-048557.step1.moto-purchase.json, TD-TC-048557.step2.moto-reversal.json<br>TC-048558 → TD-TC-048558.step1.moto-purchase.json, TD-TC-048558.step2.timeout-reversal.json<br>TC-048559 → TD-TC-048559.step1.moto-purchase.json, TD-TC-048559.step2.moto-reversal.json, TD-TC-048559.step3.moto-reversal.json<br>TC-048560 → TD-TC-048560.step1.moto-purchase.json, TD-TC-048560.step2.timeout-reversal.json, TD-TC-048560.step3.timeout-reversal.json<br>TC-048561 → TD-TC-048561.step1.moto-purchase.json, TD-TC-048561.step2.timeout-reversal.json<br>TC-048562 → TD-TC-048562.step1.moto-purchase.json, TD-TC-048562.step2.moto-reversal.json, TD-TC-048562.step3.totals.json<br>TC-048570 → TD-TC-048570.step1.auth-only.json, TD-TC-048570.step2.completion.json, TD-TC-048570.step3.reversal.json<br>TC-048571 → TD-TC-048571.step1.auth-only.json, TD-TC-048571.step2.completion.json, TD-TC-048571.step3.timeout-reversal.json<br>TC-048583 → TD-TC-048583.step1.auth-only.json, TD-TC-048583.step2.completion.json, TD-TC-048583.step3.reversal.json<br>TC-048584 → TD-TC-048584.step1.auth-only.json, TD-TC-048584.step2.completion.json, TD-TC-048584.step3.timeout-reversal.json<br>TC-048596 → TD-TC-048596.step1.auth-only.json, TD-TC-048596.step2.completion.json, TD-TC-048596.step3.reversal.json<br>TC-048597 → TD-TC-048597.step1.auth-only.json, TD-TC-048597.step2.completion.json, TD-TC-048597.step3.timeout-reversal.json<br>TC-048609 → TD-TC-048609.step1.auth-only.json, TD-TC-048609.step2.completion.json, TD-TC-048609.step3.reversal.json<br>TC-048610 → TD-TC-048610.step1.auth-only.json, TD-TC-048610.step2.completion.json, TD-TC-048610.step3.timeout-reversal.json<br>TC-048622 → TD-TC-048622.step1.auth-only.json, TD-TC-048622.step2.completion.json, TD-TC-048622.step3.reversal.json<br>TC-048623 → TD-TC-048623.step1.auth-only.json, TD-TC-048623.step2.completion.json, TD-TC-048623.step3.timeout-reversal.json<br>TC-048634 → TD-TC-048634.step1.auth-only.json, TD-TC-048634.step2.completion.json, TD-TC-048634.step3.reversal.json<br>TC-048635 → TD-TC-048635.step1.auth-only.json, TD-TC-048635.step2.completion.json, TD-TC-048635.step3.timeout-reversal.json<br>TC-048664 → TD-TC-048664.step1.return.json, TD-TC-048664.step2.void-return.json<br>TC-048665 → TD-TC-048665.json<br>TC-048666 → TD-TC-048666.step1.return.json, TD-TC-048666.step2.void-return.json<br>TC-048667 → TD-TC-048667.step1.return.json, TD-TC-048667.step2.void-return.json<br>TC-048668 → TD-TC-048668.step1.return.json, TD-TC-048668.step2.void-return.json<br>TC-048669 → TD-TC-048669.step1.return.json, TD-TC-048669.step2.void-return.json, TD-TC-048669.step3.void-return.json<br>TC-048670 → TD-TC-048670.step1.return.json, TD-TC-048670.step2.void-return.json, TD-TC-048670.step3.totals.json<br>TC-048671 → TD-TC-048671.step1.return.json, TD-TC-048671.step2.totals.json<br>TC-048674 → TD-TC-048674.json<br>TC-048675 → TD-TC-048675.step1.return.json, TD-TC-048675.step2.void-return.json<br>TC-048676 → TD-TC-048676.step1.return.json, TD-TC-048676.step2.void-return.json<br>TC-048677 → TD-TC-048677.step1.return.json, TD-TC-048677.step2.void-return.json<br>TC-048678 → TD-TC-048678.step1.return.json, TD-TC-048678.step2.void-return.json, TD-TC-048678.step3.void-return.json<br>TC-048679 → TD-TC-048679.step1.return.json, TD-TC-048679.step2.void-return.json, TD-TC-048679.step3.totals.json<br>TC-048680 → TD-TC-048680.step1.return.json, TD-TC-048680.step2.totals.json<br>TC-048683 → TD-TC-048683.json<br>TC-048684 → TD-TC-048684.step1.return.json, TD-TC-048684.step2.void-return.json<br>TC-048685 → TD-TC-048685.step1.return.json, TD-TC-048685.step2.void-return.json<br>TC-048686 → TD-TC-048686.step1.return.json, TD-TC-048686.step2.void-return.json<br>TC-048687 → TD-TC-048687.step1.return.json, TD-TC-048687.step2.void-return.json, TD-TC-048687.step3.void-return.json<br>TC-048688 → TD-TC-048688.step1.return.json, TD-TC-048688.step2.void-return.json, TD-TC-048688.step3.totals.json<br>TC-048689 → TD-TC-048689.step1.return.json, TD-TC-048689.step2.totals.json<br>TC-048692 → TD-TC-048692.json<br>TC-048693 → TD-TC-048693.step1.return.json, TD-TC-048693.step2.void-return.json<br>TC-048694 → TD-TC-048694.step1.return.json, TD-TC-048694.step2.void-return.json<br>TC-048695 → TD-TC-048695.step1.return.json, TD-TC-048695.step2.void-return.json<br>TC-048696 → TD-TC-048696.step1.return.json, TD-TC-048696.step2.void-return.json, TD-TC-048696.step3.void-return.json<br>TC-048697 → TD-TC-048697.step1.return.json, TD-TC-048697.step2.void-return.json, TD-TC-048697.step3.totals.json<br>TC-048698 → TD-TC-048698.step1.return.json, TD-TC-048698.step2.totals.json<br>TC-048701 → TD-TC-048701.json<br>TC-048702 → TD-TC-048702.step1.return.json, TD-TC-048702.step2.void-return.json<br>TC-048703 → TD-TC-048703.step1.return.json, TD-TC-048703.step2.void-return.json<br>TC-048704 → TD-TC-048704.step1.return.json, TD-TC-048704.step2.void-return.json<br>TC-048705 → TD-TC-048705.step1.return.json, TD-TC-048705.step2.void-return.json, TD-TC-048705.step3.void-return.json<br>TC-048706 → TD-TC-048706.step1.return.json, TD-TC-048706.step2.void-return.json, TD-TC-048706.step3.totals.json<br>TC-048707 → TD-TC-048707.step1.return.json, TD-TC-048707.step2.totals.json<br>TC-048709 → TD-TC-048709.json<br>TC-048710 → TD-TC-048710.step1.return.json, TD-TC-048710.step2.void-return.json<br>TC-048711 → TD-TC-048711.step1.return.json, TD-TC-048711.step2.void-return.json<br>TC-048712 → TD-TC-048712.step1.return.json, TD-TC-048712.step2.void-return.json<br>TC-048713 → TD-TC-048713.step1.return.json, TD-TC-048713.step2.void-return.json, TD-TC-048713.step3.void-return.json<br>TC-048714 → TD-TC-048714.step1.return.json, TD-TC-048714.step2.void-return.json, TD-TC-048714.step3.totals.json<br>TC-048715 → TD-TC-048715.step1.return.json, TD-TC-048715.step2.totals.json<br>TC-048718 → TD-TC-048718.json<br>TC-048719 → TD-TC-048719.step1.account-verification.json, TD-TC-048719.step2.totals.json<br>TC-048722 → TD-TC-048722.json<br>TC-048723 → TD-TC-048723.step1.account-verification.json, TD-TC-048723.step2.totals.json<br>TC-048726 → TD-TC-048726.json<br>TC-048727 → TD-TC-048727.step1.account-verification.json, TD-TC-048727.step2.totals.json<br>TC-048730 → TD-TC-048730.json<br>TC-048731 → TD-TC-048731.step1.account-verification.json, TD-TC-048731.step2.totals.json<br>TC-048734 → TD-TC-048734.json<br>TC-048735 → TD-TC-048735.step1.account-verification.json, TD-TC-048735.step2.totals.json<br>TC-048737 → TD-TC-048737.json<br>TC-048738 → TD-TC-048738.step1.account-verification.json, TD-TC-048738.step2.totals.json<br>TC-048747 → TD-TC-048747.step1.purchase.json, TD-TC-048747.step2.reversal.json, TD-TC-048747.step3.reversal.json<br>TC-048750 → TD-TC-048750.step1.purchase.json, TD-TC-048750.step2.reversal.json, TD-TC-048750.step3.reversal.json<br>TC-048753 → TD-TC-048753.step1.purchase.json, TD-TC-048753.step2.reversal.json, TD-TC-048753.step3.reversal.json<br>TC-048756 → TD-TC-048756.step1.purchase.json, TD-TC-048756.step2.reversal.json, TD-TC-048756.step3.reversal.json<br>TC-048759 → TD-TC-048759.step1.purchase.json, TD-TC-048759.step2.reversal.json, TD-TC-048759.step3.reversal.json<br>TC-048771 → TD-TC-048771.json<br>TC-048772 → TD-TC-048772.json<br>TC-048773 → TD-TC-048773.json<br>TC-048774 → TD-TC-048774.json<br>TC-048775 → TD-TC-048775.json<br>TC-048783 → TD-TC-048783.json<br>TC-048789 → TD-TC-048789.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-048352.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048371** (BR89_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-048371.step1.purchase.json`, `TD-TC-048371.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048371.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532411205061570`**<br>• **Card Discretionary Block Data** = **`31041015437473110310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-048371.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532411205061570`**<br>• **Card Discretionary Block Data** = **`3104`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483711`**<br>• **Approval Number** = **`ZTBPCU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-048353 → TD-TC-048353.json<br>TC-048359 → TD-TC-048359.json<br>TC-048367 → TD-TC-048367.json<br>TC-048385 → TD-TC-048385.json<br>TC-048391 → TD-TC-048391.json<br>TC-048399 → TD-TC-048399.json<br>TC-048415 → TD-TC-048415.json<br>TC-048421 → TD-TC-048421.json<br>TC-048429 → TD-TC-048429.json<br>TC-048445 → TD-TC-048445.json<br>TC-048451 → TD-TC-048451.json<br>TC-048459 → TD-TC-048459.json<br>TC-048475 → TD-TC-048475.json<br>TC-048481 → TD-TC-048481.json<br>TC-048489 → TD-TC-048489.json<br>TC-048505 → TD-TC-048505.json<br>TC-048511 → TD-TC-048511.json<br>TC-048519 → TD-TC-048519.json<br>TC-048776 → TD-TC-048776.json<br>TC-048777 → TD-TC-048777.json<br>TC-048778 → TD-TC-048778.json<br>TC-048779 → TD-TC-048779.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048353** (BR89_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048353.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560981902791443`**<br>• **Card Discretionary Block Data** = **`30121010311610837710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/comdata_corporation_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-048370`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A1 (30-11): Opened TC-048370/048402/048432: each is a single request with a provisional Table 082 value (open item: client test data); a single original cannot show uniqueness per terminal or retention across a series.<br><br>**Action:** unique per original and repeated on subsequent IA transactions<br><br>**Recorded review:** `016f7b6b`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048370** (BR89_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-048370.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `0533 / 0953 / 9783` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TC-048370/048402/048432: each is a single request with a provisional Table 082 value (open item: client test data); a single original cannot show uniqueness per terminal or retention across a series. ⚠️<br><br>**Step 4: Action.** unique per original and repeated on subsequent IA transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-048475`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 039.**<br><br>Worklist main A3 (30-11): Opened TC-048475/048476/048477: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 039 in the response per the rule<br><br>**Recorded review:** `327dd524`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048475** (BR89_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048475.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-048475/048476/048477; no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): Opened TC-048475/048476/048477: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-048475`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 045.**<br><br>Worklist main A4 (30-11): Opened TC-048475/048476/048477: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 045 in the response per the rule<br><br>**Recorded review:** `7d3cf927`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048475** (BR89_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048475.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-048475/048476/048477; no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TC-048475/048476/048477: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-048363`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps: Card Type 050 is a valid Appendix E 2b code (Valero Energy Corporation Proprietary), so 020 Credit is not required by the rule; which card type a Comdata proprietary card uses is not decided by ATL105.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `cc48f262`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048363** (BR89_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048363.step1.purchase.json`, `TD-TC-048363.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (Card Type 050)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps: Card Type 050 is a valid Appendix E 2b code (Valero Energy Corporation Proprietary), so 020 Credit is not required by the rule; which card type a Comdata proprietary card uses is not decided by ATL105. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-048352`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened both steps: Card Type 050 is in Appendix E 2b, so the rule does not require 020 Credit; whether 050 (Valero) is the right card type for this Comdata proprietary card is a BUYPASS setup question.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `9fd09cfd`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048352** (BR89_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-048352.step1.purchase.json`, `TD-TC-048352.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (Card Type 050)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened both steps: Card Type 050 is in Appendix E 2b, so the rule does not require 020 Credit; whether 050 (Valero) is the right card type for this Comdata proprietary card is a BUYPASS setup question. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-048644`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case open item says the spec does not state this completion code.<br><br>**Action:** completion code to confirm (6 or 0)<br><br>**Recorded review:** `6295df6d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048644** (BR89_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048644.step1.moto-auth-only.json`, `TD-TC-048644.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → PromptCode.TransactionType`<br><br>**Step 2: What the test data sends / setup.** `6 (6050) after Mail/Phone Authorization Only B050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs and sidecars: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case open item says the spec does not state this completion code. ⚠️<br><br>**Step 4: Action.** completion code to confirm (6 or 0)

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-048352`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04).<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `31ffbe6a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048352** (BR89_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-048352.step1.purchase.json`, `TD-TC-048352.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response → response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-048475`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-048475.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `295fa63a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048475** (BR89_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-048475.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0128 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-048475.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-048574`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: the totals send only a PR bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** AO bucket after the completed Authorization Only (to confirm)<br><br>**Recorded review:** `34a7c591`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048574** (BR89_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048574.step1.auth-only.json`, `TD-TC-048574.step2.completion.json`, `TD-TC-048574.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `PR only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: the totals send only a PR bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completed Authorization Only (to confirm)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-048671`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated.<br><br>**Action:** negative net amount (representation not stated)<br><br>**Recorded review:** `7641ca3b`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048671** (BR89_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-048671.step1.return.json`, `TD-TC-048671.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return reduces the amount, but no signed representation of the totals amount is defined; the sidecar itself says the representation is not stated. ⚠️<br><br>**Step 4: Action.** negative net amount (representation not stated)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-048366 → TD-TC-048366.step1.purchase.json, TD-TC-048366.step2.timeout-reversal.json<br>TC-048396 → TD-TC-048396.step1.purchase.json, TD-TC-048396.step2.reversal.json<br>TC-048398 → TD-TC-048398.step1.purchase.json, TD-TC-048398.step2.timeout-reversal.json<br>TC-048426 → TD-TC-048426.step1.purchase.json, TD-TC-048426.step2.reversal.json<br>TC-048428 → TD-TC-048428.step1.purchase.json, TD-TC-048428.step2.timeout-reversal.json<br>TC-048456 → TD-TC-048456.step1.purchase.json, TD-TC-048456.step2.reversal.json<br>TC-048458 → TD-TC-048458.step1.purchase.json, TD-TC-048458.step2.timeout-reversal.json<br>TC-048486 → TD-TC-048486.step1.purchase.json, TD-TC-048486.step2.reversal.json<br>TC-048488 → TD-TC-048488.step1.purchase.json, TD-TC-048488.step2.timeout-reversal.json<br>TC-048516 → TD-TC-048516.step1.purchase.json, TD-TC-048516.step2.reversal.json<br>TC-048518 → TD-TC-048518.step1.purchase.json, TD-TC-048518.step2.timeout-reversal.json<br>TC-048538 → TD-TC-048538.step1.moto-purchase.json, TD-TC-048538.step2.moto-reversal.json<br>TC-048540 → TD-TC-048540.step1.moto-purchase.json, TD-TC-048540.step2.timeout-reversal.json<br>TC-048553 → TD-TC-048553.step1.moto-purchase.json, TD-TC-048553.step2.moto-reversal.json<br>TC-048555 → TD-TC-048555.step1.moto-purchase.json, TD-TC-048555.step2.timeout-reversal.json<br>TC-048568 → TD-TC-048568.step1.auth-only.json, TD-TC-048568.step2.completion.json<br>TC-048581 → TD-TC-048581.step1.auth-only.json, TD-TC-048581.step2.completion.json<br>TC-048594 → TD-TC-048594.step1.auth-only.json, TD-TC-048594.step2.completion.json<br>TC-048607 → TD-TC-048607.step1.auth-only.json, TD-TC-048607.step2.completion.json<br>TC-048620 → TD-TC-048620.step1.auth-only.json, TD-TC-048620.step2.completion.json<br>TC-048632 → TD-TC-048632.step1.auth-only.json, TD-TC-048632.step2.completion.json<br>TC-048645 → TD-TC-048645.step1.moto-auth-only.json, TD-TC-048645.step2.completion.json<br>TC-048658 → TD-TC-048658.step1.moto-auth-only.json, TD-TC-048658.step2.completion.json<br>TC-048667 → TD-TC-048667.step1.return.json, TD-TC-048667.step2.void-return.json<br>TC-048676 → TD-TC-048676.step1.return.json, TD-TC-048676.step2.void-return.json<br>TC-048685 → TD-TC-048685.step1.return.json, TD-TC-048685.step2.void-return.json<br>TC-048694 → TD-TC-048694.step1.return.json, TD-TC-048694.step2.void-return.json<br>TC-048703 → TD-TC-048703.step1.return.json, TD-TC-048703.step2.void-return.json<br>TC-048711 → TD-TC-048711.step1.return.json, TD-TC-048711.step2.void-return.json<br>TC-048777 → TD-TC-048777.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048366** (BR89_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048366.step1.purchase.json`, `TD-TC-048366.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-048366.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-048364`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br><br>**Conclusion:** second real terminal<br><br>**Recorded review:** `83f6e652`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_corporation_proprietary/Comdata_Corporation_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048364** (BR89_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Comdata Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-048364.step1.purchase.json`, `TD-TC-048364.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal

</td>
</tr>
</tbody>
</table>
