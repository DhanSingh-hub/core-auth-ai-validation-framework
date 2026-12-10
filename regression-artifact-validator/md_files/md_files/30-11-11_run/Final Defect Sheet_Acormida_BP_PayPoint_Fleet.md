# Run Set 30-11-2026: Defect Sheet (Acormida (BP PayPoint) Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data>) (619 files)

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

**Main:** `atl105-full-generated-16d5b2dd0f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `acormida_bp_paypoint_fleet:main:20261130-221701-8d62c5` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 376

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md>)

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

14-42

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

43-45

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (28 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-42

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

43-45

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `acormida_bp_paypoint_fleet@20261130-221701-8d62c5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-024267 → TD-TC-024267.step1.purchase.json, TD-TC-024267.step2.reversal.json<br>TC-024268 → TD-TC-024268.step1.purchase.json, TD-TC-024268.step2.reversal.json<br>TC-024269 → TD-TC-024269.step1.purchase.json, TD-TC-024269.step2.timeout-reversal.json<br>TC-024270 → TD-TC-024270.step1.purchase.json, TD-TC-024270.step2.timeout-reversal.json<br>TC-024276 → TD-TC-024276.step1.purchase.json, TD-TC-024276.step2.reversal.json<br>TC-024277 → TD-TC-024277.step1.purchase.json, TD-TC-024277.step2.timeout-reversal.json<br>TC-024278 → TD-TC-024278.step1.purchase.json, TD-TC-024278.step2.timeout-reversal.json, TD-TC-024278.step3.timeout-reversal.json<br>TC-024279 → TD-TC-024279.step1.purchase.json, TD-TC-024279.step2.timeout-reversal.json<br>TC-024280 → TD-TC-024280.step1.purchase.json, TD-TC-024280.step2.timeout-reversal.json<br>TC-024281 → TD-TC-024281.step1.purchase.json, TD-TC-024281.step2.timeout-reversal.json<br>TC-024282 → TD-TC-024282.step1.purchase.json, TD-TC-024282.step2.timeout-reversal.json, TD-TC-024282.step3.timeout-reversal.json, TD-TC-024282.step4.timeout-reversal.json<br>TC-024283 → TD-TC-024283.step1.purchase.json, TD-TC-024283.step2.reversal.json, TD-TC-024283.step3.totals.json<br>TC-024300 → TD-TC-024300.step1.purchase.json, TD-TC-024300.step2.reversal.json<br>TC-024301 → TD-TC-024301.step1.purchase.json, TD-TC-024301.step2.reversal.json<br>TC-024302 → TD-TC-024302.step1.purchase.json, TD-TC-024302.step2.timeout-reversal.json<br>TC-024303 → TD-TC-024303.step1.purchase.json, TD-TC-024303.step2.timeout-reversal.json<br>TC-024309 → TD-TC-024309.step1.purchase.json, TD-TC-024309.step2.reversal.json<br>TC-024310 → TD-TC-024310.step1.purchase.json, TD-TC-024310.step2.timeout-reversal.json<br>TC-024311 → TD-TC-024311.step1.purchase.json, TD-TC-024311.step2.timeout-reversal.json, TD-TC-024311.step3.timeout-reversal.json<br>TC-024312 → TD-TC-024312.step1.purchase.json, TD-TC-024312.step2.timeout-reversal.json<br>TC-024313 → TD-TC-024313.step1.purchase.json, TD-TC-024313.step2.timeout-reversal.json<br>TC-024314 → TD-TC-024314.step1.purchase.json, TD-TC-024314.step2.timeout-reversal.json<br>TC-024315 → TD-TC-024315.step1.purchase.json, TD-TC-024315.step2.timeout-reversal.json, TD-TC-024315.step3.timeout-reversal.json, TD-TC-024315.step4.timeout-reversal.json<br>TC-024316 → TD-TC-024316.step1.purchase.json, TD-TC-024316.step2.reversal.json, TD-TC-024316.step3.totals.json<br>TC-024333 → TD-TC-024333.step1.purchase.json, TD-TC-024333.step2.reversal.json<br>TC-024334 → TD-TC-024334.step1.purchase.json, TD-TC-024334.step2.reversal.json<br>TC-024335 → TD-TC-024335.step1.purchase.json, TD-TC-024335.step2.timeout-reversal.json<br>TC-024336 → TD-TC-024336.step1.purchase.json, TD-TC-024336.step2.timeout-reversal.json<br>TC-024340 → TD-TC-024340.step1.purchase.json, TD-TC-024340.step2.reversal.json<br>TC-024341 → TD-TC-024341.step1.purchase.json, TD-TC-024341.step2.timeout-reversal.json<br>TC-024342 → TD-TC-024342.step1.purchase.json, TD-TC-024342.step2.timeout-reversal.json, TD-TC-024342.step3.timeout-reversal.json<br>TC-024343 → TD-TC-024343.step1.purchase.json, TD-TC-024343.step2.timeout-reversal.json<br>TC-024344 → TD-TC-024344.step1.purchase.json, TD-TC-024344.step2.timeout-reversal.json<br>TC-024345 → TD-TC-024345.step1.purchase.json, TD-TC-024345.step2.timeout-reversal.json<br>TC-024346 → TD-TC-024346.step1.purchase.json, TD-TC-024346.step2.timeout-reversal.json, TD-TC-024346.step3.timeout-reversal.json, TD-TC-024346.step4.timeout-reversal.json<br>TC-024347 → TD-TC-024347.step1.purchase.json, TD-TC-024347.step2.reversal.json, TD-TC-024347.step3.totals.json<br>TC-024418 → TD-TC-024418.step1.auth-only.json, TD-TC-024418.step2.completion.json, TD-TC-024418.step3.reversal.json<br>TC-024419 → TD-TC-024419.step1.auth-only.json, TD-TC-024419.step2.completion.json, TD-TC-024419.step3.timeout-reversal.json<br>TC-024431 → TD-TC-024431.step1.auth-only.json, TD-TC-024431.step2.completion.json, TD-TC-024431.step3.reversal.json<br>TC-024432 → TD-TC-024432.step1.auth-only.json, TD-TC-024432.step2.completion.json, TD-TC-024432.step3.timeout-reversal.json<br>TC-024444 → TD-TC-024444.step1.auth-only.json, TD-TC-024444.step2.completion.json, TD-TC-024444.step3.reversal.json<br>TC-024445 → TD-TC-024445.step1.auth-only.json, TD-TC-024445.step2.completion.json, TD-TC-024445.step3.timeout-reversal.json<br>TC-024485 → TD-TC-024485.step1.return.json, TD-TC-024485.step2.void-return.json<br>TC-024486 → TD-TC-024486.step1.return.json, TD-TC-024486.step2.void-return.json<br>TC-024487 → TD-TC-024487.step1.return.json, TD-TC-024487.step2.void-return.json<br>TC-024488 → TD-TC-024488.step1.return.json, TD-TC-024488.step2.void-return.json, TD-TC-024488.step3.void-return.json<br>TC-024489 → TD-TC-024489.step1.return.json, TD-TC-024489.step2.void-return.json, TD-TC-024489.step3.totals.json<br>TC-024494 → TD-TC-024494.step1.return.json, TD-TC-024494.step2.void-return.json<br>TC-024495 → TD-TC-024495.step1.return.json, TD-TC-024495.step2.void-return.json<br>TC-024496 → TD-TC-024496.step1.return.json, TD-TC-024496.step2.void-return.json<br>TC-024497 → TD-TC-024497.step1.return.json, TD-TC-024497.step2.void-return.json, TD-TC-024497.step3.void-return.json<br>TC-024498 → TD-TC-024498.step1.return.json, TD-TC-024498.step2.void-return.json, TD-TC-024498.step3.totals.json<br>TC-024503 → TD-TC-024503.step1.return.json, TD-TC-024503.step2.void-return.json<br>TC-024504 → TD-TC-024504.step1.return.json, TD-TC-024504.step2.void-return.json<br>TC-024505 → TD-TC-024505.step1.return.json, TD-TC-024505.step2.void-return.json<br>TC-024506 → TD-TC-024506.step1.return.json, TD-TC-024506.step2.void-return.json, TD-TC-024506.step3.void-return.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024532 → TD-TC-024532.step1.purchase.json, TD-TC-024532.step2.reversal.json, TD-TC-024532.step3.reversal.json<br>TC-024535 → TD-TC-024535.step1.purchase.json, TD-TC-024535.step2.reversal.json, TD-TC-024535.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2902 (YYMM of the original's expiry)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024267** (BR29_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024267.step1.purchase.json`, `TD-TC-024267.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024267.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532841935541998`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024267.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532841935541998`**<br>• **Card Discretionary Block Data** = **`0229`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`0VOJHZ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0229` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2902 (YYMM of the original's expiry)<br><br>**Check by hand:** step 2, [TD-TC-024267.step2.reversal.json line 15](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-024396 → TD-TC-024396.step1.auth-only.json, TD-TC-024396.step2.completion.json, TD-TC-024396.step3.totals.json<br>TC-024397 → TD-TC-024397.step1.auth-only.json, TD-TC-024397.step2.totals.json<br>TC-024409 → TD-TC-024409.step1.auth-only.json, TD-TC-024409.step2.completion.json, TD-TC-024409.step3.totals.json<br>TC-024410 → TD-TC-024410.step1.auth-only.json, TD-TC-024410.step2.totals.json<br>TC-024422 → TD-TC-024422.step1.auth-only.json, TD-TC-024422.step2.completion.json, TD-TC-024422.step3.totals.json<br>TC-024423 → TD-TC-024423.step1.auth-only.json, TD-TC-024423.step2.totals.json<br>TC-024435 → TD-TC-024435.step1.auth-only.json, TD-TC-024435.step2.completion.json, TD-TC-024435.step3.totals.json<br>TC-024436 → TD-TC-024436.step1.auth-only.json, TD-TC-024436.step2.totals.json<br>TC-024448 → TD-TC-024448.step1.auth-only.json, TD-TC-024448.step2.completion.json, TD-TC-024448.step3.totals.json<br>TC-024449 → TD-TC-024449.step1.auth-only.json, TD-TC-024449.step2.totals.json<br>TC-024460 → TD-TC-024460.step1.auth-only.json, TD-TC-024460.step2.completion.json, TD-TC-024460.step3.totals.json<br>TC-024461 → TD-TC-024461.step1.auth-only.json, TD-TC-024461.step2.totals.json<br>TC-024471 → TD-TC-024471.step1.return.json, TD-TC-024471.step2.void-return.json, TD-TC-024471.step3.totals.json<br>TC-024480 → TD-TC-024480.step1.return.json, TD-TC-024480.step2.void-return.json, TD-TC-024480.step3.totals.json<br>TC-024489 → TD-TC-024489.step1.return.json, TD-TC-024489.step2.void-return.json, TD-TC-024489.step3.totals.json<br>TC-024498 → TD-TC-024498.step1.return.json, TD-TC-024498.step2.void-return.json, TD-TC-024498.step3.totals.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024515 → TD-TC-024515.step1.return.json, TD-TC-024515.step2.void-return.json, TD-TC-024515.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024396** (BR29_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024396.step1.auth-only.json`, `TD-TC-024396.step2.completion.json`, `TD-TC-024396.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024396.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5567209254813059`**<br>• **Card Discretionary Block Data** = **`30081015645985684712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`243961`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024396.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567209254813059`**<br>• **Card Discretionary Block Data** = **`3008`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`243961`**<br>• **Approval Number** = **`IJ3HV0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-024396.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`HC5LYQDI`**<br>• **Software Version** = **`3NC5IS2L`**<br>• **Firmware Version** = **`LIRIL8AJ`**<br>• **Sequence Number** = **`243962`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-024396.step3.totals.json line 5](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**115 TCs** (Main)<br>TC-024196 → TD-TC-024196.step1.purchase.json, TD-TC-024196.step2.reversal.json<br>TC-024197 → TD-TC-024197.step1.purchase.json, TD-TC-024197.step2.timeout-reversal.json<br>TC-024198 → TD-TC-024198.step1.purchase.json, TD-TC-024198.step2.timeout-reversal.json<br>TC-024206 → TD-TC-024206.step1.purchase.json, TD-TC-024206.step2.timeout-reversal.json, TD-TC-024206.step3.timeout-reversal.json<br>TC-024207 → TD-TC-024207.step1.purchase.json, TD-TC-024207.step2.timeout-reversal.json<br>TC-024218 → TD-TC-024218.json<br>TC-024220 → TD-TC-024220.json<br>TC-024234 → TD-TC-024234.step1.purchase.json, TD-TC-024234.step2.reversal.json<br>TC-024235 → TD-TC-024235.step1.purchase.json, TD-TC-024235.step2.reversal.json<br>TC-024236 → TD-TC-024236.step1.purchase.json, TD-TC-024236.step2.timeout-reversal.json<br>TC-024237 → TD-TC-024237.step1.purchase.json, TD-TC-024237.step2.timeout-reversal.json<br>TC-024245 → TD-TC-024245.step1.purchase.json, TD-TC-024245.step2.timeout-reversal.json, TD-TC-024245.step3.timeout-reversal.json<br>TC-024246 → TD-TC-024246.step1.purchase.json, TD-TC-024246.step2.timeout-reversal.json<br>TC-024267 → TD-TC-024267.step1.purchase.json, TD-TC-024267.step2.reversal.json<br>TC-024268 → TD-TC-024268.step1.purchase.json, TD-TC-024268.step2.reversal.json<br>TC-024269 → TD-TC-024269.step1.purchase.json, TD-TC-024269.step2.timeout-reversal.json<br>TC-024270 → TD-TC-024270.step1.purchase.json, TD-TC-024270.step2.timeout-reversal.json<br>TC-024278 → TD-TC-024278.step1.purchase.json, TD-TC-024278.step2.timeout-reversal.json, TD-TC-024278.step3.timeout-reversal.json<br>TC-024279 → TD-TC-024279.step1.purchase.json, TD-TC-024279.step2.timeout-reversal.json<br>TC-024300 → TD-TC-024300.step1.purchase.json, TD-TC-024300.step2.reversal.json<br>TC-024301 → TD-TC-024301.step1.purchase.json, TD-TC-024301.step2.reversal.json<br>TC-024302 → TD-TC-024302.step1.purchase.json, TD-TC-024302.step2.timeout-reversal.json<br>TC-024303 → TD-TC-024303.step1.purchase.json, TD-TC-024303.step2.timeout-reversal.json<br>TC-024311 → TD-TC-024311.step1.purchase.json, TD-TC-024311.step2.timeout-reversal.json, TD-TC-024311.step3.timeout-reversal.json<br>TC-024312 → TD-TC-024312.step1.purchase.json, TD-TC-024312.step2.timeout-reversal.json<br>TC-024333 → TD-TC-024333.step1.purchase.json, TD-TC-024333.step2.reversal.json<br>TC-024334 → TD-TC-024334.step1.purchase.json, TD-TC-024334.step2.reversal.json<br>TC-024335 → TD-TC-024335.step1.purchase.json, TD-TC-024335.step2.timeout-reversal.json<br>TC-024336 → TD-TC-024336.step1.purchase.json, TD-TC-024336.step2.timeout-reversal.json<br>TC-024342 → TD-TC-024342.step1.purchase.json, TD-TC-024342.step2.timeout-reversal.json, TD-TC-024342.step3.timeout-reversal.json<br>TC-024343 → TD-TC-024343.step1.purchase.json, TD-TC-024343.step2.timeout-reversal.json<br>TC-024366 → TD-TC-024366.step1.purchase.json, TD-TC-024366.step2.reversal.json<br>TC-024367 → TD-TC-024367.step1.purchase.json, TD-TC-024367.step2.reversal.json<br>TC-024368 → TD-TC-024368.step1.purchase.json, TD-TC-024368.step2.timeout-reversal.json<br>TC-024369 → TD-TC-024369.step1.purchase.json, TD-TC-024369.step2.timeout-reversal.json<br>TC-024377 → TD-TC-024377.step1.purchase.json, TD-TC-024377.step2.timeout-reversal.json, TD-TC-024377.step3.timeout-reversal.json<br>TC-024378 → TD-TC-024378.step1.purchase.json, TD-TC-024378.step2.timeout-reversal.json<br>TC-024389 → TD-TC-024389.step1.auth-only.json, TD-TC-024389.step2.completion.json<br>TC-024390 → TD-TC-024390.step1.auth-only.json, TD-TC-024390.step2.completion.json<br>TC-024399 → TD-TC-024399.step1.auth-only.json, TD-TC-024399.step2.completion.json<br>TC-024400 → TD-TC-024400.json<br>TC-024402 → TD-TC-024402.step1.auth-only.json, TD-TC-024402.step2.completion.json<br>TC-024403 → TD-TC-024403.step1.auth-only.json, TD-TC-024403.step2.completion.json<br>TC-024412 → TD-TC-024412.step1.auth-only.json, TD-TC-024412.step2.completion.json<br>TC-024413 → TD-TC-024413.json<br>TC-024415 → TD-TC-024415.step1.auth-only.json, TD-TC-024415.step2.completion.json<br>TC-024416 → TD-TC-024416.step1.auth-only.json, TD-TC-024416.step2.completion.json<br>TC-024425 → TD-TC-024425.step1.auth-only.json, TD-TC-024425.step2.completion.json<br>TC-024426 → TD-TC-024426.json<br>TC-024428 → TD-TC-024428.step1.auth-only.json, TD-TC-024428.step2.completion.json<br>TC-024429 → TD-TC-024429.step1.auth-only.json, TD-TC-024429.step2.completion.json<br>TC-024438 → TD-TC-024438.step1.auth-only.json, TD-TC-024438.step2.completion.json<br>TC-024439 → TD-TC-024439.json<br>TC-024441 → TD-TC-024441.step1.auth-only.json, TD-TC-024441.step2.completion.json<br>TC-024442 → TD-TC-024442.step1.auth-only.json, TD-TC-024442.step2.completion.json<br>TC-024450 → TD-TC-024450.step1.auth-only.json, TD-TC-024450.step2.completion.json<br>TC-024451 → TD-TC-024451.json<br>TC-024453 → TD-TC-024453.step1.auth-only.json, TD-TC-024453.step2.completion.json<br>TC-024454 → TD-TC-024454.step1.auth-only.json, TD-TC-024454.step2.completion.json<br>TC-024463 → TD-TC-024463.step1.auth-only.json, TD-TC-024463.step2.completion.json<br>TC-024464 → TD-TC-024464.json<br>TC-024467 → TD-TC-024467.step1.return.json, TD-TC-024467.step2.void-return.json<br>TC-024468 → TD-TC-024468.step1.return.json, TD-TC-024468.step2.void-return.json<br>TC-024470 → TD-TC-024470.step1.return.json, TD-TC-024470.step2.void-return.json, TD-TC-024470.step3.void-return.json<br>TC-024474 → TD-TC-024474.json<br>TC-024476 → TD-TC-024476.step1.return.json, TD-TC-024476.step2.void-return.json<br>TC-024477 → TD-TC-024477.step1.return.json, TD-TC-024477.step2.void-return.json<br>TC-024479 → TD-TC-024479.step1.return.json, TD-TC-024479.step2.void-return.json, TD-TC-024479.step3.void-return.json<br>TC-024483 → TD-TC-024483.json<br>TC-024485 → TD-TC-024485.step1.return.json, TD-TC-024485.step2.void-return.json<br>TC-024486 → TD-TC-024486.step1.return.json, TD-TC-024486.step2.void-return.json<br>TC-024488 → TD-TC-024488.step1.return.json, TD-TC-024488.step2.void-return.json, TD-TC-024488.step3.void-return.json<br>TC-024492 → TD-TC-024492.json<br>TC-024494 → TD-TC-024494.step1.return.json, TD-TC-024494.step2.void-return.json<br>TC-024495 → TD-TC-024495.step1.return.json, TD-TC-024495.step2.void-return.json<br>TC-024497 → TD-TC-024497.step1.return.json, TD-TC-024497.step2.void-return.json, TD-TC-024497.step3.void-return.json<br>TC-024501 → TD-TC-024501.json<br>TC-024503 → TD-TC-024503.step1.return.json, TD-TC-024503.step2.void-return.json<br>TC-024504 → TD-TC-024504.step1.return.json, TD-TC-024504.step2.void-return.json<br>TC-024506 → TD-TC-024506.step1.return.json, TD-TC-024506.step2.void-return.json, TD-TC-024506.step3.void-return.json<br>TC-024509 → TD-TC-024509.json<br>TC-024511 → TD-TC-024511.step1.return.json, TD-TC-024511.step2.void-return.json<br>TC-024512 → TD-TC-024512.step1.return.json, TD-TC-024512.step2.void-return.json<br>TC-024514 → TD-TC-024514.step1.return.json, TD-TC-024514.step2.void-return.json, TD-TC-024514.step3.void-return.json<br>TC-024518 → TD-TC-024518.json<br>TC-024526 → TD-TC-024526.step1.purchase.json, TD-TC-024526.step2.reversal.json, TD-TC-024526.step3.reversal.json<br>TC-024527 → TD-TC-024527.json<br>TC-024529 → TD-TC-024529.step1.purchase.json, TD-TC-024529.step2.reversal.json, TD-TC-024529.step3.reversal.json<br>TC-024530 → TD-TC-024530.json<br>TC-024532 → TD-TC-024532.step1.purchase.json, TD-TC-024532.step2.reversal.json, TD-TC-024532.step3.reversal.json<br>TC-024533 → TD-TC-024533.json<br>TC-024535 → TD-TC-024535.step1.purchase.json, TD-TC-024535.step2.reversal.json, TD-TC-024535.step3.reversal.json<br>TC-024536 → TD-TC-024536.json<br>TC-024538 → TD-TC-024538.step1.purchase.json, TD-TC-024538.step2.reversal.json, TD-TC-024538.step3.reversal.json<br>TC-024539 → TD-TC-024539.json<br>TC-024542 → TD-TC-024542.json<br>TC-024545 → TD-TC-024545.json<br>TC-024548 → TD-TC-024548.json<br>TC-024551 → TD-TC-024551.json<br>TC-024554 → TD-TC-024554.json<br>TC-024561 → TD-TC-024561.json<br>TC-024562 → TD-TC-024562.json<br>TC-024563 → TD-TC-024563.json<br>TC-024564 → TD-TC-024564.json<br>TC-024565 → TD-TC-024565.json<br>TC-024566 → TD-TC-024566.json<br>TC-024567 → TD-TC-024567.json<br>TC-024568 → TD-TC-024568.json<br>TC-024569 → TD-TC-024569.json<br>TC-024570 → TD-TC-024570.json<br>TC-024571 → TD-TC-024571.json<br>TC-024572 → TD-TC-024572.json<br>TC-024573 → TD-TC-024573.json<br>TC-024576 → TD-TC-024576.json<br>TC-024577 → TD-TC-024577.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-024195.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024196** (BR29_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024196.step1.purchase.json`, `TD-TC-024196.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024196.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560992533910708`**<br>• **Card Discretionary Block Data** = **`27011012143395430012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241961`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024196.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560992533910708`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241961`**<br>• **Approval Number** = **`QVSDDP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-024196.step1.purchase.json line 10](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-024333 → TD-TC-024333.step1.purchase.json, TD-TC-024333.step2.reversal.json<br>TC-024334 → TD-TC-024334.step1.purchase.json, TD-TC-024334.step2.reversal.json<br>TC-024335 → TD-TC-024335.step1.purchase.json, TD-TC-024335.step2.timeout-reversal.json<br>TC-024336 → TD-TC-024336.step1.purchase.json, TD-TC-024336.step2.timeout-reversal.json<br>TC-024342 → TD-TC-024342.step1.purchase.json, TD-TC-024342.step2.timeout-reversal.json, TD-TC-024342.step3.timeout-reversal.json<br>TC-024343 → TD-TC-024343.step1.purchase.json, TD-TC-024343.step2.timeout-reversal.json<br>TC-024441 → TD-TC-024441.step1.auth-only.json, TD-TC-024441.step2.completion.json<br>TC-024442 → TD-TC-024442.step1.auth-only.json, TD-TC-024442.step2.completion.json<br>TC-024450 → TD-TC-024450.step1.auth-only.json, TD-TC-024450.step2.completion.json<br>TC-024451 → TD-TC-024451.json<br>TC-024503 → TD-TC-024503.step1.return.json, TD-TC-024503.step2.void-return.json<br>TC-024504 → TD-TC-024504.step1.return.json, TD-TC-024504.step2.void-return.json<br>TC-024506 → TD-TC-024506.step1.return.json, TD-TC-024506.step2.void-return.json, TD-TC-024506.step3.void-return.json<br>TC-024509 → TD-TC-024509.json<br>TC-024577 → TD-TC-024577.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024333** (BR29_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024333.step1.purchase.json`, `TD-TC-024333.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024333.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560963539828749`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`243331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-024333.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560963539828749`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`PEIYXR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-024333.step1.purchase.json line 58](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-024567 → TD-TC-024567.json<br>TC-024573 → TD-TC-024573.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024567** (BR29_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-024567.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5561360155205816`**<br>• **Card Discretionary Block Data** = **`27051010770284954912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`245671`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-024567.json line 58](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-024577 → TD-TC-024577.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024577** (BR29_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-024577.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560963227949625`**<br>• **Card Discretionary Block Data** = **`0631`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`245771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-024577.json line 58](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-024183 → TD-TC-024183.json<br>TC-024184 → TD-TC-024184.json<br>TC-024185 → TD-TC-024185.json<br>TC-024186 → TD-TC-024186.json<br>TC-024187 → TD-TC-024187.json<br>TC-024188 → TD-TC-024188.json<br>TC-024190 → TD-TC-024190.json<br>TC-024191 → TD-TC-024191.json<br>TC-024192 → TD-TC-024192.json<br>TC-024193 → TD-TC-024193.json<br>TC-024199 → TD-TC-024199.json<br>TC-024201 → TD-TC-024201.json<br>TC-024202 → TD-TC-024202.json<br>TC-024203 → TD-TC-024203.json<br>TC-024204 → TD-TC-024204.step1.purchase.json, TD-TC-024204.step2.reversal.json<br>TC-024205 → TD-TC-024205.step1.purchase.json, TD-TC-024205.step2.timeout-reversal.json<br>TC-024208 → TD-TC-024208.step1.purchase.json, TD-TC-024208.step2.timeout-reversal.json<br>TC-024209 → TD-TC-024209.step1.purchase.json, TD-TC-024209.step2.timeout-reversal.json<br>TC-024210 → TD-TC-024210.step1.purchase.json, TD-TC-024210.step2.timeout-reversal.json, TD-TC-024210.step3.timeout-reversal.json, TD-TC-024210.step4.timeout-reversal.json<br>TC-024211 → TD-TC-024211.step1.purchase.json, TD-TC-024211.step2.reversal.json, TD-TC-024211.step3.totals.json<br>TC-024212 → TD-TC-024212.step1.purchase.json, TD-TC-024212.step2.totals.json<br>TC-024213 → TD-TC-024213.json<br>TC-024214 → TD-TC-024214.json<br>TC-024216 → TD-TC-024216.json<br>TC-024217 → TD-TC-024217.json<br>TC-024219 → TD-TC-024219.json<br>TC-024221 → TD-TC-024221.json<br>TC-024222 → TD-TC-024222.json<br>TC-024223 → TD-TC-024223.json<br>TC-024224 → TD-TC-024224.json<br>TC-024225 → TD-TC-024225.json<br>TC-024226 → TD-TC-024226.json<br>TC-024227 → TD-TC-024227.json<br>TC-024229 → TD-TC-024229.json<br>TC-024230 → TD-TC-024230.json<br>TC-024231 → TD-TC-024231.json<br>TC-024232 → TD-TC-024232.json<br>TC-024238 → TD-TC-024238.json<br>TC-024240 → TD-TC-024240.json<br>TC-024241 → TD-TC-024241.json<br>TC-024242 → TD-TC-024242.json<br>TC-024243 → TD-TC-024243.step1.purchase.json, TD-TC-024243.step2.reversal.json<br>TC-024244 → TD-TC-024244.step1.purchase.json, TD-TC-024244.step2.timeout-reversal.json<br>TC-024247 → TD-TC-024247.step1.purchase.json, TD-TC-024247.step2.timeout-reversal.json<br>TC-024248 → TD-TC-024248.step1.purchase.json, TD-TC-024248.step2.timeout-reversal.json<br>TC-024249 → TD-TC-024249.step1.purchase.json, TD-TC-024249.step2.timeout-reversal.json, TD-TC-024249.step3.timeout-reversal.json, TD-TC-024249.step4.timeout-reversal.json<br>TC-024250 → TD-TC-024250.step1.purchase.json, TD-TC-024250.step2.reversal.json, TD-TC-024250.step3.totals.json<br>TC-024251 → TD-TC-024251.step1.purchase.json, TD-TC-024251.step2.totals.json<br>TC-024252 → TD-TC-024252.json<br>TC-024253 → TD-TC-024253.json<br>TC-024255 → TD-TC-024255.json<br>TC-024256 → TD-TC-024256.json<br>TC-024257 → TD-TC-024257.json<br>TC-024258 → TD-TC-024258.json<br>TC-024259 → TD-TC-024259.json<br>TC-024260 → TD-TC-024260.json<br>TC-024262 → TD-TC-024262.json<br>TC-024263 → TD-TC-024263.json<br>TC-024264 → TD-TC-024264.json<br>TC-024265 → TD-TC-024265.json<br>TC-024271 → TD-TC-024271.json<br>TC-024273 → TD-TC-024273.json<br>TC-024274 → TD-TC-024274.json<br>TC-024275 → TD-TC-024275.json<br>TC-024276 → TD-TC-024276.step1.purchase.json, TD-TC-024276.step2.reversal.json<br>TC-024277 → TD-TC-024277.step1.purchase.json, TD-TC-024277.step2.timeout-reversal.json<br>TC-024280 → TD-TC-024280.step1.purchase.json, TD-TC-024280.step2.timeout-reversal.json<br>TC-024281 → TD-TC-024281.step1.purchase.json, TD-TC-024281.step2.timeout-reversal.json<br>TC-024282 → TD-TC-024282.step1.purchase.json, TD-TC-024282.step2.timeout-reversal.json, TD-TC-024282.step3.timeout-reversal.json, TD-TC-024282.step4.timeout-reversal.json<br>TC-024283 → TD-TC-024283.step1.purchase.json, TD-TC-024283.step2.reversal.json, TD-TC-024283.step3.totals.json<br>TC-024284 → TD-TC-024284.step1.purchase.json, TD-TC-024284.step2.totals.json<br>TC-024285 → TD-TC-024285.json<br>TC-024286 → TD-TC-024286.json<br>TC-024288 → TD-TC-024288.json<br>TC-024289 → TD-TC-024289.json<br>TC-024290 → TD-TC-024290.json<br>TC-024291 → TD-TC-024291.json<br>TC-024292 → TD-TC-024292.json<br>TC-024293 → TD-TC-024293.json<br>TC-024295 → TD-TC-024295.json<br>TC-024296 → TD-TC-024296.json<br>TC-024297 → TD-TC-024297.json<br>TC-024298 → TD-TC-024298.json<br>TC-024304 → TD-TC-024304.json<br>TC-024306 → TD-TC-024306.json<br>TC-024307 → TD-TC-024307.json<br>TC-024308 → TD-TC-024308.json<br>TC-024309 → TD-TC-024309.step1.purchase.json, TD-TC-024309.step2.reversal.json<br>TC-024310 → TD-TC-024310.step1.purchase.json, TD-TC-024310.step2.timeout-reversal.json<br>TC-024313 → TD-TC-024313.step1.purchase.json, TD-TC-024313.step2.timeout-reversal.json<br>TC-024314 → TD-TC-024314.step1.purchase.json, TD-TC-024314.step2.timeout-reversal.json<br>TC-024315 → TD-TC-024315.step1.purchase.json, TD-TC-024315.step2.timeout-reversal.json, TD-TC-024315.step3.timeout-reversal.json, TD-TC-024315.step4.timeout-reversal.json<br>TC-024316 → TD-TC-024316.step1.purchase.json, TD-TC-024316.step2.reversal.json, TD-TC-024316.step3.totals.json<br>TC-024317 → TD-TC-024317.step1.purchase.json, TD-TC-024317.step2.totals.json<br>TC-024318 → TD-TC-024318.json<br>TC-024319 → TD-TC-024319.json<br>TC-024321 → TD-TC-024321.json<br>TC-024322 → TD-TC-024322.json<br>TC-024323 → TD-TC-024323.json<br>TC-024324 → TD-TC-024324.json<br>TC-024325 → TD-TC-024325.json<br>TC-024326 → TD-TC-024326.json<br>TC-024328 → TD-TC-024328.json<br>TC-024329 → TD-TC-024329.json<br>TC-024330 → TD-TC-024330.json<br>TC-024331 → TD-TC-024331.json<br>TC-024337 → TD-TC-024337.json<br>TC-024338 → TD-TC-024338.json<br>TC-024339 → TD-TC-024339.json<br>TC-024340 → TD-TC-024340.step1.purchase.json, TD-TC-024340.step2.reversal.json<br>TC-024341 → TD-TC-024341.step1.purchase.json, TD-TC-024341.step2.timeout-reversal.json<br>TC-024344 → TD-TC-024344.step1.purchase.json, TD-TC-024344.step2.timeout-reversal.json<br>TC-024345 → TD-TC-024345.step1.purchase.json, TD-TC-024345.step2.timeout-reversal.json<br>TC-024346 → TD-TC-024346.step1.purchase.json, TD-TC-024346.step2.timeout-reversal.json, TD-TC-024346.step3.timeout-reversal.json, TD-TC-024346.step4.timeout-reversal.json<br>TC-024347 → TD-TC-024347.step1.purchase.json, TD-TC-024347.step2.reversal.json, TD-TC-024347.step3.totals.json<br>TC-024348 → TD-TC-024348.step1.purchase.json, TD-TC-024348.step2.totals.json<br>TC-024349 → TD-TC-024349.json<br>TC-024350 → TD-TC-024350.json<br>TC-024353 → TD-TC-024353.json<br>TC-024354 → TD-TC-024354.json<br>TC-024355 → TD-TC-024355.json<br>TC-024356 → TD-TC-024356.json<br>TC-024357 → TD-TC-024357.json<br>TC-024358 → TD-TC-024358.json<br>TC-024359 → TD-TC-024359.json<br>TC-024361 → TD-TC-024361.json<br>TC-024362 → TD-TC-024362.json<br>TC-024363 → TD-TC-024363.json<br>TC-024364 → TD-TC-024364.json<br>TC-024370 → TD-TC-024370.json<br>TC-024372 → TD-TC-024372.json<br>TC-024373 → TD-TC-024373.json<br>TC-024374 → TD-TC-024374.json<br>TC-024375 → TD-TC-024375.step1.purchase.json, TD-TC-024375.step2.reversal.json<br>TC-024376 → TD-TC-024376.step1.purchase.json, TD-TC-024376.step2.timeout-reversal.json<br>TC-024379 → TD-TC-024379.step1.purchase.json, TD-TC-024379.step2.timeout-reversal.json<br>TC-024380 → TD-TC-024380.step1.purchase.json, TD-TC-024380.step2.timeout-reversal.json<br>TC-024381 → TD-TC-024381.step1.purchase.json, TD-TC-024381.step2.timeout-reversal.json, TD-TC-024381.step3.timeout-reversal.json, TD-TC-024381.step4.timeout-reversal.json<br>TC-024382 → TD-TC-024382.step1.purchase.json, TD-TC-024382.step2.reversal.json, TD-TC-024382.step3.totals.json<br>TC-024383 → TD-TC-024383.step1.purchase.json, TD-TC-024383.step2.totals.json<br>TC-024384 → TD-TC-024384.json<br>TC-024385 → TD-TC-024385.json<br>TC-024387 → TD-TC-024387.step1.auth-only.json, TD-TC-024387.step2.completion.json<br>TC-024388 → TD-TC-024388.json<br>TC-024391 → TD-TC-024391.step1.auth-only.json, TD-TC-024391.step2.completion.json<br>TC-024392 → TD-TC-024392.step1.auth-only.json, TD-TC-024392.step2.completion.json, TD-TC-024392.step3.reversal.json<br>TC-024393 → TD-TC-024393.step1.auth-only.json, TD-TC-024393.step2.completion.json, TD-TC-024393.step3.timeout-reversal.json<br>TC-024394 → TD-TC-024394.step1.auth-only.json, TD-TC-024394.step2.completion.json<br>TC-024395 → TD-TC-024395.step1.auth-only.json, TD-TC-024395.step2.completion.json<br>TC-024396 → TD-TC-024396.step1.auth-only.json, TD-TC-024396.step2.completion.json, TD-TC-024396.step3.totals.json<br>TC-024397 → TD-TC-024397.step1.auth-only.json, TD-TC-024397.step2.totals.json<br>TC-024401 → TD-TC-024401.json<br>TC-024404 → TD-TC-024404.step1.auth-only.json, TD-TC-024404.step2.completion.json<br>TC-024405 → TD-TC-024405.step1.auth-only.json, TD-TC-024405.step2.completion.json, TD-TC-024405.step3.reversal.json<br>TC-024406 → TD-TC-024406.step1.auth-only.json, TD-TC-024406.step2.completion.json, TD-TC-024406.step3.timeout-reversal.json<br>TC-024407 → TD-TC-024407.step1.auth-only.json, TD-TC-024407.step2.completion.json<br>TC-024408 → TD-TC-024408.step1.auth-only.json, TD-TC-024408.step2.completion.json<br>TC-024409 → TD-TC-024409.step1.auth-only.json, TD-TC-024409.step2.completion.json, TD-TC-024409.step3.totals.json<br>TC-024410 → TD-TC-024410.step1.auth-only.json, TD-TC-024410.step2.totals.json<br>TC-024414 → TD-TC-024414.json<br>TC-024417 → TD-TC-024417.step1.auth-only.json, TD-TC-024417.step2.completion.json<br>TC-024418 → TD-TC-024418.step1.auth-only.json, TD-TC-024418.step2.completion.json, TD-TC-024418.step3.reversal.json<br>TC-024419 → TD-TC-024419.step1.auth-only.json, TD-TC-024419.step2.completion.json, TD-TC-024419.step3.timeout-reversal.json<br>TC-024420 → TD-TC-024420.step1.auth-only.json, TD-TC-024420.step2.completion.json<br>TC-024421 → TD-TC-024421.step1.auth-only.json, TD-TC-024421.step2.completion.json<br>TC-024422 → TD-TC-024422.step1.auth-only.json, TD-TC-024422.step2.completion.json, TD-TC-024422.step3.totals.json<br>TC-024423 → TD-TC-024423.step1.auth-only.json, TD-TC-024423.step2.totals.json<br>TC-024427 → TD-TC-024427.json<br>TC-024430 → TD-TC-024430.step1.auth-only.json, TD-TC-024430.step2.completion.json<br>TC-024431 → TD-TC-024431.step1.auth-only.json, TD-TC-024431.step2.completion.json, TD-TC-024431.step3.reversal.json<br>TC-024432 → TD-TC-024432.step1.auth-only.json, TD-TC-024432.step2.completion.json, TD-TC-024432.step3.timeout-reversal.json<br>TC-024433 → TD-TC-024433.step1.auth-only.json, TD-TC-024433.step2.completion.json<br>TC-024434 → TD-TC-024434.step1.auth-only.json, TD-TC-024434.step2.completion.json<br>TC-024435 → TD-TC-024435.step1.auth-only.json, TD-TC-024435.step2.completion.json, TD-TC-024435.step3.totals.json<br>TC-024436 → TD-TC-024436.step1.auth-only.json, TD-TC-024436.step2.totals.json<br>TC-024440 → TD-TC-024440.json<br>TC-024443 → TD-TC-024443.step1.auth-only.json, TD-TC-024443.step2.completion.json<br>TC-024444 → TD-TC-024444.step1.auth-only.json, TD-TC-024444.step2.completion.json, TD-TC-024444.step3.reversal.json<br>TC-024445 → TD-TC-024445.step1.auth-only.json, TD-TC-024445.step2.completion.json, TD-TC-024445.step3.timeout-reversal.json<br>TC-024446 → TD-TC-024446.step1.auth-only.json, TD-TC-024446.step2.completion.json<br>TC-024447 → TD-TC-024447.step1.auth-only.json, TD-TC-024447.step2.completion.json<br>TC-024448 → TD-TC-024448.step1.auth-only.json, TD-TC-024448.step2.completion.json, TD-TC-024448.step3.totals.json<br>TC-024449 → TD-TC-024449.step1.auth-only.json, TD-TC-024449.step2.totals.json<br>TC-024452 → TD-TC-024452.json<br>TC-024455 → TD-TC-024455.step1.auth-only.json, TD-TC-024455.step2.completion.json<br>TC-024456 → TD-TC-024456.step1.auth-only.json, TD-TC-024456.step2.completion.json, TD-TC-024456.step3.reversal.json<br>TC-024457 → TD-TC-024457.step1.auth-only.json, TD-TC-024457.step2.completion.json, TD-TC-024457.step3.timeout-reversal.json<br>TC-024458 → TD-TC-024458.step1.auth-only.json, TD-TC-024458.step2.completion.json<br>TC-024459 → TD-TC-024459.step1.auth-only.json, TD-TC-024459.step2.completion.json<br>TC-024460 → TD-TC-024460.step1.auth-only.json, TD-TC-024460.step2.completion.json, TD-TC-024460.step3.totals.json<br>TC-024461 → TD-TC-024461.step1.auth-only.json, TD-TC-024461.step2.totals.json<br>TC-024465 → TD-TC-024465.step1.return.json, TD-TC-024465.step2.void-return.json<br>TC-024466 → TD-TC-024466.json<br>TC-024469 → TD-TC-024469.step1.return.json, TD-TC-024469.step2.void-return.json<br>TC-024471 → TD-TC-024471.step1.return.json, TD-TC-024471.step2.void-return.json, TD-TC-024471.step3.totals.json<br>TC-024472 → TD-TC-024472.step1.return.json, TD-TC-024472.step2.totals.json<br>TC-024475 → TD-TC-024475.json<br>TC-024478 → TD-TC-024478.step1.return.json, TD-TC-024478.step2.void-return.json<br>TC-024480 → TD-TC-024480.step1.return.json, TD-TC-024480.step2.void-return.json, TD-TC-024480.step3.totals.json<br>TC-024481 → TD-TC-024481.step1.return.json, TD-TC-024481.step2.totals.json<br>TC-024484 → TD-TC-024484.json<br>TC-024487 → TD-TC-024487.step1.return.json, TD-TC-024487.step2.void-return.json<br>TC-024489 → TD-TC-024489.step1.return.json, TD-TC-024489.step2.void-return.json, TD-TC-024489.step3.totals.json<br>TC-024490 → TD-TC-024490.step1.return.json, TD-TC-024490.step2.totals.json<br>TC-024493 → TD-TC-024493.json<br>TC-024496 → TD-TC-024496.step1.return.json, TD-TC-024496.step2.void-return.json<br>TC-024498 → TD-TC-024498.step1.return.json, TD-TC-024498.step2.void-return.json, TD-TC-024498.step3.totals.json<br>TC-024499 → TD-TC-024499.step1.return.json, TD-TC-024499.step2.totals.json<br>TC-024502 → TD-TC-024502.json<br>TC-024505 → TD-TC-024505.step1.return.json, TD-TC-024505.step2.void-return.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024508 → TD-TC-024508.step1.return.json, TD-TC-024508.step2.totals.json<br>TC-024510 → TD-TC-024510.json<br>TC-024513 → TD-TC-024513.step1.return.json, TD-TC-024513.step2.void-return.json<br>TC-024515 → TD-TC-024515.step1.return.json, TD-TC-024515.step2.void-return.json, TD-TC-024515.step3.totals.json<br>TC-024516 → TD-TC-024516.step1.return.json, TD-TC-024516.step2.totals.json<br>TC-024519 → TD-TC-024519.json<br>TC-024520 → TD-TC-024520.json<br>TC-024521 → TD-TC-024521.json<br>TC-024522 → TD-TC-024522.json<br>TC-024523 → TD-TC-024523.json<br>TC-024524 → TD-TC-024524.json<br>TC-024528 → TD-TC-024528.json<br>TC-024531 → TD-TC-024531.json<br>TC-024534 → TD-TC-024534.json<br>TC-024537 → TD-TC-024537.json<br>TC-024540 → TD-TC-024540.json<br>TC-024541 → TD-TC-024541.json<br>TC-024543 → TD-TC-024543.json<br>TC-024544 → TD-TC-024544.json<br>TC-024546 → TD-TC-024546.json<br>TC-024547 → TD-TC-024547.json<br>TC-024549 → TD-TC-024549.json<br>TC-024550 → TD-TC-024550.json<br>TC-024552 → TD-TC-024552.json<br>TC-024553 → TD-TC-024553.json<br>TC-024555 → TD-TC-024555.json<br>TC-024556 → TD-TC-024556.json<br>TC-024557 → TD-TC-024557.json<br>TC-024558 → TD-TC-024558.json<br>TC-024559 → TD-TC-024559.json<br>TC-024578 → TD-TC-024578.json<br>TC-024579 → TD-TC-024579.json<br>TC-024580 → TD-TC-024580.json<br>TC-024581 → TD-TC-024581.json<br>TC-024582 → TD-TC-024582.json<br>TC-024583 → TD-TC-024583.json<br>TC-024584 → TD-TC-024584.json<br>TC-024585 → TD-TC-024585.json<br>TC-024586 → TD-TC-024586.json<br>TC-024587 → TD-TC-024587.json<br>TC-024588 → TD-TC-024588.json<br>TC-024589 → TD-TC-024589.json<br>TC-024590 → TD-TC-024590.json<br>TC-024591 → TD-TC-024591.json<br>TC-024592 → TD-TC-024592.json<br>TC-024593 → TD-TC-024593.json<br>TC-024594 → TD-TC-024594.json<br>TC-024595 → TD-TC-024595.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-024182.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024183** (BR29_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024183.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532323751474596`**<br>• **Card Discretionary Block Data** = **`32041013332177746312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-024183.json line 10](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024183.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-024321 → TD-TC-024321.json<br>TC-024322 → TD-TC-024322.json<br>TC-024323 → TD-TC-024323.json<br>TC-024324 → TD-TC-024324.json<br>TC-024325 → TD-TC-024325.json<br>TC-024326 → TD-TC-024326.json<br>TC-024328 → TD-TC-024328.json<br>TC-024329 → TD-TC-024329.json<br>TC-024330 → TD-TC-024330.json<br>TC-024331 → TD-TC-024331.json<br>TC-024337 → TD-TC-024337.json<br>TC-024338 → TD-TC-024338.json<br>TC-024339 → TD-TC-024339.json<br>TC-024340 → TD-TC-024340.step1.purchase.json, TD-TC-024340.step2.reversal.json<br>TC-024341 → TD-TC-024341.step1.purchase.json, TD-TC-024341.step2.timeout-reversal.json<br>TC-024344 → TD-TC-024344.step1.purchase.json, TD-TC-024344.step2.timeout-reversal.json<br>TC-024345 → TD-TC-024345.step1.purchase.json, TD-TC-024345.step2.timeout-reversal.json<br>TC-024346 → TD-TC-024346.step1.purchase.json, TD-TC-024346.step2.timeout-reversal.json, TD-TC-024346.step3.timeout-reversal.json, TD-TC-024346.step4.timeout-reversal.json<br>TC-024347 → TD-TC-024347.step1.purchase.json, TD-TC-024347.step2.reversal.json, TD-TC-024347.step3.totals.json<br>TC-024348 → TD-TC-024348.step1.purchase.json, TD-TC-024348.step2.totals.json<br>TC-024349 → TD-TC-024349.json<br>TC-024350 → TD-TC-024350.json<br>TC-024353 → TD-TC-024353.json<br>TC-024440 → TD-TC-024440.json<br>TC-024443 → TD-TC-024443.step1.auth-only.json, TD-TC-024443.step2.completion.json<br>TC-024444 → TD-TC-024444.step1.auth-only.json, TD-TC-024444.step2.completion.json, TD-TC-024444.step3.reversal.json<br>TC-024445 → TD-TC-024445.step1.auth-only.json, TD-TC-024445.step2.completion.json, TD-TC-024445.step3.timeout-reversal.json<br>TC-024446 → TD-TC-024446.step1.auth-only.json, TD-TC-024446.step2.completion.json<br>TC-024447 → TD-TC-024447.step1.auth-only.json, TD-TC-024447.step2.completion.json<br>TC-024448 → TD-TC-024448.step1.auth-only.json, TD-TC-024448.step2.completion.json, TD-TC-024448.step3.totals.json<br>TC-024449 → TD-TC-024449.step1.auth-only.json, TD-TC-024449.step2.totals.json<br>TC-024502 → TD-TC-024502.json<br>TC-024505 → TD-TC-024505.step1.return.json, TD-TC-024505.step2.void-return.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024508 → TD-TC-024508.step1.return.json, TD-TC-024508.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569095123792733`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`243211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-024321.json line 58](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-024212 → TD-TC-024212.step1.purchase.json, TD-TC-024212.step2.totals.json<br>TC-024251 → TD-TC-024251.step1.purchase.json, TD-TC-024251.step2.totals.json<br>TC-024284 → TD-TC-024284.step1.purchase.json, TD-TC-024284.step2.totals.json<br>TC-024317 → TD-TC-024317.step1.purchase.json, TD-TC-024317.step2.totals.json<br>TC-024348 → TD-TC-024348.step1.purchase.json, TD-TC-024348.step2.totals.json<br>TC-024383 → TD-TC-024383.step1.purchase.json, TD-TC-024383.step2.totals.json<br>TC-024396 → TD-TC-024396.step1.auth-only.json, TD-TC-024396.step2.completion.json, TD-TC-024396.step3.totals.json<br>TC-024397 → TD-TC-024397.step1.auth-only.json, TD-TC-024397.step2.totals.json<br>TC-024409 → TD-TC-024409.step1.auth-only.json, TD-TC-024409.step2.completion.json, TD-TC-024409.step3.totals.json<br>TC-024410 → TD-TC-024410.step1.auth-only.json, TD-TC-024410.step2.totals.json<br>TC-024422 → TD-TC-024422.step1.auth-only.json, TD-TC-024422.step2.completion.json, TD-TC-024422.step3.totals.json<br>TC-024423 → TD-TC-024423.step1.auth-only.json, TD-TC-024423.step2.totals.json<br>TC-024435 → TD-TC-024435.step1.auth-only.json, TD-TC-024435.step2.completion.json, TD-TC-024435.step3.totals.json<br>TC-024436 → TD-TC-024436.step1.auth-only.json, TD-TC-024436.step2.totals.json<br>TC-024448 → TD-TC-024448.step1.auth-only.json, TD-TC-024448.step2.completion.json, TD-TC-024448.step3.totals.json<br>TC-024449 → TD-TC-024449.step1.auth-only.json, TD-TC-024449.step2.totals.json<br>TC-024460 → TD-TC-024460.step1.auth-only.json, TD-TC-024460.step2.completion.json, TD-TC-024460.step3.totals.json<br>TC-024461 → TD-TC-024461.step1.auth-only.json, TD-TC-024461.step2.totals.json<br>TC-024471 → TD-TC-024471.step1.return.json, TD-TC-024471.step2.void-return.json, TD-TC-024471.step3.totals.json<br>TC-024472 → TD-TC-024472.step1.return.json, TD-TC-024472.step2.totals.json<br>TC-024480 → TD-TC-024480.step1.return.json, TD-TC-024480.step2.void-return.json, TD-TC-024480.step3.totals.json<br>TC-024481 → TD-TC-024481.step1.return.json, TD-TC-024481.step2.totals.json<br>TC-024489 → TD-TC-024489.step1.return.json, TD-TC-024489.step2.void-return.json, TD-TC-024489.step3.totals.json<br>TC-024490 → TD-TC-024490.step1.return.json, TD-TC-024490.step2.totals.json<br>TC-024498 → TD-TC-024498.step1.return.json, TD-TC-024498.step2.void-return.json, TD-TC-024498.step3.totals.json<br>TC-024499 → TD-TC-024499.step1.return.json, TD-TC-024499.step2.totals.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024508 → TD-TC-024508.step1.return.json, TD-TC-024508.step2.totals.json<br>TC-024515 → TD-TC-024515.step1.return.json, TD-TC-024515.step2.void-return.json, TD-TC-024515.step3.totals.json<br>TC-024516 → TD-TC-024516.step1.return.json, TD-TC-024516.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024212** (BR29_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-024212.step1.purchase.json`, `TD-TC-024212.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024212.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560852696818785`**<br>• **Card Discretionary Block Data** = **`28121017874445952612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024212.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`JPK2BEED`**<br>• **Software Version** = **`B6N7VFDX`**<br>• **Firmware Version** = **`IQ1O0EKG`**<br>• **Sequence Number** = **`242122`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-024212.step2.totals.json line 20](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-024219 → TD-TC-024219.json<br>TC-024581 → TD-TC-024581.json<br>TC-024590 → TD-TC-024590.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024219** (BR29_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-024219.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5563414138580940`**<br>• **Card Discretionary Block Data** = **`2911`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-024219.json line 23](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-024218 → TD-TC-024218.json<br>TC-024561 → TD-TC-024561.json<br>TC-024577 → TD-TC-024577.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** premise stated in ATL105<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.81** (printed 10-4), Section 10.1.2 Supported Transaction Types: "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=81>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024218** (BR29_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-024218.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `C` + `001`<br>• **Account Number** = **`5569159583220120`**<br>• **Card Discretionary Block Data** = **`2903`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing. ❌<br>• **Actual** = `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) → declined`; expected Response Code `1` ❌<br>• **Expected** = Remove or rewrite the test around a rule ATL105 states.<br><br>**Corrected version.** premise stated in ATL105<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 33](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-024204 → TD-TC-024204.step1.purchase.json, TD-TC-024204.step2.reversal.json<br>TC-024205 → TD-TC-024205.step1.purchase.json, TD-TC-024205.step2.timeout-reversal.json<br>TC-024206 → TD-TC-024206.step1.purchase.json, TD-TC-024206.step2.timeout-reversal.json, TD-TC-024206.step3.timeout-reversal.json<br>TC-024208 → TD-TC-024208.step1.purchase.json, TD-TC-024208.step2.timeout-reversal.json<br>TC-024209 → TD-TC-024209.step1.purchase.json, TD-TC-024209.step2.timeout-reversal.json<br>TC-024210 → TD-TC-024210.step1.purchase.json, TD-TC-024210.step2.timeout-reversal.json, TD-TC-024210.step3.timeout-reversal.json, TD-TC-024210.step4.timeout-reversal.json<br>TC-024211 → TD-TC-024211.step1.purchase.json, TD-TC-024211.step2.reversal.json, TD-TC-024211.step3.totals.json<br>TC-024219 → TD-TC-024219.json<br>TC-024221 → TD-TC-024221.json<br>TC-024243 → TD-TC-024243.step1.purchase.json, TD-TC-024243.step2.reversal.json<br>TC-024244 → TD-TC-024244.step1.purchase.json, TD-TC-024244.step2.timeout-reversal.json<br>TC-024245 → TD-TC-024245.step1.purchase.json, TD-TC-024245.step2.timeout-reversal.json, TD-TC-024245.step3.timeout-reversal.json<br>TC-024247 → TD-TC-024247.step1.purchase.json, TD-TC-024247.step2.timeout-reversal.json<br>TC-024248 → TD-TC-024248.step1.purchase.json, TD-TC-024248.step2.timeout-reversal.json<br>TC-024249 → TD-TC-024249.step1.purchase.json, TD-TC-024249.step2.timeout-reversal.json, TD-TC-024249.step3.timeout-reversal.json, TD-TC-024249.step4.timeout-reversal.json<br>TC-024250 → TD-TC-024250.step1.purchase.json, TD-TC-024250.step2.reversal.json, TD-TC-024250.step3.totals.json<br>TC-024276 → TD-TC-024276.step1.purchase.json, TD-TC-024276.step2.reversal.json<br>TC-024277 → TD-TC-024277.step1.purchase.json, TD-TC-024277.step2.timeout-reversal.json<br>TC-024278 → TD-TC-024278.step1.purchase.json, TD-TC-024278.step2.timeout-reversal.json, TD-TC-024278.step3.timeout-reversal.json<br>TC-024280 → TD-TC-024280.step1.purchase.json, TD-TC-024280.step2.timeout-reversal.json<br>TC-024281 → TD-TC-024281.step1.purchase.json, TD-TC-024281.step2.timeout-reversal.json<br>TC-024282 → TD-TC-024282.step1.purchase.json, TD-TC-024282.step2.timeout-reversal.json, TD-TC-024282.step3.timeout-reversal.json, TD-TC-024282.step4.timeout-reversal.json<br>TC-024283 → TD-TC-024283.step1.purchase.json, TD-TC-024283.step2.reversal.json, TD-TC-024283.step3.totals.json<br>TC-024309 → TD-TC-024309.step1.purchase.json, TD-TC-024309.step2.reversal.json<br>TC-024310 → TD-TC-024310.step1.purchase.json, TD-TC-024310.step2.timeout-reversal.json<br>TC-024311 → TD-TC-024311.step1.purchase.json, TD-TC-024311.step2.timeout-reversal.json, TD-TC-024311.step3.timeout-reversal.json<br>TC-024313 → TD-TC-024313.step1.purchase.json, TD-TC-024313.step2.timeout-reversal.json<br>TC-024314 → TD-TC-024314.step1.purchase.json, TD-TC-024314.step2.timeout-reversal.json<br>TC-024315 → TD-TC-024315.step1.purchase.json, TD-TC-024315.step2.timeout-reversal.json, TD-TC-024315.step3.timeout-reversal.json, TD-TC-024315.step4.timeout-reversal.json<br>TC-024316 → TD-TC-024316.step1.purchase.json, TD-TC-024316.step2.reversal.json, TD-TC-024316.step3.totals.json<br>TC-024340 → TD-TC-024340.step1.purchase.json, TD-TC-024340.step2.reversal.json<br>TC-024341 → TD-TC-024341.step1.purchase.json, TD-TC-024341.step2.timeout-reversal.json<br>TC-024342 → TD-TC-024342.step1.purchase.json, TD-TC-024342.step2.timeout-reversal.json, TD-TC-024342.step3.timeout-reversal.json<br>TC-024344 → TD-TC-024344.step1.purchase.json, TD-TC-024344.step2.timeout-reversal.json<br>TC-024345 → TD-TC-024345.step1.purchase.json, TD-TC-024345.step2.timeout-reversal.json<br>TC-024346 → TD-TC-024346.step1.purchase.json, TD-TC-024346.step2.timeout-reversal.json, TD-TC-024346.step3.timeout-reversal.json, TD-TC-024346.step4.timeout-reversal.json<br>TC-024347 → TD-TC-024347.step1.purchase.json, TD-TC-024347.step2.reversal.json, TD-TC-024347.step3.totals.json<br>TC-024375 → TD-TC-024375.step1.purchase.json, TD-TC-024375.step2.reversal.json<br>TC-024376 → TD-TC-024376.step1.purchase.json, TD-TC-024376.step2.timeout-reversal.json<br>TC-024377 → TD-TC-024377.step1.purchase.json, TD-TC-024377.step2.timeout-reversal.json, TD-TC-024377.step3.timeout-reversal.json<br>TC-024379 → TD-TC-024379.step1.purchase.json, TD-TC-024379.step2.timeout-reversal.json<br>TC-024380 → TD-TC-024380.step1.purchase.json, TD-TC-024380.step2.timeout-reversal.json<br>TC-024381 → TD-TC-024381.step1.purchase.json, TD-TC-024381.step2.timeout-reversal.json, TD-TC-024381.step3.timeout-reversal.json, TD-TC-024381.step4.timeout-reversal.json<br>TC-024382 → TD-TC-024382.step1.purchase.json, TD-TC-024382.step2.reversal.json, TD-TC-024382.step3.totals.json<br>TC-024392 → TD-TC-024392.step1.auth-only.json, TD-TC-024392.step2.completion.json, TD-TC-024392.step3.reversal.json<br>TC-024393 → TD-TC-024393.step1.auth-only.json, TD-TC-024393.step2.completion.json, TD-TC-024393.step3.timeout-reversal.json<br>TC-024405 → TD-TC-024405.step1.auth-only.json, TD-TC-024405.step2.completion.json, TD-TC-024405.step3.reversal.json<br>TC-024406 → TD-TC-024406.step1.auth-only.json, TD-TC-024406.step2.completion.json, TD-TC-024406.step3.timeout-reversal.json<br>TC-024418 → TD-TC-024418.step1.auth-only.json, TD-TC-024418.step2.completion.json, TD-TC-024418.step3.reversal.json<br>TC-024419 → TD-TC-024419.step1.auth-only.json, TD-TC-024419.step2.completion.json, TD-TC-024419.step3.timeout-reversal.json<br>TC-024431 → TD-TC-024431.step1.auth-only.json, TD-TC-024431.step2.completion.json, TD-TC-024431.step3.reversal.json<br>TC-024432 → TD-TC-024432.step1.auth-only.json, TD-TC-024432.step2.completion.json, TD-TC-024432.step3.timeout-reversal.json<br>TC-024444 → TD-TC-024444.step1.auth-only.json, TD-TC-024444.step2.completion.json, TD-TC-024444.step3.reversal.json<br>TC-024445 → TD-TC-024445.step1.auth-only.json, TD-TC-024445.step2.completion.json, TD-TC-024445.step3.timeout-reversal.json<br>TC-024456 → TD-TC-024456.step1.auth-only.json, TD-TC-024456.step2.completion.json, TD-TC-024456.step3.reversal.json<br>TC-024457 → TD-TC-024457.step1.auth-only.json, TD-TC-024457.step2.completion.json, TD-TC-024457.step3.timeout-reversal.json<br>TC-024465 → TD-TC-024465.step1.return.json, TD-TC-024465.step2.void-return.json<br>TC-024466 → TD-TC-024466.json<br>TC-024467 → TD-TC-024467.step1.return.json, TD-TC-024467.step2.void-return.json<br>TC-024468 → TD-TC-024468.step1.return.json, TD-TC-024468.step2.void-return.json<br>TC-024469 → TD-TC-024469.step1.return.json, TD-TC-024469.step2.void-return.json<br>TC-024470 → TD-TC-024470.step1.return.json, TD-TC-024470.step2.void-return.json, TD-TC-024470.step3.void-return.json<br>TC-024471 → TD-TC-024471.step1.return.json, TD-TC-024471.step2.void-return.json, TD-TC-024471.step3.totals.json<br>TC-024472 → TD-TC-024472.step1.return.json, TD-TC-024472.step2.totals.json<br>TC-024475 → TD-TC-024475.json<br>TC-024476 → TD-TC-024476.step1.return.json, TD-TC-024476.step2.void-return.json<br>TC-024477 → TD-TC-024477.step1.return.json, TD-TC-024477.step2.void-return.json<br>TC-024478 → TD-TC-024478.step1.return.json, TD-TC-024478.step2.void-return.json<br>TC-024479 → TD-TC-024479.step1.return.json, TD-TC-024479.step2.void-return.json, TD-TC-024479.step3.void-return.json<br>TC-024480 → TD-TC-024480.step1.return.json, TD-TC-024480.step2.void-return.json, TD-TC-024480.step3.totals.json<br>TC-024481 → TD-TC-024481.step1.return.json, TD-TC-024481.step2.totals.json<br>TC-024484 → TD-TC-024484.json<br>TC-024485 → TD-TC-024485.step1.return.json, TD-TC-024485.step2.void-return.json<br>TC-024486 → TD-TC-024486.step1.return.json, TD-TC-024486.step2.void-return.json<br>TC-024487 → TD-TC-024487.step1.return.json, TD-TC-024487.step2.void-return.json<br>TC-024488 → TD-TC-024488.step1.return.json, TD-TC-024488.step2.void-return.json, TD-TC-024488.step3.void-return.json<br>TC-024489 → TD-TC-024489.step1.return.json, TD-TC-024489.step2.void-return.json, TD-TC-024489.step3.totals.json<br>TC-024490 → TD-TC-024490.step1.return.json, TD-TC-024490.step2.totals.json<br>TC-024493 → TD-TC-024493.json<br>TC-024494 → TD-TC-024494.step1.return.json, TD-TC-024494.step2.void-return.json<br>TC-024495 → TD-TC-024495.step1.return.json, TD-TC-024495.step2.void-return.json<br>TC-024496 → TD-TC-024496.step1.return.json, TD-TC-024496.step2.void-return.json<br>TC-024497 → TD-TC-024497.step1.return.json, TD-TC-024497.step2.void-return.json, TD-TC-024497.step3.void-return.json<br>TC-024498 → TD-TC-024498.step1.return.json, TD-TC-024498.step2.void-return.json, TD-TC-024498.step3.totals.json<br>TC-024499 → TD-TC-024499.step1.return.json, TD-TC-024499.step2.totals.json<br>TC-024502 → TD-TC-024502.json<br>TC-024503 → TD-TC-024503.step1.return.json, TD-TC-024503.step2.void-return.json<br>TC-024504 → TD-TC-024504.step1.return.json, TD-TC-024504.step2.void-return.json<br>TC-024505 → TD-TC-024505.step1.return.json, TD-TC-024505.step2.void-return.json<br>TC-024506 → TD-TC-024506.step1.return.json, TD-TC-024506.step2.void-return.json, TD-TC-024506.step3.void-return.json<br>TC-024507 → TD-TC-024507.step1.return.json, TD-TC-024507.step2.void-return.json, TD-TC-024507.step3.totals.json<br>TC-024508 → TD-TC-024508.step1.return.json, TD-TC-024508.step2.totals.json<br>TC-024510 → TD-TC-024510.json<br>TC-024511 → TD-TC-024511.step1.return.json, TD-TC-024511.step2.void-return.json<br>TC-024512 → TD-TC-024512.step1.return.json, TD-TC-024512.step2.void-return.json<br>TC-024513 → TD-TC-024513.step1.return.json, TD-TC-024513.step2.void-return.json<br>TC-024514 → TD-TC-024514.step1.return.json, TD-TC-024514.step2.void-return.json, TD-TC-024514.step3.void-return.json<br>TC-024515 → TD-TC-024515.step1.return.json, TD-TC-024515.step2.void-return.json, TD-TC-024515.step3.totals.json<br>TC-024516 → TD-TC-024516.step1.return.json, TD-TC-024516.step2.totals.json<br>TC-024526 → TD-TC-024526.step1.purchase.json, TD-TC-024526.step2.reversal.json, TD-TC-024526.step3.reversal.json<br>TC-024529 → TD-TC-024529.step1.purchase.json, TD-TC-024529.step2.reversal.json, TD-TC-024529.step3.reversal.json<br>TC-024532 → TD-TC-024532.step1.purchase.json, TD-TC-024532.step2.reversal.json, TD-TC-024532.step3.reversal.json<br>TC-024535 → TD-TC-024535.step1.purchase.json, TD-TC-024535.step2.reversal.json, TD-TC-024535.step3.reversal.json<br>TC-024538 → TD-TC-024538.step1.purchase.json, TD-TC-024538.step2.reversal.json, TD-TC-024538.step3.reversal.json<br>TC-024555 → TD-TC-024555.json<br>TC-024556 → TD-TC-024556.json<br>TC-024557 → TD-TC-024557.json<br>TC-024558 → TD-TC-024558.json<br>TC-024559 → TD-TC-024559.json<br>TC-024581 → TD-TC-024581.json<br>TC-024582 → TD-TC-024582.json<br>TC-024590 → TD-TC-024590.json<br>TC-024591 → TD-TC-024591.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-024182.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024204** (BR29_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-024204.step1.purchase.json`, `TD-TC-024204.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-024204.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532514280963220`**<br>• **Card Discretionary Block Data** = **`31051011006620073612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242041`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-024204.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532514280963220`**<br>• **Card Discretionary Block Data** = **`3105`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`242041`**<br>• **Approval Number** = **`1NOM1C`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-024183 → TD-TC-024183.json<br>TC-024190 → TD-TC-024190.json<br>TC-024199 → TD-TC-024199.json<br>TC-024222 → TD-TC-024222.json<br>TC-024229 → TD-TC-024229.json<br>TC-024238 → TD-TC-024238.json<br>TC-024255 → TD-TC-024255.json<br>TC-024262 → TD-TC-024262.json<br>TC-024271 → TD-TC-024271.json<br>TC-024288 → TD-TC-024288.json<br>TC-024295 → TD-TC-024295.json<br>TC-024304 → TD-TC-024304.json<br>TC-024321 → TD-TC-024321.json<br>TC-024328 → TD-TC-024328.json<br>TC-024337 → TD-TC-024337.json<br>TC-024354 → TD-TC-024354.json<br>TC-024361 → TD-TC-024361.json<br>TC-024370 → TD-TC-024370.json<br>TC-024561 → TD-TC-024561.json<br>TC-024562 → TD-TC-024562.json<br>TC-024563 → TD-TC-024563.json<br>TC-024564 → TD-TC-024564.json<br>TC-024565 → TD-TC-024565.json<br>TC-024566 → TD-TC-024566.json<br>TC-024567 → TD-TC-024567.json<br>TC-024568 → TD-TC-024568.json<br>TC-024569 → TD-TC-024569.json<br>TC-024570 → TD-TC-024570.json<br>TC-024571 → TD-TC-024571.json<br>TC-024572 → TD-TC-024572.json<br>TC-024573 → TD-TC-024573.json<br>TC-024574 → TD-TC-024574.json<br>TC-024575 → TD-TC-024575.json<br>TC-024576 → TD-TC-024576.json<br>TC-024577 → TD-TC-024577.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024183** (BR29_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024183.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532323751474596`**<br>• **Card Discretionary Block Data** = **`32041013332177746312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`241831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-024182`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `eb0d79b7`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024182** (BR29_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024182.step1.purchase.json`, `TD-TC-024182.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 product 400 (Appendix F: General merchandise), no Table 078 in Seg 111` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-024183`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Same as TC-024182: Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `1d752093`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024183** (BR29_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024183.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024182: Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-024184`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → ProductCode / Segment 111 Table 078.**<br><br>Same as TC-024182: Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm.<br><br>**Action:** Table 078 sub-table 14 measurement code for Non-Fuel products where required<br><br>**Recorded review:** `74506915`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024184** (BR29_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024184.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → ProductCode / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024182: Worklist main A1 (30-11): Opened TD-TC-024182 (both steps)/024183/024184: non-fuel product 400 in Seg 102 and no Table 078 on an Acormida (BP PayPoint) fleet card; the rule names MasterCard Enhanced Fleet EMV and does not say whether this proprietary fleet program must send Table 078 - SME to confirm. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 measurement code for Non-Fuel products where required

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `cc0a3648`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-024321: Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `137f186f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 034 (response).**<br><br>Same as TC-024321: Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `95ad49d4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 034 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A8 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `bc319db5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-024321: Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `464cddd5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 038 (response).**<br><br>Same as TC-024321: Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `a3b8c3b6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 038 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A9 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `d3c4c3d9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-024321: Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `12cda629`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 039 (response).**<br><br>Same as TC-024321: Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `9060af0d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 039 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A10 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `84eed330`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-024321: Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `5474eba7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 044 (response).**<br><br>Same as TC-024321: Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b28bcd1a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 044 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A11 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `07f18ab7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-024321: Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `060f5c65`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 045 (response).**<br><br>Same as TC-024321: Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2bb8be7d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 045 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A12 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `cf0baaed`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-024321: Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `b5c05ead`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 046 (response).**<br><br>Same as TC-024321: Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `4866f642`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 046 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A13 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `fd0b6840`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-024322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-024321: Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2c4757a1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024322** (BR29_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-024322.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-024323`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 → Table 047 (response).**<br><br>Same as TC-024321: Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request.<br><br>**Action:** response content per the rule<br><br>**Recorded review:** `2bf5e1c4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024323** (BR29_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-024323.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 → Table 047 (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-024321: Worklist main A14 (30-11): Opened TD-TC-024321/024322/024323.json: request Table 049 has only sub-table 02; the rule governs data returned in the response, which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** response content per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-024182`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened TC-024182: the Purchase Reversal step accepts several Response Codes with no stated host setup (precedent C-04 → NEEDS_SME).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `59d25de1`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024182** (BR29_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024182.step1.purchase.json`, `TD-TC-024182.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (no host setup stated)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TC-024182: the Purchase Reversal step accepts several Response Codes with no stated host setup (precedent C-04 → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-024321`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-024321.json: COF entry mode 10 with expiry 1030; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME).<br><br>**Action:** expiry format for entry mode 10<br><br>**Recorded review:** `0c500fe4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024321** (BR29_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-024321.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024321.json → Seg 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1030 (Table 005 = 101, COF)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-024321.json: COF entry mode 10 with expiry 1030; no compendium rule fixes the expiry format for stored credentials (S-xx precedent → NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-024396`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened step 3: the totals send only the FL label; the compendium excludes AO from the grand total but does not say whether an AO bucket remains after the authorization is completed - SME to confirm.<br><br>**Action:** AO bucket presence to confirm<br><br>**Recorded review:** `d9299fd4`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024396** (BR29_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-024396.step1.auth-only.json`, `TD-TC-024396.step2.completion.json`, `TD-TC-024396.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024396.step3.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket sent after AO + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened step 3: the totals send only the FL label; the compendium excludes AO from the grand total but does not say whether an AO bucket remains after the authorization is completed - SME to confirm. ⚠️<br><br>**Step 4: Action.** AO bucket presence to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-024472`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation.<br><br>**Action:** net -1500 for the FL bucket, sign not defined<br><br>**Recorded review:** `cc01ac6b`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024472** (BR29_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-024472.step1.return.json`, `TD-TC-024472.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024472.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `FL count 00001, amount 00000000, grand total 00000000 after an approved 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both steps: the return gives +count/-amount and ATL105 defines no sign for a negative totals amount; the sidecar declares the totals as awaiting values - SME to confirm the representation. ⚠️<br><br>**Step 4: Action.** net -1500 for the FL bucket, sign not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-024198 → TD-TC-024198.step1.purchase.json, TD-TC-024198.step2.timeout-reversal.json<br>TC-024235 → TD-TC-024235.step1.purchase.json, TD-TC-024235.step2.reversal.json<br>TC-024237 → TD-TC-024237.step1.purchase.json, TD-TC-024237.step2.timeout-reversal.json<br>TC-024268 → TD-TC-024268.step1.purchase.json, TD-TC-024268.step2.reversal.json<br>TC-024270 → TD-TC-024270.step1.purchase.json, TD-TC-024270.step2.timeout-reversal.json<br>TC-024301 → TD-TC-024301.step1.purchase.json, TD-TC-024301.step2.reversal.json<br>TC-024303 → TD-TC-024303.step1.purchase.json, TD-TC-024303.step2.timeout-reversal.json<br>TC-024334 → TD-TC-024334.step1.purchase.json, TD-TC-024334.step2.reversal.json<br>TC-024336 → TD-TC-024336.step1.purchase.json, TD-TC-024336.step2.timeout-reversal.json<br>TC-024367 → TD-TC-024367.step1.purchase.json, TD-TC-024367.step2.reversal.json<br>TC-024369 → TD-TC-024369.step1.purchase.json, TD-TC-024369.step2.timeout-reversal.json<br>TC-024390 → TD-TC-024390.step1.auth-only.json, TD-TC-024390.step2.completion.json<br>TC-024403 → TD-TC-024403.step1.auth-only.json, TD-TC-024403.step2.completion.json<br>TC-024416 → TD-TC-024416.step1.auth-only.json, TD-TC-024416.step2.completion.json<br>TC-024429 → TD-TC-024429.step1.auth-only.json, TD-TC-024429.step2.completion.json<br>TC-024442 → TD-TC-024442.step1.auth-only.json, TD-TC-024442.step2.completion.json<br>TC-024454 → TD-TC-024454.step1.auth-only.json, TD-TC-024454.step2.completion.json<br>TC-024468 → TD-TC-024468.step1.return.json, TD-TC-024468.step2.void-return.json<br>TC-024477 → TD-TC-024477.step1.return.json, TD-TC-024477.step2.void-return.json<br>TC-024486 → TD-TC-024486.step1.return.json, TD-TC-024486.step2.void-return.json<br>TC-024495 → TD-TC-024495.step1.return.json, TD-TC-024495.step2.void-return.json<br>TC-024504 → TD-TC-024504.step1.return.json, TD-TC-024504.step2.void-return.json<br>TC-024512 → TD-TC-024512.step1.return.json, TD-TC-024512.step2.void-return.json<br>TC-024571 → TD-TC-024571.json<br>TC-024572 → TD-TC-024572.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024198** (BR29_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024198.step1.purchase.json`, `TD-TC-024198.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024198.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**Main**<br>`TC-024195`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps and Appendix E (code E-2b 001 = BUYPASS fleet, Fleet; no Acormida/BP-specific code on compendium p.274-275): a fleet Card Type on an Acormida (BP PayPoint) fleet card is consistent, and no rule requires 020 Credit, so this is not a second broken rule.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `957a9612`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024195** (BR29_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-024195.step1.purchase.json`, `TD-TC-024195.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024195.step1.purchase.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 = BUYPASS fleet)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps and Appendix E (code E-2b 001 = BUYPASS fleet, Fleet; no Acormida/BP-specific code on compendium p.274-275): a fleet Card Type on an Acormida (BP PayPoint) fleet card is consistent, and no rule requires 020 Credit, so this is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**Main**<br>`TC-024182`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened both steps and Appendix E (code E-2b 001 = BUYPASS fleet, Fleet): an Acormida (BP PayPoint) fleet card sending the fleet Card Type with a Fleet Data segment is consistent; no rule found requiring 020 Credit.<br><br>**Conclusion:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `ad7f81d2`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024182** (BR29_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-024182.step1.purchase.json`, `TD-TC-024182.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024182.step1.purchase.json → Seg 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 = BUYPASS fleet)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both steps and Appendix E (code E-2b 001 = BUYPASS fleet, Fleet): an Acormida (BP PayPoint) fleet card sending the fleet Card Type with a Fleet Data segment is consistent; no rule found requiring 020 Credit.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**Main**<br>`TC-024196`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br><br>**Conclusion:** a second real terminal of the merchant<br><br>**Recorded review:** `56f07336`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acormida_bp_paypoint_fleet/Acormida_(BP_PayPoint)_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-024196** (BR29_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-024196.step1.purchase.json`, `TD-TC-024196.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-024196.step2.reversal.json → Seg 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: step 2 changes only the Terminal Identifier (generated placeholder); part D decision (ba_dev_filter C-07) classes the generated 'different terminal' as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second real terminal of the merchant

</td>
</tr>
</tbody>
</table>
