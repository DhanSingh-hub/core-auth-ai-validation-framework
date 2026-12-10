# Run Set 30-11-2026: Defect Sheet (PULSE PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/pulse_pinless_debit/test_cases/test_cases.jsonl>) (280 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data>) (384 files)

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

**Main:** `atl105-full-generated-942519bf44`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `pulse_pinless_debit:main:20261201-155114-9ce7f7` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 4 · FAIL 275 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [PULSE_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md>) · easy-read: [PULSE_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md>)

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

1-7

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

8-10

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

11-23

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

24-25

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

§ Main: all 10 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-10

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

11-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

24-25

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

Generated from the finalized batch(es) `pulse_pinless_debit@20261201-155114-9ce7f7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-015279 → TD-TC-015279.step1.purchase.json, TD-TC-015279.step2.timeout-reversal.json<br>TC-015280 → TD-TC-015280.step1.purchase.json, TD-TC-015280.step2.timeout-reversal.json<br>TC-015284 → TD-TC-015284.step1.purchase.json, TD-TC-015284.step2.timeout-reversal.json<br>TC-015285 → TD-TC-015285.step1.purchase.json, TD-TC-015285.step2.timeout-reversal.json, TD-TC-015285.step3.timeout-reversal.json<br>TC-015286 → TD-TC-015286.step1.purchase.json, TD-TC-015286.step2.timeout-reversal.json<br>TC-015287 → TD-TC-015287.step1.purchase.json, TD-TC-015287.step2.timeout-reversal.json<br>TC-015288 → TD-TC-015288.step1.purchase.json, TD-TC-015288.step2.timeout-reversal.json<br>TC-015289 → TD-TC-015289.step1.purchase.json, TD-TC-015289.step2.timeout-reversal.json, TD-TC-015289.step3.timeout-reversal.json, TD-TC-015289.step4.timeout-reversal.json<br>TC-015311 → TD-TC-015311.step1.purchase.json, TD-TC-015311.step2.timeout-reversal.json<br>TC-015312 → TD-TC-015312.step1.purchase.json, TD-TC-015312.step2.timeout-reversal.json<br>TC-015317 → TD-TC-015317.step1.purchase.json, TD-TC-015317.step2.timeout-reversal.json<br>TC-015318 → TD-TC-015318.step1.purchase.json, TD-TC-015318.step2.timeout-reversal.json, TD-TC-015318.step3.timeout-reversal.json<br>TC-015319 → TD-TC-015319.step1.purchase.json, TD-TC-015319.step2.timeout-reversal.json<br>TC-015320 → TD-TC-015320.step1.purchase.json, TD-TC-015320.step2.timeout-reversal.json<br>TC-015321 → TD-TC-015321.step1.purchase.json, TD-TC-015321.step2.timeout-reversal.json<br>TC-015322 → TD-TC-015322.step1.purchase.json, TD-TC-015322.step2.timeout-reversal.json, TD-TC-015322.step3.timeout-reversal.json, TD-TC-015322.step4.timeout-reversal.json<br>TC-015341 → TD-TC-015341.step1.purchase.json, TD-TC-015341.step2.timeout-reversal.json<br>TC-015342 → TD-TC-015342.step1.purchase.json, TD-TC-015342.step2.timeout-reversal.json<br>TC-015346 → TD-TC-015346.step1.purchase.json, TD-TC-015346.step2.timeout-reversal.json<br>TC-015347 → TD-TC-015347.step1.purchase.json, TD-TC-015347.step2.timeout-reversal.json, TD-TC-015347.step3.timeout-reversal.json<br>TC-015348 → TD-TC-015348.step1.purchase.json, TD-TC-015348.step2.timeout-reversal.json<br>TC-015349 → TD-TC-015349.step1.purchase.json, TD-TC-015349.step2.timeout-reversal.json<br>TC-015350 → TD-TC-015350.step1.purchase.json, TD-TC-015350.step2.timeout-reversal.json<br>TC-015351 → TD-TC-015351.step1.purchase.json, TD-TC-015351.step2.timeout-reversal.json, TD-TC-015351.step3.timeout-reversal.json, TD-TC-015351.step4.timeout-reversal.json<br>TC-015378 → TD-TC-015378.step1.purchase.json, TD-TC-015378.step2.timeout-reversal.json<br>TC-015379 → TD-TC-015379.step1.purchase.json, TD-TC-015379.step2.timeout-reversal.json<br>TC-015383 → TD-TC-015383.step1.purchase.json, TD-TC-015383.step2.timeout-reversal.json<br>TC-015384 → TD-TC-015384.step1.purchase.json, TD-TC-015384.step2.timeout-reversal.json, TD-TC-015384.step3.timeout-reversal.json<br>TC-015385 → TD-TC-015385.step1.purchase.json, TD-TC-015385.step2.timeout-reversal.json<br>TC-015386 → TD-TC-015386.step1.purchase.json, TD-TC-015386.step2.timeout-reversal.json<br>TC-015387 → TD-TC-015387.step1.purchase.json, TD-TC-015387.step2.timeout-reversal.json<br>TC-015388 → TD-TC-015388.step1.purchase.json, TD-TC-015388.step2.timeout-reversal.json, TD-TC-015388.step3.timeout-reversal.json, TD-TC-015388.step4.timeout-reversal.json<br>TC-015406 → TD-TC-015406.step1.purchase.json, TD-TC-015406.step2.timeout-reversal.json<br>TC-015407 → TD-TC-015407.step1.purchase.json, TD-TC-015407.step2.timeout-reversal.json<br>TC-015411 → TD-TC-015411.step1.purchase.json, TD-TC-015411.step2.timeout-reversal.json<br>TC-015412 → TD-TC-015412.step1.purchase.json, TD-TC-015412.step2.timeout-reversal.json, TD-TC-015412.step3.timeout-reversal.json<br>TC-015413 → TD-TC-015413.step1.purchase.json, TD-TC-015413.step2.timeout-reversal.json<br>TC-015414 → TD-TC-015414.step1.purchase.json, TD-TC-015414.step2.timeout-reversal.json<br>TC-015415 → TD-TC-015415.step1.purchase.json, TD-TC-015415.step2.timeout-reversal.json<br>TC-015416 → TD-TC-015416.step1.purchase.json, TD-TC-015416.step2.timeout-reversal.json, TD-TC-015416.step3.timeout-reversal.json, TD-TC-015416.step4.timeout-reversal.json<br>TC-015434 → TD-TC-015434.step1.purchase.json, TD-TC-015434.step2.timeout-reversal.json<br>TC-015435 → TD-TC-015435.step1.purchase.json, TD-TC-015435.step2.timeout-reversal.json<br>TC-015439 → TD-TC-015439.step1.purchase.json, TD-TC-015439.step2.timeout-reversal.json<br>TC-015440 → TD-TC-015440.step1.purchase.json, TD-TC-015440.step2.timeout-reversal.json, TD-TC-015440.step3.timeout-reversal.json<br>TC-015441 → TD-TC-015441.step1.purchase.json, TD-TC-015441.step2.timeout-reversal.json<br>TC-015442 → TD-TC-015442.step1.purchase.json, TD-TC-015442.step2.timeout-reversal.json<br>TC-015443 → TD-TC-015443.step1.purchase.json, TD-TC-015443.step2.timeout-reversal.json<br>TC-015444 → TD-TC-015444.step1.purchase.json, TD-TC-015444.step2.timeout-reversal.json, TD-TC-015444.step3.timeout-reversal.json, TD-TC-015444.step4.timeout-reversal.json<br>TC-015462 → TD-TC-015462.step1.purchase.json, TD-TC-015462.step2.timeout-reversal.json<br>TC-015463 → TD-TC-015463.step1.purchase.json, TD-TC-015463.step2.timeout-reversal.json<br>TC-015466 → TD-TC-015466.step1.purchase.json, TD-TC-015466.step2.timeout-reversal.json<br>TC-015467 → TD-TC-015467.step1.purchase.json, TD-TC-015467.step2.timeout-reversal.json, TD-TC-015467.step3.timeout-reversal.json<br>TC-015468 → TD-TC-015468.step1.purchase.json, TD-TC-015468.step2.timeout-reversal.json<br>TC-015469 → TD-TC-015469.step1.purchase.json, TD-TC-015469.step2.timeout-reversal.json<br>TC-015470 → TD-TC-015470.step1.purchase.json, TD-TC-015470.step2.timeout-reversal.json<br>TC-015471 → TD-TC-015471.step1.purchase.json, TD-TC-015471.step2.timeout-reversal.json, TD-TC-015471.step3.timeout-reversal.json, TD-TC-015471.step4.timeout-reversal.json<br>TC-015491 → TD-TC-015491.step1.purchase.json, TD-TC-015491.step2.timeout-reversal.json<br>TC-015492 → TD-TC-015492.step1.purchase.json, TD-TC-015492.step2.timeout-reversal.json<br>TC-015496 → TD-TC-015496.step1.purchase.json, TD-TC-015496.step2.timeout-reversal.json<br>TC-015497 → TD-TC-015497.step1.purchase.json, TD-TC-015497.step2.timeout-reversal.json, TD-TC-015497.step3.timeout-reversal.json<br>TC-015498 → TD-TC-015498.step1.purchase.json, TD-TC-015498.step2.timeout-reversal.json<br>TC-015499 → TD-TC-015499.step1.purchase.json, TD-TC-015499.step2.timeout-reversal.json<br>TC-015500 → TD-TC-015500.step1.purchase.json, TD-TC-015500.step2.timeout-reversal.json<br>TC-015501 → TD-TC-015501.step1.purchase.json, TD-TC-015501.step2.timeout-reversal.json, TD-TC-015501.step3.timeout-reversal.json, TD-TC-015501.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0330' (March 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3003'; the file repeats '0330', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (3003)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015279** (BR9_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015279.step1.purchase.json`, `TD-TC-015279.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-015279.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532709877015216`**<br>• **Card Discretionary Block Data** = **`0330`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152791`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015279.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5532709877015216`**<br>• **Card Discretionary Block Data** = **`0330`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0330' (March 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3003'; the file repeats '0330', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0330` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3003` - the expiry as YYMM (the original's MMYY `0330` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (3003)<br><br>**Check by hand:** step 2, [TD-TC-015279.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015279.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-015297 → TD-TC-015297.json<br>TC-015328 → TD-TC-015328.json<br>TC-015356 → TD-TC-015356.json<br>TC-015361 → TD-TC-015361.json<br>TC-015363 → TD-TC-015363.json<br>TC-015365 → TD-TC-015365.json<br>TC-015393 → TD-TC-015393.json<br>TC-015421 → TD-TC-015421.json<br>TC-015449 → TD-TC-015449.json<br>TC-015476 → TD-TC-015476.json<br>TC-015506 → TD-TC-015506.json<br>TC-015511 → TD-TC-015511.json<br>TC-015515 → TD-TC-015515.json<br>TC-015518 → TD-TC-015518.json<br>TC-015521 → TD-TC-015521.json<br>TC-015524 → TD-TC-015524.json<br>TC-015527 → TD-TC-015527.json<br>TC-015530 → TD-TC-015530.json<br>TC-015533 → TD-TC-015533.json<br>TC-015573 → TD-TC-015573.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** card type of the PINless debit card (not a fleet card type)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015297** (BR9_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-015297.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5117016198165024`**<br>• **Card Discretionary Block Data** = **`280220111499975`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152971`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** card type of the PINless debit card (not a fleet card type)<br><br>**Check by hand:** step 1, [TD-TC-015297.json line 10](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015297.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**174 TCs** (Main)<br>TC-015267 → TD-TC-015267.json<br>TC-015268 → TD-TC-015268.json<br>TC-015269 → TD-TC-015269.json<br>TC-015270 → TD-TC-015270.json<br>TC-015271 → TD-TC-015271.json<br>TC-015272 → TD-TC-015272.json<br>TC-015273 → TD-TC-015273.json<br>TC-015274 → TD-TC-015274.json<br>TC-015275 → TD-TC-015275.json<br>TC-015276 → TD-TC-015276.json<br>TC-015277 → TD-TC-015277.json<br>TC-015278 → TD-TC-015278.json<br>TC-015281 → TD-TC-015281.json<br>TC-015282 → TD-TC-015282.json<br>TC-015283 → TD-TC-015283.json<br>TC-015291 → TD-TC-015291.json<br>TC-015292 → TD-TC-015292.json<br>TC-015293 → TD-TC-015293.json<br>TC-015294 → TD-TC-015294.json<br>TC-015295 → TD-TC-015295.json<br>TC-015296 → TD-TC-015296.json<br>TC-015298 → TD-TC-015298.json<br>TC-015299 → TD-TC-015299.json<br>TC-015300 → TD-TC-015300.json<br>TC-015301 → TD-TC-015301.json<br>TC-015302 → TD-TC-015302.json<br>TC-015303 → TD-TC-015303.json<br>TC-015304 → TD-TC-015304.json<br>TC-015305 → TD-TC-015305.json<br>TC-015306 → TD-TC-015306.json<br>TC-015307 → TD-TC-015307.json<br>TC-015308 → TD-TC-015308.json<br>TC-015309 → TD-TC-015309.json<br>TC-015310 → TD-TC-015310.json<br>TC-015313 → TD-TC-015313.json<br>TC-015314 → TD-TC-015314.json<br>TC-015315 → TD-TC-015315.json<br>TC-015316 → TD-TC-015316.json<br>TC-015324 → TD-TC-015324.json<br>TC-015325 → TD-TC-015325.json<br>TC-015326 → TD-TC-015326.json<br>TC-015327 → TD-TC-015327.json<br>TC-015329 → TD-TC-015329.json<br>TC-015330 → TD-TC-015330.json<br>TC-015332 → TD-TC-015332.json<br>TC-015333 → TD-TC-015333.json<br>TC-015334 → TD-TC-015334.json<br>TC-015335 → TD-TC-015335.json<br>TC-015337 → TD-TC-015337.json<br>TC-015338 → TD-TC-015338.json<br>TC-015339 → TD-TC-015339.json<br>TC-015340 → TD-TC-015340.json<br>TC-015343 → TD-TC-015343.json<br>TC-015345 → TD-TC-015345.json<br>TC-015353 → TD-TC-015353.json<br>TC-015354 → TD-TC-015354.json<br>TC-015355 → TD-TC-015355.json<br>TC-015358 → TD-TC-015358.json<br>TC-015359 → TD-TC-015359.json<br>TC-015360 → TD-TC-015360.json<br>TC-015362 → TD-TC-015362.json<br>TC-015364 → TD-TC-015364.json<br>TC-015366 → TD-TC-015366.json<br>TC-015367 → TD-TC-015367.json<br>TC-015369 → TD-TC-015369.json<br>TC-015370 → TD-TC-015370.json<br>TC-015371 → TD-TC-015371.json<br>TC-015372 → TD-TC-015372.json<br>TC-015374 → TD-TC-015374.json<br>TC-015375 → TD-TC-015375.json<br>TC-015376 → TD-TC-015376.json<br>TC-015377 → TD-TC-015377.json<br>TC-015380 → TD-TC-015380.json<br>TC-015382 → TD-TC-015382.json<br>TC-015390 → TD-TC-015390.json<br>TC-015391 → TD-TC-015391.json<br>TC-015392 → TD-TC-015392.json<br>TC-015395 → TD-TC-015395.json<br>TC-015397 → TD-TC-015397.json<br>TC-015398 → TD-TC-015398.json<br>TC-015399 → TD-TC-015399.json<br>TC-015400 → TD-TC-015400.json<br>TC-015402 → TD-TC-015402.json<br>TC-015403 → TD-TC-015403.json<br>TC-015404 → TD-TC-015404.json<br>TC-015405 → TD-TC-015405.json<br>TC-015408 → TD-TC-015408.json<br>TC-015410 → TD-TC-015410.json<br>TC-015418 → TD-TC-015418.json<br>TC-015419 → TD-TC-015419.json<br>TC-015420 → TD-TC-015420.json<br>TC-015423 → TD-TC-015423.json<br>TC-015425 → TD-TC-015425.json<br>TC-015426 → TD-TC-015426.json<br>TC-015427 → TD-TC-015427.json<br>TC-015428 → TD-TC-015428.json<br>TC-015430 → TD-TC-015430.json<br>TC-015431 → TD-TC-015431.json<br>TC-015432 → TD-TC-015432.json<br>TC-015433 → TD-TC-015433.json<br>TC-015436 → TD-TC-015436.json<br>TC-015438 → TD-TC-015438.json<br>TC-015446 → TD-TC-015446.json<br>TC-015447 → TD-TC-015447.json<br>TC-015448 → TD-TC-015448.json<br>TC-015451 → TD-TC-015451.json<br>TC-015453 → TD-TC-015453.json<br>TC-015454 → TD-TC-015454.json<br>TC-015455 → TD-TC-015455.json<br>TC-015456 → TD-TC-015456.json<br>TC-015458 → TD-TC-015458.json<br>TC-015459 → TD-TC-015459.json<br>TC-015460 → TD-TC-015460.json<br>TC-015461 → TD-TC-015461.json<br>TC-015464 → TD-TC-015464.json<br>TC-015465 → TD-TC-015465.json<br>TC-015473 → TD-TC-015473.json<br>TC-015474 → TD-TC-015474.json<br>TC-015478 → TD-TC-015478.json<br>TC-015479 → TD-TC-015479.json<br>TC-015480 → TD-TC-015480.json<br>TC-015482 → TD-TC-015482.json<br>TC-015483 → TD-TC-015483.json<br>TC-015484 → TD-TC-015484.json<br>TC-015485 → TD-TC-015485.json<br>TC-015487 → TD-TC-015487.json<br>TC-015488 → TD-TC-015488.json<br>TC-015489 → TD-TC-015489.json<br>TC-015490 → TD-TC-015490.json<br>TC-015493 → TD-TC-015493.json<br>TC-015495 → TD-TC-015495.json<br>TC-015503 → TD-TC-015503.json<br>TC-015504 → TD-TC-015504.json<br>TC-015505 → TD-TC-015505.json<br>TC-015508 → TD-TC-015508.json<br>TC-015510 → TD-TC-015510.json<br>TC-015512 → TD-TC-015512.json<br>TC-015514 → TD-TC-015514.json<br>TC-015516 → TD-TC-015516.json<br>TC-015519 → TD-TC-015519.json<br>TC-015522 → TD-TC-015522.json<br>TC-015525 → TD-TC-015525.json<br>TC-015528 → TD-TC-015528.json<br>TC-015531 → TD-TC-015531.json<br>TC-015534 → TD-TC-015534.json<br>TC-015535 → TD-TC-015535.json<br>TC-015536 → TD-TC-015536.json<br>TC-015537 → TD-TC-015537.json<br>TC-015538 → TD-TC-015538.json<br>TC-015539 → TD-TC-015539.json<br>TC-015540 → TD-TC-015540.json<br>TC-015541 → TD-TC-015541.json<br>TC-015542 → TD-TC-015542.json<br>TC-015543 → TD-TC-015543.json<br>TC-015544 → TD-TC-015544.json<br>TC-015545 → TD-TC-015545.json<br>TC-015546 → TD-TC-015546.json<br>TC-015547 → TD-TC-015547.json<br>TC-015548 → TD-TC-015548.json<br>TC-015549 → TD-TC-015549.json<br>TC-015550 → TD-TC-015550.json<br>TC-015551 → TD-TC-015551.json<br>TC-015552 → TD-TC-015552.json<br>TC-015553 → TD-TC-015553.json<br>TC-015554 → TD-TC-015554.json<br>TC-015555 → TD-TC-015555.json<br>TC-015556 → TD-TC-015556.json<br>TC-015557 → TD-TC-015557.json<br>TC-015558 → TD-TC-015558.json<br>TC-015559 → TD-TC-015559.json<br>TC-015560 → TD-TC-015560.json<br>TC-015561 → TD-TC-015561.json<br>TC-015562 → TD-TC-015562.json<br>TC-015563 → TD-TC-015563.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** card type of the PINless debit card (not a fleet card type)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015267** (BR9_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015267.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5562714365202345`**<br>• **Card Discretionary Block Data** = **`28102019059385889512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** card type of the PINless debit card (not a fleet card type)<br><br>**Check by hand:** step 1, [TD-TC-015267.json line 10](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015267.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-015462 → TD-TC-015462.step1.purchase.json, TD-TC-015462.step2.timeout-reversal.json<br>TC-015463 → TD-TC-015463.step1.purchase.json, TD-TC-015463.step2.timeout-reversal.json<br>TC-015467 → TD-TC-015467.step1.purchase.json, TD-TC-015467.step2.timeout-reversal.json, TD-TC-015467.step3.timeout-reversal.json<br>TC-015468 → TD-TC-015468.step1.purchase.json, TD-TC-015468.step2.timeout-reversal.json<br>TC-015476 → TD-TC-015476.json<br>TC-015530 → TD-TC-015530.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015462** (BR9_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015462.step1.purchase.json`, `TD-TC-015462.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-015462.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5564701884628264`**<br>• **Card Discretionary Block Data** = **`0832`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`154621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-015462.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5564701884628264`**<br>• **Card Discretionary Block Data** = **`0832`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-015462.step1.purchase.json line 27](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015462.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-015280 → TD-TC-015280.step1.purchase.json, TD-TC-015280.step2.timeout-reversal.json<br>TC-015284 → TD-TC-015284.step1.purchase.json, TD-TC-015284.step2.timeout-reversal.json<br>TC-015285 → TD-TC-015285.step1.purchase.json, TD-TC-015285.step2.timeout-reversal.json, TD-TC-015285.step3.timeout-reversal.json<br>TC-015286 → TD-TC-015286.step1.purchase.json, TD-TC-015286.step2.timeout-reversal.json<br>TC-015287 → TD-TC-015287.step1.purchase.json, TD-TC-015287.step2.timeout-reversal.json<br>TC-015288 → TD-TC-015288.step1.purchase.json, TD-TC-015288.step2.timeout-reversal.json<br>TC-015289 → TD-TC-015289.step1.purchase.json, TD-TC-015289.step2.timeout-reversal.json, TD-TC-015289.step3.timeout-reversal.json, TD-TC-015289.step4.timeout-reversal.json<br>TC-015290 → TD-TC-015290.step1.purchase.json, TD-TC-015290.step2.totals.json<br>TC-015311 → TD-TC-015311.step1.purchase.json, TD-TC-015311.step2.timeout-reversal.json<br>TC-015312 → TD-TC-015312.step1.purchase.json, TD-TC-015312.step2.timeout-reversal.json<br>TC-015317 → TD-TC-015317.step1.purchase.json, TD-TC-015317.step2.timeout-reversal.json<br>TC-015318 → TD-TC-015318.step1.purchase.json, TD-TC-015318.step2.timeout-reversal.json, TD-TC-015318.step3.timeout-reversal.json<br>TC-015319 → TD-TC-015319.step1.purchase.json, TD-TC-015319.step2.timeout-reversal.json<br>TC-015320 → TD-TC-015320.step1.purchase.json, TD-TC-015320.step2.timeout-reversal.json<br>TC-015321 → TD-TC-015321.step1.purchase.json, TD-TC-015321.step2.timeout-reversal.json<br>TC-015322 → TD-TC-015322.step1.purchase.json, TD-TC-015322.step2.timeout-reversal.json, TD-TC-015322.step3.timeout-reversal.json, TD-TC-015322.step4.timeout-reversal.json<br>TC-015323 → TD-TC-015323.step1.purchase.json, TD-TC-015323.step2.totals.json<br>TC-015341 → TD-TC-015341.step1.purchase.json, TD-TC-015341.step2.timeout-reversal.json<br>TC-015342 → TD-TC-015342.step1.purchase.json, TD-TC-015342.step2.timeout-reversal.json<br>TC-015346 → TD-TC-015346.step1.purchase.json, TD-TC-015346.step2.timeout-reversal.json<br>TC-015347 → TD-TC-015347.step1.purchase.json, TD-TC-015347.step2.timeout-reversal.json, TD-TC-015347.step3.timeout-reversal.json<br>TC-015348 → TD-TC-015348.step1.purchase.json, TD-TC-015348.step2.timeout-reversal.json<br>TC-015349 → TD-TC-015349.step1.purchase.json, TD-TC-015349.step2.timeout-reversal.json<br>TC-015350 → TD-TC-015350.step1.purchase.json, TD-TC-015350.step2.timeout-reversal.json<br>TC-015351 → TD-TC-015351.step1.purchase.json, TD-TC-015351.step2.timeout-reversal.json, TD-TC-015351.step3.timeout-reversal.json, TD-TC-015351.step4.timeout-reversal.json<br>TC-015352 → TD-TC-015352.step1.purchase.json, TD-TC-015352.step2.totals.json<br>TC-015378 → TD-TC-015378.step1.purchase.json, TD-TC-015378.step2.timeout-reversal.json<br>TC-015379 → TD-TC-015379.step1.purchase.json, TD-TC-015379.step2.timeout-reversal.json<br>TC-015383 → TD-TC-015383.step1.purchase.json, TD-TC-015383.step2.timeout-reversal.json<br>TC-015384 → TD-TC-015384.step1.purchase.json, TD-TC-015384.step2.timeout-reversal.json, TD-TC-015384.step3.timeout-reversal.json<br>TC-015385 → TD-TC-015385.step1.purchase.json, TD-TC-015385.step2.timeout-reversal.json<br>TC-015386 → TD-TC-015386.step1.purchase.json, TD-TC-015386.step2.timeout-reversal.json<br>TC-015387 → TD-TC-015387.step1.purchase.json, TD-TC-015387.step2.timeout-reversal.json<br>TC-015388 → TD-TC-015388.step1.purchase.json, TD-TC-015388.step2.timeout-reversal.json, TD-TC-015388.step3.timeout-reversal.json, TD-TC-015388.step4.timeout-reversal.json<br>TC-015389 → TD-TC-015389.step1.purchase.json, TD-TC-015389.step2.totals.json<br>TC-015491 → TD-TC-015491.step1.purchase.json, TD-TC-015491.step2.timeout-reversal.json<br>TC-015492 → TD-TC-015492.step1.purchase.json, TD-TC-015492.step2.timeout-reversal.json<br>TC-015496 → TD-TC-015496.step1.purchase.json, TD-TC-015496.step2.timeout-reversal.json<br>TC-015497 → TD-TC-015497.step1.purchase.json, TD-TC-015497.step2.timeout-reversal.json, TD-TC-015497.step3.timeout-reversal.json<br>TC-015498 → TD-TC-015498.step1.purchase.json, TD-TC-015498.step2.timeout-reversal.json<br>TC-015499 → TD-TC-015499.step1.purchase.json, TD-TC-015499.step2.timeout-reversal.json<br>TC-015500 → TD-TC-015500.step1.purchase.json, TD-TC-015500.step2.timeout-reversal.json<br>TC-015501 → TD-TC-015501.step1.purchase.json, TD-TC-015501.step2.timeout-reversal.json, TD-TC-015501.step3.timeout-reversal.json, TD-TC-015501.step4.timeout-reversal.json<br>TC-015502 → TD-TC-015502.step1.purchase.json, TD-TC-015502.step2.totals.json<br>TC-015509 → TD-TC-015509.step1.return.json, TD-TC-015509.step2.totals.json<br>TC-015513 → TD-TC-015513.step1.return.json, TD-TC-015513.step2.totals.json<br>TC-015517 → TD-TC-015517.step1.return.json, TD-TC-015517.step2.totals.json<br>TC-015520 → TD-TC-015520.step1.return.json, TD-TC-015520.step2.totals.json<br>TC-015532 → TD-TC-015532.step1.return.json, TD-TC-015532.step2.totals.json<br>TC-015564 → TD-TC-015564.json<br>TC-015565 → TD-TC-015565.json<br>TC-015566 → TD-TC-015566.json<br>TC-015569 → TD-TC-015569.json<br>TC-015570 → TD-TC-015570.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0232' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-015279.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015280** (BR9_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-015280.step1.purchase.json`, `TD-TC-015280.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-015280.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567116104165996`**<br>• **Card Discretionary Block Data** = **`0232`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015280.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567116104165996`**<br>• **Card Discretionary Block Data** = **`0232`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0232' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0232` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-015280.step1.purchase.json line 15](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015280.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-015451 → TD-TC-015451.json<br>TC-015453 → TD-TC-015453.json<br>TC-015454 → TD-TC-015454.json<br>TC-015455 → TD-TC-015455.json<br>TC-015456 → TD-TC-015456.json<br>TC-015458 → TD-TC-015458.json<br>TC-015459 → TD-TC-015459.json<br>TC-015460 → TD-TC-015460.json<br>TC-015461 → TD-TC-015461.json<br>TC-015464 → TD-TC-015464.json<br>TC-015465 → TD-TC-015465.json<br>TC-015466 → TD-TC-015466.step1.purchase.json, TD-TC-015466.step2.timeout-reversal.json<br>TC-015469 → TD-TC-015469.step1.purchase.json, TD-TC-015469.step2.timeout-reversal.json<br>TC-015470 → TD-TC-015470.step1.purchase.json, TD-TC-015470.step2.timeout-reversal.json<br>TC-015471 → TD-TC-015471.step1.purchase.json, TD-TC-015471.step2.timeout-reversal.json, TD-TC-015471.step3.timeout-reversal.json, TD-TC-015471.step4.timeout-reversal.json<br>TC-015472 → TD-TC-015472.step1.purchase.json, TD-TC-015472.step2.totals.json<br>TC-015473 → TD-TC-015473.json<br>TC-015474 → TD-TC-015474.json<br>TC-015478 → TD-TC-015478.json<br>TC-015479 → TD-TC-015479.json<br>TC-015528 → TD-TC-015528.json<br>TC-015529 → TD-TC-015529.step1.return.json, TD-TC-015529.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560910477873427`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`154511`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-015451.json line 58](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015451.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-015362 → TD-TC-015362.json<br>TC-015364 → TD-TC-015364.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a reversal.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Required on reversals for matching information to the original purchase." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015362** (BR9_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-015362.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560943858034236`**<br>• **Card Discretionary Block Data** = **`3012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`153621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-015362.json line 23](<../../../../30_11_11_full_run/pulse_pinless_debit/test_data/TD-TC-015362.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-015284 → TD-TC-015284.step1.purchase.json, TD-TC-015284.step2.timeout-reversal.json<br>TC-015285 → TD-TC-015285.step1.purchase.json, TD-TC-015285.step2.timeout-reversal.json, TD-TC-015285.step3.timeout-reversal.json<br>TC-015287 → TD-TC-015287.step1.purchase.json, TD-TC-015287.step2.timeout-reversal.json<br>TC-015288 → TD-TC-015288.step1.purchase.json, TD-TC-015288.step2.timeout-reversal.json<br>TC-015289 → TD-TC-015289.step1.purchase.json, TD-TC-015289.step2.timeout-reversal.json, TD-TC-015289.step3.timeout-reversal.json, TD-TC-015289.step4.timeout-reversal.json<br>TC-015317 → TD-TC-015317.step1.purchase.json, TD-TC-015317.step2.timeout-reversal.json<br>TC-015318 → TD-TC-015318.step1.purchase.json, TD-TC-015318.step2.timeout-reversal.json, TD-TC-015318.step3.timeout-reversal.json<br>TC-015320 → TD-TC-015320.step1.purchase.json, TD-TC-015320.step2.timeout-reversal.json<br>TC-015321 → TD-TC-015321.step1.purchase.json, TD-TC-015321.step2.timeout-reversal.json<br>TC-015322 → TD-TC-015322.step1.purchase.json, TD-TC-015322.step2.timeout-reversal.json, TD-TC-015322.step3.timeout-reversal.json, TD-TC-015322.step4.timeout-reversal.json<br>TC-015346 → TD-TC-015346.step1.purchase.json, TD-TC-015346.step2.timeout-reversal.json<br>TC-015347 → TD-TC-015347.step1.purchase.json, TD-TC-015347.step2.timeout-reversal.json, TD-TC-015347.step3.timeout-reversal.json<br>TC-015349 → TD-TC-015349.step1.purchase.json, TD-TC-015349.step2.timeout-reversal.json<br>TC-015350 → TD-TC-015350.step1.purchase.json, TD-TC-015350.step2.timeout-reversal.json<br>TC-015351 → TD-TC-015351.step1.purchase.json, TD-TC-015351.step2.timeout-reversal.json, TD-TC-015351.step3.timeout-reversal.json, TD-TC-015351.step4.timeout-reversal.json<br>TC-015364 → TD-TC-015364.json<br>TC-015366 → TD-TC-015366.json<br>TC-015383 → TD-TC-015383.step1.purchase.json, TD-TC-015383.step2.timeout-reversal.json<br>TC-015384 → TD-TC-015384.step1.purchase.json, TD-TC-015384.step2.timeout-reversal.json, TD-TC-015384.step3.timeout-reversal.json<br>TC-015386 → TD-TC-015386.step1.purchase.json, TD-TC-015386.step2.timeout-reversal.json<br>TC-015387 → TD-TC-015387.step1.purchase.json, TD-TC-015387.step2.timeout-reversal.json<br>TC-015388 → TD-TC-015388.step1.purchase.json, TD-TC-015388.step2.timeout-reversal.json, TD-TC-015388.step3.timeout-reversal.json, TD-TC-015388.step4.timeout-reversal.json<br>TC-015411 → TD-TC-015411.step1.purchase.json, TD-TC-015411.step2.timeout-reversal.json<br>TC-015412 → TD-TC-015412.step1.purchase.json, TD-TC-015412.step2.timeout-reversal.json, TD-TC-015412.step3.timeout-reversal.json<br>TC-015414 → TD-TC-015414.step1.purchase.json, TD-TC-015414.step2.timeout-reversal.json<br>TC-015415 → TD-TC-015415.step1.purchase.json, TD-TC-015415.step2.timeout-reversal.json<br>TC-015416 → TD-TC-015416.step1.purchase.json, TD-TC-015416.step2.timeout-reversal.json, TD-TC-015416.step3.timeout-reversal.json, TD-TC-015416.step4.timeout-reversal.json<br>TC-015439 → TD-TC-015439.step1.purchase.json, TD-TC-015439.step2.timeout-reversal.json<br>TC-015440 → TD-TC-015440.step1.purchase.json, TD-TC-015440.step2.timeout-reversal.json, TD-TC-015440.step3.timeout-reversal.json<br>TC-015442 → TD-TC-015442.step1.purchase.json, TD-TC-015442.step2.timeout-reversal.json<br>TC-015443 → TD-TC-015443.step1.purchase.json, TD-TC-015443.step2.timeout-reversal.json<br>TC-015444 → TD-TC-015444.step1.purchase.json, TD-TC-015444.step2.timeout-reversal.json, TD-TC-015444.step3.timeout-reversal.json, TD-TC-015444.step4.timeout-reversal.json<br>TC-015466 → TD-TC-015466.step1.purchase.json, TD-TC-015466.step2.timeout-reversal.json<br>TC-015467 → TD-TC-015467.step1.purchase.json, TD-TC-015467.step2.timeout-reversal.json, TD-TC-015467.step3.timeout-reversal.json<br>TC-015469 → TD-TC-015469.step1.purchase.json, TD-TC-015469.step2.timeout-reversal.json<br>TC-015470 → TD-TC-015470.step1.purchase.json, TD-TC-015470.step2.timeout-reversal.json<br>TC-015471 → TD-TC-015471.step1.purchase.json, TD-TC-015471.step2.timeout-reversal.json, TD-TC-015471.step3.timeout-reversal.json, TD-TC-015471.step4.timeout-reversal.json<br>TC-015496 → TD-TC-015496.step1.purchase.json, TD-TC-015496.step2.timeout-reversal.json<br>TC-015497 → TD-TC-015497.step1.purchase.json, TD-TC-015497.step2.timeout-reversal.json, TD-TC-015497.step3.timeout-reversal.json<br>TC-015499 → TD-TC-015499.step1.purchase.json, TD-TC-015499.step2.timeout-reversal.json<br>TC-015500 → TD-TC-015500.step1.purchase.json, TD-TC-015500.step2.timeout-reversal.json<br>TC-015501 → TD-TC-015501.step1.purchase.json, TD-TC-015501.step2.timeout-reversal.json, TD-TC-015501.step3.timeout-reversal.json, TD-TC-015501.step4.timeout-reversal.json<br>TC-015508 → TD-TC-015508.json<br>TC-015509 → TD-TC-015509.step1.return.json, TD-TC-015509.step2.totals.json<br>TC-015510 → TD-TC-015510.json<br>TC-015512 → TD-TC-015512.json<br>TC-015513 → TD-TC-015513.step1.return.json, TD-TC-015513.step2.totals.json<br>TC-015514 → TD-TC-015514.json<br>TC-015516 → TD-TC-015516.json<br>TC-015517 → TD-TC-015517.step1.return.json, TD-TC-015517.step2.totals.json<br>TC-015519 → TD-TC-015519.json<br>TC-015520 → TD-TC-015520.step1.return.json, TD-TC-015520.step2.totals.json<br>TC-015522 → TD-TC-015522.json<br>TC-015523 → TD-TC-015523.step1.return.json, TD-TC-015523.step2.totals.json<br>TC-015525 → TD-TC-015525.json<br>TC-015526 → TD-TC-015526.step1.return.json, TD-TC-015526.step2.totals.json<br>TC-015528 → TD-TC-015528.json<br>TC-015529 → TD-TC-015529.step1.return.json, TD-TC-015529.step2.totals.json<br>TC-015531 → TD-TC-015531.json<br>TC-015532 → TD-TC-015532.step1.return.json, TD-TC-015532.step2.totals.json<br>TC-015550 → TD-TC-015550.json<br>TC-015551 → TD-TC-015551.json<br>TC-015552 → TD-TC-015552.json<br>TC-015553 → TD-TC-015553.json<br>TC-015554 → TD-TC-015554.json<br>TC-015555 → TD-TC-015555.json<br>TC-015556 → TD-TC-015556.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-015362.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015284** (BR9_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-015284.step1.purchase.json`, `TD-TC-015284.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-015284.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568865960805199`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152841`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-015284.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5568865960805199`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152841`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/pulse_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-015268 → TD-TC-015268.json<br>TC-015274 → TD-TC-015274.json<br>TC-015275 → TD-TC-015275.json<br>TC-015281 → TD-TC-015281.json<br>TC-015300 → TD-TC-015300.json<br>TC-015306 → TD-TC-015306.json<br>TC-015307 → TD-TC-015307.json<br>TC-015313 → TD-TC-015313.json<br>TC-015330 → TD-TC-015330.json<br>TC-015337 → TD-TC-015337.json<br>TC-015343 → TD-TC-015343.json<br>TC-015367 → TD-TC-015367.json<br>TC-015374 → TD-TC-015374.json<br>TC-015380 → TD-TC-015380.json<br>TC-015395 → TD-TC-015395.json<br>TC-015402 → TD-TC-015402.json<br>TC-015408 → TD-TC-015408.json<br>TC-015423 → TD-TC-015423.json<br>TC-015430 → TD-TC-015430.json<br>TC-015436 → TD-TC-015436.json<br>TC-015451 → TD-TC-015451.json<br>TC-015458 → TD-TC-015458.json<br>TC-015464 → TD-TC-015464.json<br>TC-015480 → TD-TC-015480.json<br>TC-015487 → TD-TC-015487.json<br>TC-015493 → TD-TC-015493.json<br>TC-015564 → TD-TC-015564.json<br>TC-015565 → TD-TC-015565.json<br>TC-015566 → TD-TC-015566.json<br>TC-015569 → TD-TC-015569.json<br>TC-015570 → TD-TC-015570.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015268** (BR9_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-015268.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562714365202345`**<br>• **Card Discretionary Block Data** = **`28102019059385889512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`152681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/pulse_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-015573 → TD-TC-015573.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015573** (BR9_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-015573.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532679483919434`**<br>• **Card Discretionary Block Data** = **`32082011819159524912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`155731`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 280](<../../../../30_11_11_full_run/pulse_pinless_debit/test_cases/test_cases.jsonl#L280>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-015267`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): opened TD-TC-015267/268/269: a non-fuel product is in DS 102 without Table 078; the rule's scope for a PINless debit (non-fleet) card is not stated (same as the 30-11 PINless review)<br><br>**Action:** Table 078/14 measurement code for non-fuel products in DS 102<br><br>**Recorded review:** `f7bb45fb`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015267** (BR9_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015267.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 102 non-fuel product / Seg 111 Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 ProductCode 400 (non-fuel), no Table 078; card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TD-TC-015267/268/269: a non-fuel product is in DS 102 without Table 078; the rule's scope for a PINless debit (non-fleet) card is not stated (same as the 30-11 PINless review) ⚠️<br><br>**Step 4: Action.** Table 078/14 measurement code for non-fuel products in DS 102

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A8 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c3dee394`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A9 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `d2812dcc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A10 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6707b96f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A11 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `0264e833`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A12 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `1c557496`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A13 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `72f0b6bc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A14 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `c4ed4195`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests TC-015451/453/454 send T049 L=004 D=021C (sub-table 02 = C) only; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TD-TC-015451, TD-TC-015453, TD-TC-015454 and sidecars; the rule governs data returned in a response (K-table); no response is in the run, so it cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-015279`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-015279.step1.purchase.json; expiry-only card data on a chip read (precedent D-13: NEEDS_SME); ELEM-A-RULE-010/036 cover track parsing and keyed expiry and do not decide this<br><br>**Action:** track 2 equivalent data<br><br>**Recorded review:** `88921e30`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015279** (BR9_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-015279.step1.purchase.json`, `TD-TC-015279.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 Seg 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0330 on EMV contact chip (Table 005 = 051)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-015279.step1.purchase.json; expiry-only card data on a chip read (precedent D-13: NEEDS_SME); ELEM-A-RULE-010/036 cover track parsing and keyed expiry and do not decide this ⚠️<br><br>**Step 4: Action.** track 2 equivalent data

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-015362`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-015362 and TD-TC-015362.json (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `6526672b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015362** (BR9_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-015362.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 1`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-015362 and TD-TC-015362.json (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-015451`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-015451.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `67c5364b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015451** (BR9_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-015451.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1127` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-015451.json (Table 005 = 101, 032 = 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-015509`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-015509 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `b2a5c435`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015509** (BR9_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-015509.step1.return.json`, `TD-TC-015509.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-015509 steps 1-2; negative net amount, ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-015312 → TD-TC-015312.step1.purchase.json, TD-TC-015312.step2.timeout-reversal.json<br>TC-015342 → TD-TC-015342.step1.purchase.json, TD-TC-015342.step2.timeout-reversal.json<br>TC-015379 → TD-TC-015379.step1.purchase.json, TD-TC-015379.step2.timeout-reversal.json<br>TC-015407 → TD-TC-015407.step1.purchase.json, TD-TC-015407.step2.timeout-reversal.json<br>TC-015435 → TD-TC-015435.step1.purchase.json, TD-TC-015435.step2.timeout-reversal.json<br>TC-015463 → TD-TC-015463.step1.purchase.json, TD-TC-015463.step2.timeout-reversal.json<br>TC-015492 → TD-TC-015492.step1.purchase.json, TD-TC-015492.step2.timeout-reversal.json<br>TC-015572 → TD-TC-015572.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015312** (BR9_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-015312.step1.purchase.json`, `TD-TC-015312.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-015312.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-015363`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-015363.json and spec p.104: the PINless POS Debit supported list is Purchase, Merchandise Return\Refund and Time-out Reversal, so the 'not supported' premise has an ATL105 basis<br><br>**Conclusion:** validator: premise not in ATL105<br><br>**Recorded review:** `f32d6cf7`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015363** (BR9_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PULSE PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-015363.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C001 (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on PULSE PINless POS Debit, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-015363.json and spec p.104: the PINless POS Debit supported list is Purchase, Merchandise Return\Refund and Time-out Reversal, so the 'not supported' premise has an ATL105 basis<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: premise not in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-015280`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-015280 steps 1-2: the 'different terminal' is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `cd4685be`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/pulse_pinless_debit/PULSE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-015280** (BR9_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-015280.step1.purchase.json`, `TD-TC-015280.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-015280 steps 1-2: the 'different terminal' is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
