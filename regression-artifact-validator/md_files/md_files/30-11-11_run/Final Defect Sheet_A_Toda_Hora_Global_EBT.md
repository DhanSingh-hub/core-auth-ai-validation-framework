# Run Set 30-11-2026: Defect Sheet (A Toda Hora Global EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-a4a56ea75f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_global_ebt:main:20261130-221547-3816ef` (status `finalized`)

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

**Main:** [A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md>)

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

13-38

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

39-42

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (25 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-38

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

39-42

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

18 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `a_toda_hora_global_ebt@20261130-221547-3816ef`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-040526 → TD-TC-040526.step1.purchase.json, TD-TC-040526.step2.reversal.json<br>TC-040527 → TD-TC-040527.step1.purchase.json, TD-TC-040527.step2.reversal.json<br>TC-040528 → TD-TC-040528.step1.purchase.json, TD-TC-040528.step2.timeout-reversal.json<br>TC-040529 → TD-TC-040529.step1.purchase.json, TD-TC-040529.step2.timeout-reversal.json<br>TC-040534 → TD-TC-040534.step1.purchase.json, TD-TC-040534.step2.reversal.json<br>TC-040535 → TD-TC-040535.step1.purchase.json, TD-TC-040535.step2.timeout-reversal.json<br>TC-040536 → TD-TC-040536.step1.purchase.json, TD-TC-040536.step2.timeout-reversal.json, TD-TC-040536.step3.timeout-reversal.json<br>TC-040537 → TD-TC-040537.step1.purchase.json, TD-TC-040537.step2.timeout-reversal.json<br>TC-040538 → TD-TC-040538.step1.purchase.json, TD-TC-040538.step2.timeout-reversal.json<br>TC-040539 → TD-TC-040539.step1.purchase.json, TD-TC-040539.step2.timeout-reversal.json<br>TC-040540 → TD-TC-040540.step1.purchase.json, TD-TC-040540.step2.timeout-reversal.json, TD-TC-040540.step3.timeout-reversal.json, TD-TC-040540.step4.timeout-reversal.json<br>TC-040541 → TD-TC-040541.step1.purchase.json, TD-TC-040541.step2.reversal.json, TD-TC-040541.step3.totals.json<br>TC-040559 → TD-TC-040559.step1.purchase.json, TD-TC-040559.step2.reversal.json<br>TC-040560 → TD-TC-040560.step1.purchase.json, TD-TC-040560.step2.reversal.json<br>TC-040561 → TD-TC-040561.step1.purchase.json, TD-TC-040561.step2.timeout-reversal.json<br>TC-040562 → TD-TC-040562.step1.purchase.json, TD-TC-040562.step2.timeout-reversal.json<br>TC-040567 → TD-TC-040567.step1.purchase.json, TD-TC-040567.step2.reversal.json<br>TC-040568 → TD-TC-040568.step1.purchase.json, TD-TC-040568.step2.timeout-reversal.json<br>TC-040569 → TD-TC-040569.step1.purchase.json, TD-TC-040569.step2.timeout-reversal.json, TD-TC-040569.step3.timeout-reversal.json<br>TC-040570 → TD-TC-040570.step1.purchase.json, TD-TC-040570.step2.timeout-reversal.json<br>TC-040571 → TD-TC-040571.step1.purchase.json, TD-TC-040571.step2.timeout-reversal.json<br>TC-040572 → TD-TC-040572.step1.purchase.json, TD-TC-040572.step2.timeout-reversal.json<br>TC-040573 → TD-TC-040573.step1.purchase.json, TD-TC-040573.step2.timeout-reversal.json, TD-TC-040573.step3.timeout-reversal.json, TD-TC-040573.step4.timeout-reversal.json<br>TC-040574 → TD-TC-040574.step1.purchase.json, TD-TC-040574.step2.reversal.json, TD-TC-040574.step3.totals.json<br>TC-040592 → TD-TC-040592.step1.purchase.json, TD-TC-040592.step2.reversal.json<br>TC-040593 → TD-TC-040593.step1.purchase.json, TD-TC-040593.step2.reversal.json<br>TC-040594 → TD-TC-040594.step1.purchase.json, TD-TC-040594.step2.timeout-reversal.json<br>TC-040595 → TD-TC-040595.step1.purchase.json, TD-TC-040595.step2.timeout-reversal.json<br>TC-040599 → TD-TC-040599.step1.purchase.json, TD-TC-040599.step2.reversal.json<br>TC-040600 → TD-TC-040600.step1.purchase.json, TD-TC-040600.step2.timeout-reversal.json<br>TC-040601 → TD-TC-040601.step1.purchase.json, TD-TC-040601.step2.timeout-reversal.json, TD-TC-040601.step3.timeout-reversal.json<br>TC-040602 → TD-TC-040602.step1.purchase.json, TD-TC-040602.step2.timeout-reversal.json<br>TC-040603 → TD-TC-040603.step1.purchase.json, TD-TC-040603.step2.timeout-reversal.json<br>TC-040604 → TD-TC-040604.step1.purchase.json, TD-TC-040604.step2.timeout-reversal.json<br>TC-040605 → TD-TC-040605.step1.purchase.json, TD-TC-040605.step2.timeout-reversal.json, TD-TC-040605.step3.timeout-reversal.json, TD-TC-040605.step4.timeout-reversal.json<br>TC-040606 → TD-TC-040606.step1.purchase.json, TD-TC-040606.step2.reversal.json, TD-TC-040606.step3.totals.json<br>TC-040683 → TD-TC-040683.step1.return.json, TD-TC-040683.step2.void-return.json<br>TC-040684 → TD-TC-040684.step1.return.json, TD-TC-040684.step2.void-return.json<br>TC-040685 → TD-TC-040685.step1.return.json, TD-TC-040685.step2.void-return.json<br>TC-040686 → TD-TC-040686.step1.return.json, TD-TC-040686.step2.void-return.json, TD-TC-040686.step3.void-return.json<br>TC-040687 → TD-TC-040687.step1.return.json, TD-TC-040687.step2.void-return.json, TD-TC-040687.step3.totals.json<br>TC-040691 → TD-TC-040691.step1.return.json, TD-TC-040691.step2.void-return.json<br>TC-040692 → TD-TC-040692.step1.return.json, TD-TC-040692.step2.void-return.json<br>TC-040693 → TD-TC-040693.step1.return.json, TD-TC-040693.step2.void-return.json<br>TC-040694 → TD-TC-040694.step1.return.json, TD-TC-040694.step2.void-return.json, TD-TC-040694.step3.void-return.json<br>TC-040695 → TD-TC-040695.step1.return.json, TD-TC-040695.step2.void-return.json, TD-TC-040695.step3.totals.json<br>TC-040699 → TD-TC-040699.step1.return.json, TD-TC-040699.step2.void-return.json<br>TC-040700 → TD-TC-040700.step1.return.json, TD-TC-040700.step2.void-return.json<br>TC-040701 → TD-TC-040701.step1.return.json, TD-TC-040701.step2.void-return.json<br>TC-040702 → TD-TC-040702.step1.return.json, TD-TC-040702.step2.void-return.json, TD-TC-040702.step3.void-return.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040758 → TD-TC-040758.step1.purchase.json, TD-TC-040758.step2.reversal.json, TD-TC-040758.step3.reversal.json<br>TC-040760 → TD-TC-040760.step1.purchase.json, TD-TC-040760.step2.reversal.json, TD-TC-040760.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-040526.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1127' (November 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2711'; the file repeats '1127', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2711<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040526** (BR70_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040526.step1.purchase.json`, `TD-TC-040526.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040526.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560939572765550`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Encrypted PIN Block Data** = **`014EAB67AC8A9C7415D91250B258CB99CCD9`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`405261`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-040526.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560939572765550`**<br>• **Card Discretionary Block Data** = **`1127`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`M9CL18`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-040526.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1127' (November 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2711'; the file repeats '1127', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `1127` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2711` - the expiry as YYMM (the original's MMYY `1127` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2711<br><br>**Check by hand:** step 2, [TD-TC-040526.step2.reversal.json line 15](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040526.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-040382 → TD-TC-040382.step1.purchase.json, TD-TC-040382.step2.reversal.json<br>TC-040383 → TD-TC-040383.step1.purchase.json, TD-TC-040383.step2.timeout-reversal.json<br>TC-040384 → TD-TC-040384.step1.purchase.json, TD-TC-040384.step2.timeout-reversal.json<br>TC-040391 → TD-TC-040391.step1.purchase.json, TD-TC-040391.step2.timeout-reversal.json, TD-TC-040391.step3.timeout-reversal.json<br>TC-040392 → TD-TC-040392.step1.purchase.json, TD-TC-040392.step2.timeout-reversal.json<br>TC-040418 → TD-TC-040418.step1.purchase.json, TD-TC-040418.step2.reversal.json<br>TC-040419 → TD-TC-040419.step1.purchase.json, TD-TC-040419.step2.reversal.json<br>TC-040420 → TD-TC-040420.step1.purchase.json, TD-TC-040420.step2.timeout-reversal.json<br>TC-040421 → TD-TC-040421.step1.purchase.json, TD-TC-040421.step2.timeout-reversal.json<br>TC-040429 → TD-TC-040429.step1.purchase.json, TD-TC-040429.step2.timeout-reversal.json, TD-TC-040429.step3.timeout-reversal.json<br>TC-040430 → TD-TC-040430.step1.purchase.json, TD-TC-040430.step2.timeout-reversal.json<br>TC-040454 → TD-TC-040454.step1.purchase.json, TD-TC-040454.step2.reversal.json<br>TC-040455 → TD-TC-040455.step1.purchase.json, TD-TC-040455.step2.reversal.json<br>TC-040456 → TD-TC-040456.step1.purchase.json, TD-TC-040456.step2.timeout-reversal.json<br>TC-040457 → TD-TC-040457.step1.purchase.json, TD-TC-040457.step2.timeout-reversal.json<br>TC-040464 → TD-TC-040464.step1.purchase.json, TD-TC-040464.step2.timeout-reversal.json, TD-TC-040464.step3.timeout-reversal.json<br>TC-040465 → TD-TC-040465.step1.purchase.json, TD-TC-040465.step2.timeout-reversal.json<br>TC-040479 → TD-TC-040479.json<br>TC-040493 → TD-TC-040493.step1.purchase.json, TD-TC-040493.step2.reversal.json<br>TC-040494 → TD-TC-040494.step1.purchase.json, TD-TC-040494.step2.reversal.json<br>TC-040495 → TD-TC-040495.step1.purchase.json, TD-TC-040495.step2.timeout-reversal.json<br>TC-040496 → TD-TC-040496.step1.purchase.json, TD-TC-040496.step2.timeout-reversal.json<br>TC-040503 → TD-TC-040503.step1.purchase.json, TD-TC-040503.step2.timeout-reversal.json, TD-TC-040503.step3.timeout-reversal.json<br>TC-040504 → TD-TC-040504.step1.purchase.json, TD-TC-040504.step2.timeout-reversal.json<br>TC-040526 → TD-TC-040526.step1.purchase.json, TD-TC-040526.step2.reversal.json<br>TC-040527 → TD-TC-040527.step1.purchase.json, TD-TC-040527.step2.reversal.json<br>TC-040528 → TD-TC-040528.step1.purchase.json, TD-TC-040528.step2.timeout-reversal.json<br>TC-040529 → TD-TC-040529.step1.purchase.json, TD-TC-040529.step2.timeout-reversal.json<br>TC-040536 → TD-TC-040536.step1.purchase.json, TD-TC-040536.step2.timeout-reversal.json, TD-TC-040536.step3.timeout-reversal.json<br>TC-040537 → TD-TC-040537.step1.purchase.json, TD-TC-040537.step2.timeout-reversal.json<br>TC-040559 → TD-TC-040559.step1.purchase.json, TD-TC-040559.step2.reversal.json<br>TC-040560 → TD-TC-040560.step1.purchase.json, TD-TC-040560.step2.reversal.json<br>TC-040561 → TD-TC-040561.step1.purchase.json, TD-TC-040561.step2.timeout-reversal.json<br>TC-040562 → TD-TC-040562.step1.purchase.json, TD-TC-040562.step2.timeout-reversal.json<br>TC-040569 → TD-TC-040569.step1.purchase.json, TD-TC-040569.step2.timeout-reversal.json, TD-TC-040569.step3.timeout-reversal.json<br>TC-040570 → TD-TC-040570.step1.purchase.json, TD-TC-040570.step2.timeout-reversal.json<br>TC-040592 → TD-TC-040592.step1.purchase.json, TD-TC-040592.step2.reversal.json<br>TC-040593 → TD-TC-040593.step1.purchase.json, TD-TC-040593.step2.reversal.json<br>TC-040594 → TD-TC-040594.step1.purchase.json, TD-TC-040594.step2.timeout-reversal.json<br>TC-040595 → TD-TC-040595.step1.purchase.json, TD-TC-040595.step2.timeout-reversal.json<br>TC-040601 → TD-TC-040601.step1.purchase.json, TD-TC-040601.step2.timeout-reversal.json, TD-TC-040601.step3.timeout-reversal.json<br>TC-040602 → TD-TC-040602.step1.purchase.json, TD-TC-040602.step2.timeout-reversal.json<br>TC-040625 → TD-TC-040625.step1.purchase.json, TD-TC-040625.step2.reversal.json<br>TC-040626 → TD-TC-040626.step1.purchase.json, TD-TC-040626.step2.reversal.json<br>TC-040627 → TD-TC-040627.step1.purchase.json, TD-TC-040627.step2.timeout-reversal.json<br>TC-040628 → TD-TC-040628.step1.purchase.json, TD-TC-040628.step2.timeout-reversal.json<br>TC-040635 → TD-TC-040635.step1.purchase.json, TD-TC-040635.step2.timeout-reversal.json, TD-TC-040635.step3.timeout-reversal.json<br>TC-040636 → TD-TC-040636.step1.purchase.json, TD-TC-040636.step2.timeout-reversal.json<br>TC-040648 → TD-TC-040648.step1.return.json, TD-TC-040648.step2.void-return.json<br>TC-040649 → TD-TC-040649.step1.return.json, TD-TC-040649.step2.void-return.json<br>TC-040651 → TD-TC-040651.step1.return.json, TD-TC-040651.step2.void-return.json, TD-TC-040651.step3.void-return.json<br>TC-040657 → TD-TC-040657.step1.return.json, TD-TC-040657.step2.void-return.json<br>TC-040658 → TD-TC-040658.step1.return.json, TD-TC-040658.step2.void-return.json<br>TC-040660 → TD-TC-040660.step1.return.json, TD-TC-040660.step2.void-return.json, TD-TC-040660.step3.void-return.json<br>TC-040667 → TD-TC-040667.step1.return.json, TD-TC-040667.step2.void-return.json<br>TC-040668 → TD-TC-040668.step1.return.json, TD-TC-040668.step2.void-return.json<br>TC-040670 → TD-TC-040670.step1.return.json, TD-TC-040670.step2.void-return.json, TD-TC-040670.step3.void-return.json<br>TC-040675 → TD-TC-040675.step1.return.json, TD-TC-040675.step2.void-return.json<br>TC-040676 → TD-TC-040676.step1.return.json, TD-TC-040676.step2.void-return.json<br>TC-040678 → TD-TC-040678.step1.return.json, TD-TC-040678.step2.void-return.json, TD-TC-040678.step3.void-return.json<br>TC-040683 → TD-TC-040683.step1.return.json, TD-TC-040683.step2.void-return.json<br>TC-040684 → TD-TC-040684.step1.return.json, TD-TC-040684.step2.void-return.json<br>TC-040686 → TD-TC-040686.step1.return.json, TD-TC-040686.step2.void-return.json, TD-TC-040686.step3.void-return.json<br>TC-040691 → TD-TC-040691.step1.return.json, TD-TC-040691.step2.void-return.json<br>TC-040692 → TD-TC-040692.step1.return.json, TD-TC-040692.step2.void-return.json<br>TC-040694 → TD-TC-040694.step1.return.json, TD-TC-040694.step2.void-return.json, TD-TC-040694.step3.void-return.json<br>TC-040699 → TD-TC-040699.step1.return.json, TD-TC-040699.step2.void-return.json<br>TC-040700 → TD-TC-040700.step1.return.json, TD-TC-040700.step2.void-return.json<br>TC-040702 → TD-TC-040702.step1.return.json, TD-TC-040702.step2.void-return.json, TD-TC-040702.step3.void-return.json<br>TC-040707 → TD-TC-040707.step1.return.json, TD-TC-040707.step2.void-return.json<br>TC-040708 → TD-TC-040708.step1.return.json, TD-TC-040708.step2.void-return.json<br>TC-040710 → TD-TC-040710.step1.return.json, TD-TC-040710.step2.void-return.json, TD-TC-040710.step3.void-return.json<br>TC-040748 → TD-TC-040748.step1.purchase.json, TD-TC-040748.step2.reversal.json, TD-TC-040748.step3.reversal.json<br>TC-040751 → TD-TC-040751.step1.purchase.json, TD-TC-040751.step2.reversal.json, TD-TC-040751.step3.reversal.json<br>TC-040754 → TD-TC-040754.step1.purchase.json, TD-TC-040754.step2.reversal.json, TD-TC-040754.step3.reversal.json<br>TC-040756 → TD-TC-040756.step1.purchase.json, TD-TC-040756.step2.reversal.json, TD-TC-040756.step3.reversal.json<br>TC-040758 → TD-TC-040758.step1.purchase.json, TD-TC-040758.step2.reversal.json, TD-TC-040758.step3.reversal.json<br>TC-040760 → TD-TC-040760.step1.purchase.json, TD-TC-040760.step2.reversal.json, TD-TC-040760.step3.reversal.json<br>TC-040762 → TD-TC-040762.step1.purchase.json, TD-TC-040762.step2.reversal.json, TD-TC-040762.step3.reversal.json<br>TC-040777 → TD-TC-040777.json<br>TC-040778 → TD-TC-040778.json<br>TC-040779 → TD-TC-040779.json<br>TC-040780 → TD-TC-040780.json<br>TC-040781 → TD-TC-040781.json<br>TC-040782 → TD-TC-040782.json<br>TC-040783 → TD-TC-040783.json<br>TC-040788 → TD-TC-040788.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040381.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040382** (BR70_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040382.step1.purchase.json`, `TD-TC-040382.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040382.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5532536576233737`**<br>• **Card Discretionary Block Data** = **`28012013325193012410`**<br>• **Encrypted PIN Block Data** = **`5915EA21F849BCE2B532FBD54A2C18F64E0F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403821`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040382.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532536576233737`**<br>• **Card Discretionary Block Data** = **`2801`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403821`**<br>• **Approval Number** = **`AAY2N7`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-040382.step1.purchase.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040382.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-040592 → TD-TC-040592.step1.purchase.json, TD-TC-040592.step2.reversal.json<br>TC-040593 → TD-TC-040593.step1.purchase.json, TD-TC-040593.step2.reversal.json<br>TC-040594 → TD-TC-040594.step1.purchase.json, TD-TC-040594.step2.timeout-reversal.json<br>TC-040595 → TD-TC-040595.step1.purchase.json, TD-TC-040595.step2.timeout-reversal.json<br>TC-040601 → TD-TC-040601.step1.purchase.json, TD-TC-040601.step2.timeout-reversal.json, TD-TC-040601.step3.timeout-reversal.json<br>TC-040602 → TD-TC-040602.step1.purchase.json, TD-TC-040602.step2.timeout-reversal.json<br>TC-040699 → TD-TC-040699.step1.return.json, TD-TC-040699.step2.void-return.json<br>TC-040700 → TD-TC-040700.step1.return.json, TD-TC-040700.step2.void-return.json<br>TC-040702 → TD-TC-040702.step1.return.json, TD-TC-040702.step2.void-return.json, TD-TC-040702.step3.void-return.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040592** (BR70_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040592.step1.purchase.json`, `TD-TC-040592.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040592.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568611519421769`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Encrypted PIN Block Data** = **`0096D6A00717AAFEDEA184EB13612C17B78A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`405921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-040592.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5568611519421769`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LP98S1`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-040592.step1.purchase.json line 27](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040592.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**7 TCs** (Main)<br>TC-040661 → TD-TC-040661.step1.return.json, TD-TC-040661.step2.void-return.json, TD-TC-040661.step3.totals.json<br>TC-040671 → TD-TC-040671.step1.return.json, TD-TC-040671.step2.void-return.json, TD-TC-040671.step3.totals.json<br>TC-040679 → TD-TC-040679.step1.return.json, TD-TC-040679.step2.void-return.json, TD-TC-040679.step3.totals.json<br>TC-040687 → TD-TC-040687.step1.return.json, TD-TC-040687.step2.void-return.json, TD-TC-040687.step3.totals.json<br>TC-040695 → TD-TC-040695.step1.return.json, TD-TC-040695.step2.void-return.json, TD-TC-040695.step3.totals.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040711 → TD-TC-040711.step1.return.json, TD-TC-040711.step2.void-return.json, TD-TC-040711.step3.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>**What the checker reports:** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-040652.<br><br>**Fix:** Leave out the EF bucket and send Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040661** (BR70_TS10_TC6)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-040661.step1.return.json`, `TD-TC-040661.step2.void-return.json`, `TD-TC-040661.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040661.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5560856840043828`**<br>• **Card Discretionary Block Data** = **`29042012942781414110`**<br>• **Encrypted PIN Block Data** = **`E27C3D50FF8D8B96095A01A3691B7B2A114A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`406611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040661.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5560856840043828`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`406611`**<br>• **Approval Number** = **`QDXM72`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-040661.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`M5HAAD1A`**<br>• **Software Version** = **`V6PMXD9W`**<br>• **Firmware Version** = **`M7P2P7XO`**<br>• **Sequence Number** = **`406612`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**The question.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ⚠️<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ⚠️<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Leave out the EF bucket and send Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-040661.step3.totals.json line 5](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040661.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-040370 → TD-TC-040370.json<br>TC-040371 → TD-TC-040371.json<br>TC-040372 → TD-TC-040372.json<br>TC-040373 → TD-TC-040373.json<br>TC-040374 → TD-TC-040374.json<br>TC-040375 → TD-TC-040375.json<br>TC-040376 → TD-TC-040376.json<br>TC-040377 → TD-TC-040377.json<br>TC-040378 → TD-TC-040378.json<br>TC-040379 → TD-TC-040379.json<br>TC-040380 → TD-TC-040380.json<br>TC-040385 → TD-TC-040385.json<br>TC-040386 → TD-TC-040386.json<br>TC-040387 → TD-TC-040387.json<br>TC-040388 → TD-TC-040388.json<br>TC-040389 → TD-TC-040389.step1.purchase.json, TD-TC-040389.step2.reversal.json<br>TC-040390 → TD-TC-040390.step1.purchase.json, TD-TC-040390.step2.timeout-reversal.json<br>TC-040393 → TD-TC-040393.step1.purchase.json, TD-TC-040393.step2.timeout-reversal.json<br>TC-040394 → TD-TC-040394.step1.purchase.json, TD-TC-040394.step2.timeout-reversal.json<br>TC-040395 → TD-TC-040395.step1.purchase.json, TD-TC-040395.step2.timeout-reversal.json, TD-TC-040395.step3.timeout-reversal.json, TD-TC-040395.step4.timeout-reversal.json<br>TC-040396 → TD-TC-040396.step1.purchase.json, TD-TC-040396.step2.reversal.json, TD-TC-040396.step3.totals.json<br>TC-040397 → TD-TC-040397.step1.purchase.json, TD-TC-040397.step2.totals.json<br>TC-040398 → TD-TC-040398.json<br>TC-040399 → TD-TC-040399.json<br>TC-040400 → TD-TC-040400.json<br>TC-040401 → TD-TC-040401.json<br>TC-040402 → TD-TC-040402.json<br>TC-040403 → TD-TC-040403.json<br>TC-040405 → TD-TC-040405.json<br>TC-040406 → TD-TC-040406.json<br>TC-040407 → TD-TC-040407.json<br>TC-040408 → TD-TC-040408.json<br>TC-040409 → TD-TC-040409.json<br>TC-040410 → TD-TC-040410.json<br>TC-040411 → TD-TC-040411.json<br>TC-040412 → TD-TC-040412.json<br>TC-040413 → TD-TC-040413.json<br>TC-040414 → TD-TC-040414.json<br>TC-040415 → TD-TC-040415.json<br>TC-040416 → TD-TC-040416.json<br>TC-040417 → TD-TC-040417.json<br>TC-040422 → TD-TC-040422.json<br>TC-040423 → TD-TC-040423.json<br>TC-040424 → TD-TC-040424.json<br>TC-040425 → TD-TC-040425.json<br>TC-040426 → TD-TC-040426.json<br>TC-040427 → TD-TC-040427.step1.purchase.json, TD-TC-040427.step2.reversal.json<br>TC-040428 → TD-TC-040428.step1.purchase.json, TD-TC-040428.step2.timeout-reversal.json<br>TC-040431 → TD-TC-040431.step1.purchase.json, TD-TC-040431.step2.timeout-reversal.json<br>TC-040432 → TD-TC-040432.step1.purchase.json, TD-TC-040432.step2.timeout-reversal.json<br>TC-040433 → TD-TC-040433.step1.purchase.json, TD-TC-040433.step2.timeout-reversal.json, TD-TC-040433.step3.timeout-reversal.json, TD-TC-040433.step4.timeout-reversal.json<br>TC-040434 → TD-TC-040434.step1.purchase.json, TD-TC-040434.step2.reversal.json, TD-TC-040434.step3.totals.json<br>TC-040435 → TD-TC-040435.step1.purchase.json, TD-TC-040435.step2.totals.json<br>TC-040436 → TD-TC-040436.json<br>TC-040437 → TD-TC-040437.json<br>TC-040438 → TD-TC-040438.json<br>TC-040439 → TD-TC-040439.json<br>TC-040441 → TD-TC-040441.json<br>TC-040442 → TD-TC-040442.step1.purchase.json, TD-TC-040442.step2.reversal.json<br>TC-040443 → TD-TC-040443.json<br>TC-040445 → TD-TC-040445.json<br>TC-040446 → TD-TC-040446.json<br>TC-040447 → TD-TC-040447.json<br>TC-040448 → TD-TC-040448.json<br>TC-040450 → TD-TC-040450.json<br>TC-040451 → TD-TC-040451.json<br>TC-040452 → TD-TC-040452.json<br>TC-040453 → TD-TC-040453.json<br>TC-040458 → TD-TC-040458.json<br>TC-040460 → TD-TC-040460.json<br>TC-040461 → TD-TC-040461.json<br>TC-040462 → TD-TC-040462.step1.purchase.json, TD-TC-040462.step2.reversal.json<br>TC-040463 → TD-TC-040463.step1.purchase.json, TD-TC-040463.step2.timeout-reversal.json<br>TC-040466 → TD-TC-040466.step1.purchase.json, TD-TC-040466.step2.timeout-reversal.json<br>TC-040467 → TD-TC-040467.step1.purchase.json, TD-TC-040467.step2.timeout-reversal.json<br>TC-040468 → TD-TC-040468.step1.purchase.json, TD-TC-040468.step2.timeout-reversal.json, TD-TC-040468.step3.timeout-reversal.json, TD-TC-040468.step4.timeout-reversal.json<br>TC-040469 → TD-TC-040469.step1.purchase.json, TD-TC-040469.step2.reversal.json, TD-TC-040469.step3.totals.json<br>TC-040470 → TD-TC-040470.step1.purchase.json, TD-TC-040470.step2.totals.json<br>TC-040472 → TD-TC-040472.json<br>TC-040473 → TD-TC-040473.json<br>TC-040476 → TD-TC-040476.json<br>TC-040477 → TD-TC-040477.json<br>TC-040478 → TD-TC-040478.json<br>TC-040480 → TD-TC-040480.json<br>TC-040481 → TD-TC-040481.json<br>TC-040482 → TD-TC-040482.json<br>TC-040484 → TD-TC-040484.json<br>TC-040485 → TD-TC-040485.json<br>TC-040486 → TD-TC-040486.json<br>TC-040487 → TD-TC-040487.json<br>TC-040489 → TD-TC-040489.json<br>TC-040490 → TD-TC-040490.json<br>TC-040491 → TD-TC-040491.json<br>TC-040492 → TD-TC-040492.json<br>TC-040497 → TD-TC-040497.json<br>TC-040499 → TD-TC-040499.json<br>TC-040500 → TD-TC-040500.json<br>TC-040501 → TD-TC-040501.step1.purchase.json, TD-TC-040501.step2.reversal.json<br>TC-040502 → TD-TC-040502.step1.purchase.json, TD-TC-040502.step2.timeout-reversal.json<br>TC-040505 → TD-TC-040505.step1.purchase.json, TD-TC-040505.step2.timeout-reversal.json<br>TC-040506 → TD-TC-040506.step1.purchase.json, TD-TC-040506.step2.timeout-reversal.json<br>TC-040507 → TD-TC-040507.step1.purchase.json, TD-TC-040507.step2.timeout-reversal.json, TD-TC-040507.step3.timeout-reversal.json, TD-TC-040507.step4.timeout-reversal.json<br>TC-040508 → TD-TC-040508.step1.purchase.json, TD-TC-040508.step2.reversal.json, TD-TC-040508.step3.totals.json<br>TC-040509 → TD-TC-040509.step1.purchase.json, TD-TC-040509.step2.totals.json<br>TC-040511 → TD-TC-040511.json<br>TC-040512 → TD-TC-040512.json<br>TC-040515 → TD-TC-040515.json<br>TC-040517 → TD-TC-040517.json<br>TC-040518 → TD-TC-040518.json<br>TC-040519 → TD-TC-040519.json<br>TC-040520 → TD-TC-040520.json<br>TC-040522 → TD-TC-040522.json<br>TC-040523 → TD-TC-040523.json<br>TC-040524 → TD-TC-040524.json<br>TC-040525 → TD-TC-040525.json<br>TC-040530 → TD-TC-040530.json<br>TC-040532 → TD-TC-040532.json<br>TC-040533 → TD-TC-040533.json<br>TC-040534 → TD-TC-040534.step1.purchase.json, TD-TC-040534.step2.reversal.json<br>TC-040535 → TD-TC-040535.step1.purchase.json, TD-TC-040535.step2.timeout-reversal.json<br>TC-040538 → TD-TC-040538.step1.purchase.json, TD-TC-040538.step2.timeout-reversal.json<br>TC-040539 → TD-TC-040539.step1.purchase.json, TD-TC-040539.step2.timeout-reversal.json<br>TC-040540 → TD-TC-040540.step1.purchase.json, TD-TC-040540.step2.timeout-reversal.json, TD-TC-040540.step3.timeout-reversal.json, TD-TC-040540.step4.timeout-reversal.json<br>TC-040541 → TD-TC-040541.step1.purchase.json, TD-TC-040541.step2.reversal.json, TD-TC-040541.step3.totals.json<br>TC-040542 → TD-TC-040542.step1.purchase.json, TD-TC-040542.step2.totals.json<br>TC-040544 → TD-TC-040544.json<br>TC-040545 → TD-TC-040545.json<br>TC-040548 → TD-TC-040548.json<br>TC-040550 → TD-TC-040550.json<br>TC-040551 → TD-TC-040551.json<br>TC-040552 → TD-TC-040552.json<br>TC-040553 → TD-TC-040553.json<br>TC-040555 → TD-TC-040555.json<br>TC-040556 → TD-TC-040556.json<br>TC-040557 → TD-TC-040557.json<br>TC-040558 → TD-TC-040558.json<br>TC-040563 → TD-TC-040563.json<br>TC-040565 → TD-TC-040565.json<br>TC-040566 → TD-TC-040566.json<br>TC-040567 → TD-TC-040567.step1.purchase.json, TD-TC-040567.step2.reversal.json<br>TC-040568 → TD-TC-040568.step1.purchase.json, TD-TC-040568.step2.timeout-reversal.json<br>TC-040571 → TD-TC-040571.step1.purchase.json, TD-TC-040571.step2.timeout-reversal.json<br>TC-040572 → TD-TC-040572.step1.purchase.json, TD-TC-040572.step2.timeout-reversal.json<br>TC-040573 → TD-TC-040573.step1.purchase.json, TD-TC-040573.step2.timeout-reversal.json, TD-TC-040573.step3.timeout-reversal.json, TD-TC-040573.step4.timeout-reversal.json<br>TC-040574 → TD-TC-040574.step1.purchase.json, TD-TC-040574.step2.reversal.json, TD-TC-040574.step3.totals.json<br>TC-040575 → TD-TC-040575.step1.purchase.json, TD-TC-040575.step2.totals.json<br>TC-040577 → TD-TC-040577.json<br>TC-040578 → TD-TC-040578.json<br>TC-040581 → TD-TC-040581.json<br>TC-040583 → TD-TC-040583.json<br>TC-040584 → TD-TC-040584.json<br>TC-040585 → TD-TC-040585.json<br>TC-040586 → TD-TC-040586.json<br>TC-040588 → TD-TC-040588.json<br>TC-040589 → TD-TC-040589.json<br>TC-040590 → TD-TC-040590.json<br>TC-040591 → TD-TC-040591.json<br>TC-040596 → TD-TC-040596.json<br>TC-040597 → TD-TC-040597.json<br>TC-040598 → TD-TC-040598.json<br>TC-040599 → TD-TC-040599.step1.purchase.json, TD-TC-040599.step2.reversal.json<br>TC-040600 → TD-TC-040600.step1.purchase.json, TD-TC-040600.step2.timeout-reversal.json<br>TC-040603 → TD-TC-040603.step1.purchase.json, TD-TC-040603.step2.timeout-reversal.json<br>TC-040604 → TD-TC-040604.step1.purchase.json, TD-TC-040604.step2.timeout-reversal.json<br>TC-040605 → TD-TC-040605.step1.purchase.json, TD-TC-040605.step2.timeout-reversal.json, TD-TC-040605.step3.timeout-reversal.json, TD-TC-040605.step4.timeout-reversal.json<br>TC-040606 → TD-TC-040606.step1.purchase.json, TD-TC-040606.step2.reversal.json, TD-TC-040606.step3.totals.json<br>TC-040607 → TD-TC-040607.step1.purchase.json, TD-TC-040607.step2.totals.json<br>TC-040608 → TD-TC-040608.json<br>TC-040609 → TD-TC-040609.json<br>TC-040613 → TD-TC-040613.json<br>TC-040614 → TD-TC-040614.json<br>TC-040616 → TD-TC-040616.json<br>TC-040617 → TD-TC-040617.json<br>TC-040618 → TD-TC-040618.json<br>TC-040619 → TD-TC-040619.json<br>TC-040621 → TD-TC-040621.json<br>TC-040622 → TD-TC-040622.json<br>TC-040623 → TD-TC-040623.json<br>TC-040624 → TD-TC-040624.json<br>TC-040629 → TD-TC-040629.json<br>TC-040631 → TD-TC-040631.json<br>TC-040632 → TD-TC-040632.json<br>TC-040633 → TD-TC-040633.step1.purchase.json, TD-TC-040633.step2.reversal.json<br>TC-040634 → TD-TC-040634.step1.purchase.json, TD-TC-040634.step2.timeout-reversal.json<br>TC-040637 → TD-TC-040637.step1.purchase.json, TD-TC-040637.step2.timeout-reversal.json<br>TC-040638 → TD-TC-040638.step1.purchase.json, TD-TC-040638.step2.timeout-reversal.json<br>TC-040639 → TD-TC-040639.step1.purchase.json, TD-TC-040639.step2.timeout-reversal.json, TD-TC-040639.step3.timeout-reversal.json, TD-TC-040639.step4.timeout-reversal.json<br>TC-040640 → TD-TC-040640.step1.purchase.json, TD-TC-040640.step2.reversal.json, TD-TC-040640.step3.totals.json<br>TC-040641 → TD-TC-040641.step1.purchase.json, TD-TC-040641.step2.totals.json<br>TC-040643 → TD-TC-040643.json<br>TC-040644 → TD-TC-040644.json<br>TC-040647 → TD-TC-040647.json<br>TC-040650 → TD-TC-040650.step1.return.json, TD-TC-040650.step2.void-return.json<br>TC-040652 → TD-TC-040652.step1.return.json, TD-TC-040652.step2.void-return.json, TD-TC-040652.step3.totals.json<br>TC-040653 → TD-TC-040653.step1.return.json, TD-TC-040653.step2.totals.json<br>TC-040654 → TD-TC-040654.json<br>TC-040656 → TD-TC-040656.json<br>TC-040659 → TD-TC-040659.step1.return.json, TD-TC-040659.step2.void-return.json<br>TC-040661 → TD-TC-040661.step1.return.json, TD-TC-040661.step2.void-return.json, TD-TC-040661.step3.totals.json<br>TC-040662 → TD-TC-040662.step1.return.json, TD-TC-040662.step2.totals.json<br>TC-040663 → TD-TC-040663.json<br>TC-040665 → TD-TC-040665.step1.return.json, TD-TC-040665.step2.void-return.json<br>TC-040666 → TD-TC-040666.json<br>TC-040669 → TD-TC-040669.step1.return.json, TD-TC-040669.step2.void-return.json<br>TC-040671 → TD-TC-040671.step1.return.json, TD-TC-040671.step2.void-return.json, TD-TC-040671.step3.totals.json<br>TC-040672 → TD-TC-040672.step1.return.json, TD-TC-040672.step2.totals.json<br>TC-040674 → TD-TC-040674.json<br>TC-040677 → TD-TC-040677.step1.return.json, TD-TC-040677.step2.void-return.json<br>TC-040679 → TD-TC-040679.step1.return.json, TD-TC-040679.step2.void-return.json, TD-TC-040679.step3.totals.json<br>TC-040680 → TD-TC-040680.step1.return.json, TD-TC-040680.step2.totals.json<br>TC-040682 → TD-TC-040682.json<br>TC-040685 → TD-TC-040685.step1.return.json, TD-TC-040685.step2.void-return.json<br>TC-040687 → TD-TC-040687.step1.return.json, TD-TC-040687.step2.void-return.json, TD-TC-040687.step3.totals.json<br>TC-040688 → TD-TC-040688.step1.return.json, TD-TC-040688.step2.totals.json<br>TC-040690 → TD-TC-040690.json<br>TC-040693 → TD-TC-040693.step1.return.json, TD-TC-040693.step2.void-return.json<br>TC-040695 → TD-TC-040695.step1.return.json, TD-TC-040695.step2.void-return.json, TD-TC-040695.step3.totals.json<br>TC-040696 → TD-TC-040696.step1.return.json, TD-TC-040696.step2.totals.json<br>TC-040698 → TD-TC-040698.json<br>TC-040701 → TD-TC-040701.step1.return.json, TD-TC-040701.step2.void-return.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040704 → TD-TC-040704.step1.return.json, TD-TC-040704.step2.totals.json<br>TC-040706 → TD-TC-040706.json<br>TC-040709 → TD-TC-040709.step1.return.json, TD-TC-040709.step2.void-return.json<br>TC-040711 → TD-TC-040711.step1.return.json, TD-TC-040711.step2.void-return.json, TD-TC-040711.step3.totals.json<br>TC-040712 → TD-TC-040712.step1.return.json, TD-TC-040712.step2.totals.json<br>TC-040714 → TD-TC-040714.json<br>TC-040715 → TD-TC-040715.step1.balance-inquiry.json, TD-TC-040715.step2.totals.json<br>TC-040716 → TD-TC-040716.json<br>TC-040718 → TD-TC-040718.json<br>TC-040719 → TD-TC-040719.step1.balance-inquiry.json, TD-TC-040719.step2.totals.json<br>TC-040720 → TD-TC-040720.json<br>TC-040722 → TD-TC-040722.json<br>TC-040723 → TD-TC-040723.step1.balance-inquiry.json, TD-TC-040723.step2.totals.json<br>TC-040725 → TD-TC-040725.json<br>TC-040726 → TD-TC-040726.step1.balance-inquiry.json, TD-TC-040726.step2.totals.json<br>TC-040728 → TD-TC-040728.json<br>TC-040729 → TD-TC-040729.step1.balance-inquiry.json, TD-TC-040729.step2.totals.json<br>TC-040731 → TD-TC-040731.json<br>TC-040732 → TD-TC-040732.step1.balance-inquiry.json, TD-TC-040732.step2.totals.json<br>TC-040734 → TD-TC-040734.json<br>TC-040735 → TD-TC-040735.step1.balance-inquiry.json, TD-TC-040735.step2.totals.json<br>TC-040737 → TD-TC-040737.json<br>TC-040738 → TD-TC-040738.step1.balance-inquiry.json, TD-TC-040738.step2.totals.json<br>TC-040740 → TD-TC-040740.json<br>TC-040741 → TD-TC-040741.json<br>TC-040742 → TD-TC-040742.json<br>TC-040743 → TD-TC-040743.json<br>TC-040744 → TD-TC-040744.json<br>TC-040745 → TD-TC-040745.json<br>TC-040746 → TD-TC-040746.json<br>TC-040747 → TD-TC-040747.json<br>TC-040749 → TD-TC-040749.json<br>TC-040750 → TD-TC-040750.json<br>TC-040752 → TD-TC-040752.json<br>TC-040753 → TD-TC-040753.json<br>TC-040755 → TD-TC-040755.json<br>TC-040757 → TD-TC-040757.json<br>TC-040759 → TD-TC-040759.json<br>TC-040761 → TD-TC-040761.json<br>TC-040763 → TD-TC-040763.json<br>TC-040764 → TD-TC-040764.json<br>TC-040765 → TD-TC-040765.json<br>TC-040766 → TD-TC-040766.json<br>TC-040767 → TD-TC-040767.json<br>TC-040768 → TD-TC-040768.json<br>TC-040769 → TD-TC-040769.json<br>TC-040770 → TD-TC-040770.json<br>TC-040771 → TD-TC-040771.json<br>TC-040772 → TD-TC-040772.json<br>TC-040773 → TD-TC-040773.json<br>TC-040774 → TD-TC-040774.json<br>TC-040775 → TD-TC-040775.json<br>TC-040776 → TD-TC-040776.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040369.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040370** (BR70_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040370.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5561169569296513`**<br>• **Card Discretionary Block Data** = **`32012011480413358010`**<br>• **Encrypted PIN Block Data** = **`5FC2D0590C3B2A8B1788CBEAD5A62F43070D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-040370.json line 10](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040370.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-040397 → TD-TC-040397.step1.purchase.json, TD-TC-040397.step2.totals.json<br>TC-040435 → TD-TC-040435.step1.purchase.json, TD-TC-040435.step2.totals.json<br>TC-040470 → TD-TC-040470.step1.purchase.json, TD-TC-040470.step2.totals.json<br>TC-040509 → TD-TC-040509.step1.purchase.json, TD-TC-040509.step2.totals.json<br>TC-040542 → TD-TC-040542.step1.purchase.json, TD-TC-040542.step2.totals.json<br>TC-040575 → TD-TC-040575.step1.purchase.json, TD-TC-040575.step2.totals.json<br>TC-040607 → TD-TC-040607.step1.purchase.json, TD-TC-040607.step2.totals.json<br>TC-040641 → TD-TC-040641.step1.purchase.json, TD-TC-040641.step2.totals.json<br>TC-040652 → TD-TC-040652.step1.return.json, TD-TC-040652.step2.void-return.json, TD-TC-040652.step3.totals.json<br>TC-040653 → TD-TC-040653.step1.return.json, TD-TC-040653.step2.totals.json<br>TC-040661 → TD-TC-040661.step1.return.json, TD-TC-040661.step2.void-return.json, TD-TC-040661.step3.totals.json<br>TC-040662 → TD-TC-040662.step1.return.json, TD-TC-040662.step2.totals.json<br>TC-040671 → TD-TC-040671.step1.return.json, TD-TC-040671.step2.void-return.json, TD-TC-040671.step3.totals.json<br>TC-040672 → TD-TC-040672.step1.return.json, TD-TC-040672.step2.totals.json<br>TC-040679 → TD-TC-040679.step1.return.json, TD-TC-040679.step2.void-return.json, TD-TC-040679.step3.totals.json<br>TC-040680 → TD-TC-040680.step1.return.json, TD-TC-040680.step2.totals.json<br>TC-040687 → TD-TC-040687.step1.return.json, TD-TC-040687.step2.void-return.json, TD-TC-040687.step3.totals.json<br>TC-040688 → TD-TC-040688.step1.return.json, TD-TC-040688.step2.totals.json<br>TC-040695 → TD-TC-040695.step1.return.json, TD-TC-040695.step2.void-return.json, TD-TC-040695.step3.totals.json<br>TC-040696 → TD-TC-040696.step1.return.json, TD-TC-040696.step2.totals.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040704 → TD-TC-040704.step1.return.json, TD-TC-040704.step2.totals.json<br>TC-040711 → TD-TC-040711.step1.return.json, TD-TC-040711.step2.void-return.json, TD-TC-040711.step3.totals.json<br>TC-040712 → TD-TC-040712.step1.return.json, TD-TC-040712.step2.totals.json<br>TC-040715 → TD-TC-040715.step1.balance-inquiry.json, TD-TC-040715.step2.totals.json<br>TC-040719 → TD-TC-040719.step1.balance-inquiry.json, TD-TC-040719.step2.totals.json<br>TC-040723 → TD-TC-040723.step1.balance-inquiry.json, TD-TC-040723.step2.totals.json<br>TC-040726 → TD-TC-040726.step1.balance-inquiry.json, TD-TC-040726.step2.totals.json<br>TC-040729 → TD-TC-040729.step1.balance-inquiry.json, TD-TC-040729.step2.totals.json<br>TC-040732 → TD-TC-040732.step1.balance-inquiry.json, TD-TC-040732.step2.totals.json<br>TC-040735 → TD-TC-040735.step1.balance-inquiry.json, TD-TC-040735.step2.totals.json<br>TC-040738 → TD-TC-040738.step1.balance-inquiry.json, TD-TC-040738.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040397** (BR70_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-040397.step1.purchase.json`, `TD-TC-040397.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040397.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560985135232281`**<br>• **Card Discretionary Block Data** = **`28102010368068656610`**<br>• **Encrypted PIN Block Data** = **`37B697C568A7DB51E55AD7F436CA9228FEAB`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040397.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`J0OY204T`**<br>• **Software Version** = **`XPWFW1YO`**<br>• **Firmware Version** = **`7818DOW4`**<br>• **Sequence Number** = **`403972`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-040397.step2.totals.json line 20](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040397.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-040581 → TD-TC-040581.json<br>TC-040583 → TD-TC-040583.json<br>TC-040584 → TD-TC-040584.json<br>TC-040585 → TD-TC-040585.json<br>TC-040586 → TD-TC-040586.json<br>TC-040588 → TD-TC-040588.json<br>TC-040589 → TD-TC-040589.json<br>TC-040590 → TD-TC-040590.json<br>TC-040591 → TD-TC-040591.json<br>TC-040596 → TD-TC-040596.json<br>TC-040597 → TD-TC-040597.json<br>TC-040598 → TD-TC-040598.json<br>TC-040599 → TD-TC-040599.step1.purchase.json, TD-TC-040599.step2.reversal.json<br>TC-040600 → TD-TC-040600.step1.purchase.json, TD-TC-040600.step2.timeout-reversal.json<br>TC-040603 → TD-TC-040603.step1.purchase.json, TD-TC-040603.step2.timeout-reversal.json<br>TC-040604 → TD-TC-040604.step1.purchase.json, TD-TC-040604.step2.timeout-reversal.json<br>TC-040605 → TD-TC-040605.step1.purchase.json, TD-TC-040605.step2.timeout-reversal.json, TD-TC-040605.step3.timeout-reversal.json, TD-TC-040605.step4.timeout-reversal.json<br>TC-040606 → TD-TC-040606.step1.purchase.json, TD-TC-040606.step2.reversal.json, TD-TC-040606.step3.totals.json<br>TC-040607 → TD-TC-040607.step1.purchase.json, TD-TC-040607.step2.totals.json<br>TC-040608 → TD-TC-040608.json<br>TC-040609 → TD-TC-040609.json<br>TC-040613 → TD-TC-040613.json<br>TC-040698 → TD-TC-040698.json<br>TC-040701 → TD-TC-040701.step1.return.json, TD-TC-040701.step2.void-return.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040704 → TD-TC-040704.step1.return.json, TD-TC-040704.step2.totals.json<br>TC-040734 → TD-TC-040734.json<br>TC-040735 → TD-TC-040735.step1.balance-inquiry.json, TD-TC-040735.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561084673243865`**<br>• **Card Discretionary Block Data** = **`1231`**<br>• **Encrypted PIN Block Data** = **`5B12BD9F55A882AB2D38D174DCC1E258E933`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`405811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-040581.json line 27](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040581.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040480 → TD-TC-040480.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040480** (BR70_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-040480.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5563946973759436`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`404801`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-040480.json line 23](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_data/TD-TC-040480.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040778 → TD-TC-040778.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-040479.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040778** (BR70_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-040778.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5563458287504730`**<br>• **Card Discretionary Block Data** = **`28112014830125220110`**<br>• **Encrypted PIN Block Data** = **`78027588BF4436E01306BE1A7A31E2407ABC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`407781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-040389 → TD-TC-040389.step1.purchase.json, TD-TC-040389.step2.reversal.json<br>TC-040390 → TD-TC-040390.step1.purchase.json, TD-TC-040390.step2.timeout-reversal.json<br>TC-040391 → TD-TC-040391.step1.purchase.json, TD-TC-040391.step2.timeout-reversal.json, TD-TC-040391.step3.timeout-reversal.json<br>TC-040393 → TD-TC-040393.step1.purchase.json, TD-TC-040393.step2.timeout-reversal.json<br>TC-040394 → TD-TC-040394.step1.purchase.json, TD-TC-040394.step2.timeout-reversal.json<br>TC-040395 → TD-TC-040395.step1.purchase.json, TD-TC-040395.step2.timeout-reversal.json, TD-TC-040395.step3.timeout-reversal.json, TD-TC-040395.step4.timeout-reversal.json<br>TC-040396 → TD-TC-040396.step1.purchase.json, TD-TC-040396.step2.reversal.json, TD-TC-040396.step3.totals.json<br>TC-040427 → TD-TC-040427.step1.purchase.json, TD-TC-040427.step2.reversal.json<br>TC-040428 → TD-TC-040428.step1.purchase.json, TD-TC-040428.step2.timeout-reversal.json<br>TC-040429 → TD-TC-040429.step1.purchase.json, TD-TC-040429.step2.timeout-reversal.json, TD-TC-040429.step3.timeout-reversal.json<br>TC-040431 → TD-TC-040431.step1.purchase.json, TD-TC-040431.step2.timeout-reversal.json<br>TC-040432 → TD-TC-040432.step1.purchase.json, TD-TC-040432.step2.timeout-reversal.json<br>TC-040433 → TD-TC-040433.step1.purchase.json, TD-TC-040433.step2.timeout-reversal.json, TD-TC-040433.step3.timeout-reversal.json, TD-TC-040433.step4.timeout-reversal.json<br>TC-040434 → TD-TC-040434.step1.purchase.json, TD-TC-040434.step2.reversal.json, TD-TC-040434.step3.totals.json<br>TC-040442 → TD-TC-040442.step1.purchase.json, TD-TC-040442.step2.reversal.json<br>TC-040462 → TD-TC-040462.step1.purchase.json, TD-TC-040462.step2.reversal.json<br>TC-040463 → TD-TC-040463.step1.purchase.json, TD-TC-040463.step2.timeout-reversal.json<br>TC-040464 → TD-TC-040464.step1.purchase.json, TD-TC-040464.step2.timeout-reversal.json, TD-TC-040464.step3.timeout-reversal.json<br>TC-040466 → TD-TC-040466.step1.purchase.json, TD-TC-040466.step2.timeout-reversal.json<br>TC-040467 → TD-TC-040467.step1.purchase.json, TD-TC-040467.step2.timeout-reversal.json<br>TC-040468 → TD-TC-040468.step1.purchase.json, TD-TC-040468.step2.timeout-reversal.json, TD-TC-040468.step3.timeout-reversal.json, TD-TC-040468.step4.timeout-reversal.json<br>TC-040469 → TD-TC-040469.step1.purchase.json, TD-TC-040469.step2.reversal.json, TD-TC-040469.step3.totals.json<br>TC-040481 → TD-TC-040481.json<br>TC-040501 → TD-TC-040501.step1.purchase.json, TD-TC-040501.step2.reversal.json<br>TC-040502 → TD-TC-040502.step1.purchase.json, TD-TC-040502.step2.timeout-reversal.json<br>TC-040503 → TD-TC-040503.step1.purchase.json, TD-TC-040503.step2.timeout-reversal.json, TD-TC-040503.step3.timeout-reversal.json<br>TC-040505 → TD-TC-040505.step1.purchase.json, TD-TC-040505.step2.timeout-reversal.json<br>TC-040506 → TD-TC-040506.step1.purchase.json, TD-TC-040506.step2.timeout-reversal.json<br>TC-040507 → TD-TC-040507.step1.purchase.json, TD-TC-040507.step2.timeout-reversal.json, TD-TC-040507.step3.timeout-reversal.json, TD-TC-040507.step4.timeout-reversal.json<br>TC-040508 → TD-TC-040508.step1.purchase.json, TD-TC-040508.step2.reversal.json, TD-TC-040508.step3.totals.json<br>TC-040534 → TD-TC-040534.step1.purchase.json, TD-TC-040534.step2.reversal.json<br>TC-040535 → TD-TC-040535.step1.purchase.json, TD-TC-040535.step2.timeout-reversal.json<br>TC-040536 → TD-TC-040536.step1.purchase.json, TD-TC-040536.step2.timeout-reversal.json, TD-TC-040536.step3.timeout-reversal.json<br>TC-040538 → TD-TC-040538.step1.purchase.json, TD-TC-040538.step2.timeout-reversal.json<br>TC-040539 → TD-TC-040539.step1.purchase.json, TD-TC-040539.step2.timeout-reversal.json<br>TC-040540 → TD-TC-040540.step1.purchase.json, TD-TC-040540.step2.timeout-reversal.json, TD-TC-040540.step3.timeout-reversal.json, TD-TC-040540.step4.timeout-reversal.json<br>TC-040541 → TD-TC-040541.step1.purchase.json, TD-TC-040541.step2.reversal.json, TD-TC-040541.step3.totals.json<br>TC-040567 → TD-TC-040567.step1.purchase.json, TD-TC-040567.step2.reversal.json<br>TC-040568 → TD-TC-040568.step1.purchase.json, TD-TC-040568.step2.timeout-reversal.json<br>TC-040569 → TD-TC-040569.step1.purchase.json, TD-TC-040569.step2.timeout-reversal.json, TD-TC-040569.step3.timeout-reversal.json<br>TC-040571 → TD-TC-040571.step1.purchase.json, TD-TC-040571.step2.timeout-reversal.json<br>TC-040572 → TD-TC-040572.step1.purchase.json, TD-TC-040572.step2.timeout-reversal.json<br>TC-040573 → TD-TC-040573.step1.purchase.json, TD-TC-040573.step2.timeout-reversal.json, TD-TC-040573.step3.timeout-reversal.json, TD-TC-040573.step4.timeout-reversal.json<br>TC-040574 → TD-TC-040574.step1.purchase.json, TD-TC-040574.step2.reversal.json, TD-TC-040574.step3.totals.json<br>TC-040599 → TD-TC-040599.step1.purchase.json, TD-TC-040599.step2.reversal.json<br>TC-040600 → TD-TC-040600.step1.purchase.json, TD-TC-040600.step2.timeout-reversal.json<br>TC-040601 → TD-TC-040601.step1.purchase.json, TD-TC-040601.step2.timeout-reversal.json, TD-TC-040601.step3.timeout-reversal.json<br>TC-040603 → TD-TC-040603.step1.purchase.json, TD-TC-040603.step2.timeout-reversal.json<br>TC-040604 → TD-TC-040604.step1.purchase.json, TD-TC-040604.step2.timeout-reversal.json<br>TC-040605 → TD-TC-040605.step1.purchase.json, TD-TC-040605.step2.timeout-reversal.json, TD-TC-040605.step3.timeout-reversal.json, TD-TC-040605.step4.timeout-reversal.json<br>TC-040606 → TD-TC-040606.step1.purchase.json, TD-TC-040606.step2.reversal.json, TD-TC-040606.step3.totals.json<br>TC-040633 → TD-TC-040633.step1.purchase.json, TD-TC-040633.step2.reversal.json<br>TC-040634 → TD-TC-040634.step1.purchase.json, TD-TC-040634.step2.timeout-reversal.json<br>TC-040635 → TD-TC-040635.step1.purchase.json, TD-TC-040635.step2.timeout-reversal.json, TD-TC-040635.step3.timeout-reversal.json<br>TC-040637 → TD-TC-040637.step1.purchase.json, TD-TC-040637.step2.timeout-reversal.json<br>TC-040638 → TD-TC-040638.step1.purchase.json, TD-TC-040638.step2.timeout-reversal.json<br>TC-040639 → TD-TC-040639.step1.purchase.json, TD-TC-040639.step2.timeout-reversal.json, TD-TC-040639.step3.timeout-reversal.json, TD-TC-040639.step4.timeout-reversal.json<br>TC-040640 → TD-TC-040640.step1.purchase.json, TD-TC-040640.step2.reversal.json, TD-TC-040640.step3.totals.json<br>TC-040647 → TD-TC-040647.json<br>TC-040648 → TD-TC-040648.step1.return.json, TD-TC-040648.step2.void-return.json<br>TC-040649 → TD-TC-040649.step1.return.json, TD-TC-040649.step2.void-return.json<br>TC-040650 → TD-TC-040650.step1.return.json, TD-TC-040650.step2.void-return.json<br>TC-040651 → TD-TC-040651.step1.return.json, TD-TC-040651.step2.void-return.json, TD-TC-040651.step3.void-return.json<br>TC-040652 → TD-TC-040652.step1.return.json, TD-TC-040652.step2.void-return.json, TD-TC-040652.step3.totals.json<br>TC-040653 → TD-TC-040653.step1.return.json, TD-TC-040653.step2.totals.json<br>TC-040654 → TD-TC-040654.json<br>TC-040656 → TD-TC-040656.json<br>TC-040657 → TD-TC-040657.step1.return.json, TD-TC-040657.step2.void-return.json<br>TC-040658 → TD-TC-040658.step1.return.json, TD-TC-040658.step2.void-return.json<br>TC-040659 → TD-TC-040659.step1.return.json, TD-TC-040659.step2.void-return.json<br>TC-040660 → TD-TC-040660.step1.return.json, TD-TC-040660.step2.void-return.json, TD-TC-040660.step3.void-return.json<br>TC-040661 → TD-TC-040661.step1.return.json, TD-TC-040661.step2.void-return.json, TD-TC-040661.step3.totals.json<br>TC-040662 → TD-TC-040662.step1.return.json, TD-TC-040662.step2.totals.json<br>TC-040663 → TD-TC-040663.json<br>TC-040665 → TD-TC-040665.step1.return.json, TD-TC-040665.step2.void-return.json<br>TC-040666 → TD-TC-040666.json<br>TC-040667 → TD-TC-040667.step1.return.json, TD-TC-040667.step2.void-return.json<br>TC-040668 → TD-TC-040668.step1.return.json, TD-TC-040668.step2.void-return.json<br>TC-040669 → TD-TC-040669.step1.return.json, TD-TC-040669.step2.void-return.json<br>TC-040670 → TD-TC-040670.step1.return.json, TD-TC-040670.step2.void-return.json, TD-TC-040670.step3.void-return.json<br>TC-040671 → TD-TC-040671.step1.return.json, TD-TC-040671.step2.void-return.json, TD-TC-040671.step3.totals.json<br>TC-040672 → TD-TC-040672.step1.return.json, TD-TC-040672.step2.totals.json<br>TC-040674 → TD-TC-040674.json<br>TC-040675 → TD-TC-040675.step1.return.json, TD-TC-040675.step2.void-return.json<br>TC-040676 → TD-TC-040676.step1.return.json, TD-TC-040676.step2.void-return.json<br>TC-040677 → TD-TC-040677.step1.return.json, TD-TC-040677.step2.void-return.json<br>TC-040678 → TD-TC-040678.step1.return.json, TD-TC-040678.step2.void-return.json, TD-TC-040678.step3.void-return.json<br>TC-040679 → TD-TC-040679.step1.return.json, TD-TC-040679.step2.void-return.json, TD-TC-040679.step3.totals.json<br>TC-040680 → TD-TC-040680.step1.return.json, TD-TC-040680.step2.totals.json<br>TC-040682 → TD-TC-040682.json<br>TC-040683 → TD-TC-040683.step1.return.json, TD-TC-040683.step2.void-return.json<br>TC-040684 → TD-TC-040684.step1.return.json, TD-TC-040684.step2.void-return.json<br>TC-040685 → TD-TC-040685.step1.return.json, TD-TC-040685.step2.void-return.json<br>TC-040686 → TD-TC-040686.step1.return.json, TD-TC-040686.step2.void-return.json, TD-TC-040686.step3.void-return.json<br>TC-040687 → TD-TC-040687.step1.return.json, TD-TC-040687.step2.void-return.json, TD-TC-040687.step3.totals.json<br>TC-040688 → TD-TC-040688.step1.return.json, TD-TC-040688.step2.totals.json<br>TC-040690 → TD-TC-040690.json<br>TC-040691 → TD-TC-040691.step1.return.json, TD-TC-040691.step2.void-return.json<br>TC-040692 → TD-TC-040692.step1.return.json, TD-TC-040692.step2.void-return.json<br>TC-040693 → TD-TC-040693.step1.return.json, TD-TC-040693.step2.void-return.json<br>TC-040694 → TD-TC-040694.step1.return.json, TD-TC-040694.step2.void-return.json, TD-TC-040694.step3.void-return.json<br>TC-040695 → TD-TC-040695.step1.return.json, TD-TC-040695.step2.void-return.json, TD-TC-040695.step3.totals.json<br>TC-040696 → TD-TC-040696.step1.return.json, TD-TC-040696.step2.totals.json<br>TC-040698 → TD-TC-040698.json<br>TC-040699 → TD-TC-040699.step1.return.json, TD-TC-040699.step2.void-return.json<br>TC-040700 → TD-TC-040700.step1.return.json, TD-TC-040700.step2.void-return.json<br>TC-040701 → TD-TC-040701.step1.return.json, TD-TC-040701.step2.void-return.json<br>TC-040702 → TD-TC-040702.step1.return.json, TD-TC-040702.step2.void-return.json, TD-TC-040702.step3.void-return.json<br>TC-040703 → TD-TC-040703.step1.return.json, TD-TC-040703.step2.void-return.json, TD-TC-040703.step3.totals.json<br>TC-040704 → TD-TC-040704.step1.return.json, TD-TC-040704.step2.totals.json<br>TC-040706 → TD-TC-040706.json<br>TC-040707 → TD-TC-040707.step1.return.json, TD-TC-040707.step2.void-return.json<br>TC-040708 → TD-TC-040708.step1.return.json, TD-TC-040708.step2.void-return.json<br>TC-040709 → TD-TC-040709.step1.return.json, TD-TC-040709.step2.void-return.json<br>TC-040710 → TD-TC-040710.step1.return.json, TD-TC-040710.step2.void-return.json, TD-TC-040710.step3.void-return.json<br>TC-040711 → TD-TC-040711.step1.return.json, TD-TC-040711.step2.void-return.json, TD-TC-040711.step3.totals.json<br>TC-040712 → TD-TC-040712.step1.return.json, TD-TC-040712.step2.totals.json<br>TC-040714 → TD-TC-040714.json<br>TC-040715 → TD-TC-040715.step1.balance-inquiry.json, TD-TC-040715.step2.totals.json<br>TC-040716 → TD-TC-040716.json<br>TC-040718 → TD-TC-040718.json<br>TC-040719 → TD-TC-040719.step1.balance-inquiry.json, TD-TC-040719.step2.totals.json<br>TC-040720 → TD-TC-040720.json<br>TC-040722 → TD-TC-040722.json<br>TC-040723 → TD-TC-040723.step1.balance-inquiry.json, TD-TC-040723.step2.totals.json<br>TC-040725 → TD-TC-040725.json<br>TC-040726 → TD-TC-040726.step1.balance-inquiry.json, TD-TC-040726.step2.totals.json<br>TC-040728 → TD-TC-040728.json<br>TC-040729 → TD-TC-040729.step1.balance-inquiry.json, TD-TC-040729.step2.totals.json<br>TC-040731 → TD-TC-040731.json<br>TC-040732 → TD-TC-040732.step1.balance-inquiry.json, TD-TC-040732.step2.totals.json<br>TC-040734 → TD-TC-040734.json<br>TC-040735 → TD-TC-040735.step1.balance-inquiry.json, TD-TC-040735.step2.totals.json<br>TC-040737 → TD-TC-040737.json<br>TC-040738 → TD-TC-040738.step1.balance-inquiry.json, TD-TC-040738.step2.totals.json<br>TC-040748 → TD-TC-040748.step1.purchase.json, TD-TC-040748.step2.reversal.json, TD-TC-040748.step3.reversal.json<br>TC-040751 → TD-TC-040751.step1.purchase.json, TD-TC-040751.step2.reversal.json, TD-TC-040751.step3.reversal.json<br>TC-040754 → TD-TC-040754.step1.purchase.json, TD-TC-040754.step2.reversal.json, TD-TC-040754.step3.reversal.json<br>TC-040756 → TD-TC-040756.step1.purchase.json, TD-TC-040756.step2.reversal.json, TD-TC-040756.step3.reversal.json<br>TC-040758 → TD-TC-040758.step1.purchase.json, TD-TC-040758.step2.reversal.json, TD-TC-040758.step3.reversal.json<br>TC-040760 → TD-TC-040760.step1.purchase.json, TD-TC-040760.step2.reversal.json, TD-TC-040760.step3.reversal.json<br>TC-040762 → TD-TC-040762.step1.purchase.json, TD-TC-040762.step2.reversal.json, TD-TC-040762.step3.reversal.json<br>TC-040763 → TD-TC-040763.json<br>TC-040764 → TD-TC-040764.json<br>TC-040765 → TD-TC-040765.json<br>TC-040766 → TD-TC-040766.json<br>TC-040767 → TD-TC-040767.json<br>TC-040768 → TD-TC-040768.json<br>TC-040769 → TD-TC-040769.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-040480.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040389** (BR70_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-040389.step1.purchase.json`, `TD-TC-040389.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-040389.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560907164189307`**<br>• **Card Discretionary Block Data** = **`27042017098727666610`**<br>• **Encrypted PIN Block Data** = **`69F744D772CA1C15FA217C56234C08A0E423`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403891`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-040389.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560907164189307`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403891`**<br>• **Approval Number** = **`RN2XHM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-040370 → TD-TC-040370.json<br>TC-040376 → TD-TC-040376.json<br>TC-040377 → TD-TC-040377.json<br>TC-040385 → TD-TC-040385.json<br>TC-040407 → TD-TC-040407.json<br>TC-040413 → TD-TC-040413.json<br>TC-040414 → TD-TC-040414.json<br>TC-040422 → TD-TC-040422.json<br>TC-040443 → TD-TC-040443.json<br>TC-040450 → TD-TC-040450.json<br>TC-040458 → TD-TC-040458.json<br>TC-040482 → TD-TC-040482.json<br>TC-040489 → TD-TC-040489.json<br>TC-040497 → TD-TC-040497.json<br>TC-040515 → TD-TC-040515.json<br>TC-040522 → TD-TC-040522.json<br>TC-040530 → TD-TC-040530.json<br>TC-040548 → TD-TC-040548.json<br>TC-040555 → TD-TC-040555.json<br>TC-040563 → TD-TC-040563.json<br>TC-040581 → TD-TC-040581.json<br>TC-040588 → TD-TC-040588.json<br>TC-040596 → TD-TC-040596.json<br>TC-040614 → TD-TC-040614.json<br>TC-040621 → TD-TC-040621.json<br>TC-040629 → TD-TC-040629.json<br>TC-040777 → TD-TC-040777.json<br>TC-040779 → TD-TC-040779.json<br>TC-040780 → TD-TC-040780.json<br>TC-040781 → TD-TC-040781.json<br>TC-040782 → TD-TC-040782.json<br>TC-040783 → TD-TC-040783.json<br>TC-040786 → TD-TC-040786.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040370** (BR70_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-040370.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561169569296513`**<br>• **Card Discretionary Block Data** = **`32012011480413358010`**<br>• **Encrypted PIN Block Data** = **`5FC2D0590C3B2A8B1788CBEAD5A62F43070D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`403701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-040788 → TD-TC-040788.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040788** (BR70_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-040788.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560901970627949`**<br>• **Card Discretionary Block Data** = **`29072014984870857610`**<br>• **Encrypted PIN Block Data** = **`F0AE97ECDD315C3991CF01AED2DC02F6BCE5`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`407881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/a_toda_hora_global_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `60945d54`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `7d92b957`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `502fe965`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A7 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b515f289`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `2d290f83`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `299702b6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `59e242b6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `3da19dd2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `512baaf1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `8d8aba73`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b15ee08e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `eaffe60c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `1bf3b37c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `f72c9fa0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `ed85de99`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `9bc4c1a2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b4d027b6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `02b0554e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `60781c58`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-040583`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `213697d1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040583** (BR70_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-040583.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-040584`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-040581: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `cc732b80`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040584** (BR70_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-040584.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-040581: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-040652`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals Request: card bucket count/amount does not match the transactions of the flow.**<br><br>Worklist main C3 (30-11): opened TC-040652 (Merchandise Return 1500, Void of a Merchandise Return, totals); the totals rule gives Purchase/Reversal/Return/Account Verify effects but not the bucket effect of a Void of a Merchandise Return (the sidecar says 'no stated bucket effect') - NEEDS_SME.<br><br>**Action:** validator: EF bucket nets to zero and is left out<br><br>**Recorded review:** `6d00930c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040652** (BR70_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-040652.step1.return.json`, `TD-TC-040652.step2.void-return.json`, `TD-TC-040652.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → EF bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-040652 (Merchandise Return 1500, Void of a Merchandise Return, totals); the totals rule gives Purchase/Reversal/Return/Account Verify effects but not the bucket effect of a Void of a Merchandise Return (the sidecar says 'no stated bucket effect') - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** validator: EF bucket nets to zero and is left out

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-040480`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-040480; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `4d49475f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040480** (BR70_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-040480.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-040480; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-040581`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-040581 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME.<br><br>**Action:** expiry format for stored credentials (entry mode 10) - not stated<br><br>**Recorded review:** `931d5e96`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040581** (BR70_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040581.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `1231` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-040581 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials (entry mode 10) - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-040653`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TC-040653 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME.<br><br>**Action:** negative net amount representation - not stated<br><br>**Recorded review:** `83fa1d5c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040653** (BR70_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-040653.step1.return.json`, `TD-TC-040653.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-040653 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** negative net amount representation - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-040384 → TD-TC-040384.step1.purchase.json, TD-TC-040384.step2.timeout-reversal.json<br>TC-040419 → TD-TC-040419.step1.purchase.json, TD-TC-040419.step2.reversal.json<br>TC-040421 → TD-TC-040421.step1.purchase.json, TD-TC-040421.step2.timeout-reversal.json<br>TC-040455 → TD-TC-040455.step1.purchase.json, TD-TC-040455.step2.reversal.json<br>TC-040457 → TD-TC-040457.step1.purchase.json, TD-TC-040457.step2.timeout-reversal.json<br>TC-040494 → TD-TC-040494.step1.purchase.json, TD-TC-040494.step2.reversal.json<br>TC-040496 → TD-TC-040496.step1.purchase.json, TD-TC-040496.step2.timeout-reversal.json<br>TC-040527 → TD-TC-040527.step1.purchase.json, TD-TC-040527.step2.reversal.json<br>TC-040529 → TD-TC-040529.step1.purchase.json, TD-TC-040529.step2.timeout-reversal.json<br>TC-040560 → TD-TC-040560.step1.purchase.json, TD-TC-040560.step2.reversal.json<br>TC-040562 → TD-TC-040562.step1.purchase.json, TD-TC-040562.step2.timeout-reversal.json<br>TC-040593 → TD-TC-040593.step1.purchase.json, TD-TC-040593.step2.reversal.json<br>TC-040595 → TD-TC-040595.step1.purchase.json, TD-TC-040595.step2.timeout-reversal.json<br>TC-040626 → TD-TC-040626.step1.purchase.json, TD-TC-040626.step2.reversal.json<br>TC-040628 → TD-TC-040628.step1.purchase.json, TD-TC-040628.step2.timeout-reversal.json<br>TC-040649 → TD-TC-040649.step1.return.json, TD-TC-040649.step2.void-return.json<br>TC-040658 → TD-TC-040658.step1.return.json, TD-TC-040658.step2.void-return.json<br>TC-040668 → TD-TC-040668.step1.return.json, TD-TC-040668.step2.void-return.json<br>TC-040676 → TD-TC-040676.step1.return.json, TD-TC-040676.step2.void-return.json<br>TC-040684 → TD-TC-040684.step1.return.json, TD-TC-040684.step2.void-return.json<br>TC-040692 → TD-TC-040692.step1.return.json, TD-TC-040692.step2.void-return.json<br>TC-040700 → TD-TC-040700.step1.return.json, TD-TC-040700.step2.void-return.json<br>TC-040708 → TD-TC-040708.step1.return.json, TD-TC-040708.step2.void-return.json<br>TC-040780 → TD-TC-040780.json<br>TC-040787 → TD-TC-040787.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040384** (BR70_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040384.step1.purchase.json`, `TD-TC-040384.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-040384.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-040381`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-040381; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `38a03677`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040381** (BR70_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-040381.step1.purchase.json`, `TD-TC-040381.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-040381; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**Main**<br>`TC-040479`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-040479 and ATL105 2026-3 PDF p.112; Section 10.5.3 lists the transactions supported for EBT processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `7a317bf9`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040479** (BR70_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Global EBT card (transaction not supported) → declined<br>**File:** `TD-TC-040479.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-040479 and ATL105 2026-3 PDF p.112; Section 10.5.3 lists the transactions supported for EBT processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-040369`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-040369; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `5168f0d8`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040369** (BR70_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-040369.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-040369; card type 073 is 'EBT food stamps' in Appendix E 2b (code E-2b 073) and fits this A Toda Hora EBT BR; no rule requires 020 Credit, so the Prompt Code finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Main**<br>`TC-040382`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TC-040382; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br><br>**Conclusion:** a terminal set up at BUYPASS<br><br>**Recorded review:** `c513605f`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_global_ebt/A_Toda_Hora_Global_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-040382** (BR70_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-040382.step1.purchase.json`, `TD-TC-040382.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-040382; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a terminal set up at BUYPASS

</td>
</tr>
</tbody>
</table>
