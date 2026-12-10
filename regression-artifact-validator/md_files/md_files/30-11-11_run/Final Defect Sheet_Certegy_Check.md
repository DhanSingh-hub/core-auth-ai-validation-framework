# Run Set 30-11-2026: Defect Sheet (Certegy Check, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/certegy_check/test_cases/test_cases.jsonl>) (177 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/certegy_check/test_data>) (185 files)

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

**Main:** `atl105-full-generated-f4f14f1f9a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `certegy_check:main:20261130-222133-04d42a` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 3 · FAIL 173 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Certegy_Check_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md>) · easy-read: [Certegy_Check_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md>)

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

1-5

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

6-9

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

10-13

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

14-17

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

§ Main: all 9 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-9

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (4 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

10-13

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

14-17

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

1 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `certegy_check@20261130-222133-04d42a`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**8 TCs** (Main)<br>TC-016460 → TD-TC-016460.json<br>TC-016463 → TD-TC-016463.json<br>TC-016590 → TD-TC-016590.json<br>TC-016592 → TD-TC-016592.json<br>TC-016593 → TD-TC-016593.json<br>TC-016594 → TD-TC-016594.json<br>TC-016601 → TD-TC-016601.json<br>TC-016603 → TD-TC-016603.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>**What the checker reports:** 'C041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016458.<br><br>**Fix:** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.539** (printed Appendix G-2), Appendix G. Valid Transaction Type Codes: "C Mail/Phone Reversal Mail/Telephone reversal/void" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=539>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016460** (BR12_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Certegy Check card (transaction not supported) → declined<br>**File:** `TD-TC-016460.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `C` + `041` ⚠️<br>• **Account Number** = **`5568543696140203`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`164601`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`EAZCENUS7TT1…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`0071231318`**<br>• **Customer Last Name** = **`NOIUFU95W29HI0KVWQAZZI99`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** 'C041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `C041` ⚠️<br>• **Expected** = A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-016460.json line 10](<../../../../30_11_11_full_run/certegy_check/test_data/TD-TC-016460.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**163 TCs** (Main)<br>TC-016390 → TD-TC-016390.json<br>TC-016391 → TD-TC-016391.json<br>TC-016392 → TD-TC-016392.json<br>TC-016393 → TD-TC-016393.json<br>TC-016394 → TD-TC-016394.json<br>TC-016395 → TD-TC-016395.json<br>TC-016396 → TD-TC-016396.json<br>TC-016397 → TD-TC-016397.json<br>TC-016398 → TD-TC-016398.json<br>TC-016399 → TD-TC-016399.json<br>TC-016400 → TD-TC-016400.json<br>TC-016401 → TD-TC-016401.json<br>TC-016402 → TD-TC-016402.json<br>TC-016403 → TD-TC-016403.step1.purchase.json, TD-TC-016403.step2.totals.json<br>TC-016404 → TD-TC-016404.json<br>TC-016405 → TD-TC-016405.json<br>TC-016406 → TD-TC-016406.json<br>TC-016407 → TD-TC-016407.json<br>TC-016408 → TD-TC-016408.json<br>TC-016409 → TD-TC-016409.json<br>TC-016411 → TD-TC-016411.json<br>TC-016412 → TD-TC-016412.json<br>TC-016413 → TD-TC-016413.json<br>TC-016414 → TD-TC-016414.json<br>TC-016415 → TD-TC-016415.json<br>TC-016416 → TD-TC-016416.json<br>TC-016417 → TD-TC-016417.json<br>TC-016418 → TD-TC-016418.json<br>TC-016419 → TD-TC-016419.json<br>TC-016420 → TD-TC-016420.json<br>TC-016421 → TD-TC-016421.json<br>TC-016422 → TD-TC-016422.json<br>TC-016423 → TD-TC-016423.json<br>TC-016424 → TD-TC-016424.json<br>TC-016425 → TD-TC-016425.json<br>TC-016426 → TD-TC-016426.json<br>TC-016427 → TD-TC-016427.step1.purchase.json, TD-TC-016427.step2.totals.json<br>TC-016428 → TD-TC-016428.json<br>TC-016429 → TD-TC-016429.json<br>TC-016430 → TD-TC-016430.json<br>TC-016431 → TD-TC-016431.json<br>TC-016433 → TD-TC-016433.json<br>TC-016434 → TD-TC-016434.json<br>TC-016436 → TD-TC-016436.json<br>TC-016437 → TD-TC-016437.json<br>TC-016438 → TD-TC-016438.json<br>TC-016439 → TD-TC-016439.json<br>TC-016441 → TD-TC-016441.json<br>TC-016442 → TD-TC-016442.json<br>TC-016443 → TD-TC-016443.json<br>TC-016444 → TD-TC-016444.json<br>TC-016445 → TD-TC-016445.json<br>TC-016447 → TD-TC-016447.json<br>TC-016448 → TD-TC-016448.step1.purchase.json, TD-TC-016448.step2.totals.json<br>TC-016449 → TD-TC-016449.json<br>TC-016450 → TD-TC-016450.json<br>TC-016451 → TD-TC-016451.json<br>TC-016454 → TD-TC-016454.json<br>TC-016455 → TD-TC-016455.json<br>TC-016456 → TD-TC-016456.json<br>TC-016457 → TD-TC-016457.json<br>TC-016459 → TD-TC-016459.json<br>TC-016461 → TD-TC-016461.json<br>TC-016462 → TD-TC-016462.json<br>TC-016464 → TD-TC-016464.json<br>TC-016465 → TD-TC-016465.json<br>TC-016467 → TD-TC-016467.json<br>TC-016468 → TD-TC-016468.json<br>TC-016469 → TD-TC-016469.json<br>TC-016470 → TD-TC-016470.json<br>TC-016472 → TD-TC-016472.json<br>TC-016473 → TD-TC-016473.json<br>TC-016474 → TD-TC-016474.json<br>TC-016475 → TD-TC-016475.json<br>TC-016476 → TD-TC-016476.json<br>TC-016478 → TD-TC-016478.json<br>TC-016479 → TD-TC-016479.step1.purchase.json, TD-TC-016479.step2.totals.json<br>TC-016480 → TD-TC-016480.json<br>TC-016481 → TD-TC-016481.json<br>TC-016482 → TD-TC-016482.json<br>TC-016485 → TD-TC-016485.json<br>TC-016487 → TD-TC-016487.json<br>TC-016488 → TD-TC-016488.json<br>TC-016489 → TD-TC-016489.json<br>TC-016490 → TD-TC-016490.json<br>TC-016492 → TD-TC-016492.json<br>TC-016493 → TD-TC-016493.json<br>TC-016494 → TD-TC-016494.json<br>TC-016495 → TD-TC-016495.json<br>TC-016497 → TD-TC-016497.json<br>TC-016499 → TD-TC-016499.json<br>TC-016500 → TD-TC-016500.step1.purchase.json, TD-TC-016500.step2.totals.json<br>TC-016501 → TD-TC-016501.json<br>TC-016502 → TD-TC-016502.json<br>TC-016503 → TD-TC-016503.json<br>TC-016506 → TD-TC-016506.json<br>TC-016508 → TD-TC-016508.json<br>TC-016509 → TD-TC-016509.json<br>TC-016510 → TD-TC-016510.json<br>TC-016511 → TD-TC-016511.json<br>TC-016513 → TD-TC-016513.json<br>TC-016514 → TD-TC-016514.json<br>TC-016515 → TD-TC-016515.json<br>TC-016516 → TD-TC-016516.json<br>TC-016517 → TD-TC-016517.json<br>TC-016519 → TD-TC-016519.json<br>TC-016520 → TD-TC-016520.step1.purchase.json, TD-TC-016520.step2.totals.json<br>TC-016521 → TD-TC-016521.json<br>TC-016522 → TD-TC-016522.json<br>TC-016523 → TD-TC-016523.json<br>TC-016526 → TD-TC-016526.json<br>TC-016528 → TD-TC-016528.json<br>TC-016529 → TD-TC-016529.json<br>TC-016530 → TD-TC-016530.json<br>TC-016531 → TD-TC-016531.json<br>TC-016533 → TD-TC-016533.json<br>TC-016534 → TD-TC-016534.json<br>TC-016535 → TD-TC-016535.json<br>TC-016536 → TD-TC-016536.json<br>TC-016537 → TD-TC-016537.json<br>TC-016538 → TD-TC-016538.json<br>TC-016539 → TD-TC-016539.step1.purchase.json, TD-TC-016539.step2.totals.json<br>TC-016540 → TD-TC-016540.json<br>TC-016541 → TD-TC-016541.json<br>TC-016545 → TD-TC-016545.json<br>TC-016546 → TD-TC-016546.json<br>TC-016548 → TD-TC-016548.json<br>TC-016549 → TD-TC-016549.json<br>TC-016550 → TD-TC-016550.json<br>TC-016551 → TD-TC-016551.json<br>TC-016553 → TD-TC-016553.json<br>TC-016554 → TD-TC-016554.json<br>TC-016555 → TD-TC-016555.json<br>TC-016556 → TD-TC-016556.json<br>TC-016557 → TD-TC-016557.json<br>TC-016559 → TD-TC-016559.json<br>TC-016560 → TD-TC-016560.step1.purchase.json, TD-TC-016560.step2.totals.json<br>TC-016561 → TD-TC-016561.json<br>TC-016562 → TD-TC-016562.json<br>TC-016563 → TD-TC-016563.json<br>TC-016566 → TD-TC-016566.json<br>TC-016567 → TD-TC-016567.json<br>TC-016568 → TD-TC-016568.json<br>TC-016569 → TD-TC-016569.json<br>TC-016570 → TD-TC-016570.json<br>TC-016571 → TD-TC-016571.json<br>TC-016572 → TD-TC-016572.json<br>TC-016573 → TD-TC-016573.json<br>TC-016574 → TD-TC-016574.json<br>TC-016575 → TD-TC-016575.json<br>TC-016576 → TD-TC-016576.json<br>TC-016577 → TD-TC-016577.json<br>TC-016578 → TD-TC-016578.json<br>TC-016579 → TD-TC-016579.json<br>TC-016580 → TD-TC-016580.json<br>TC-016581 → TD-TC-016581.json<br>TC-016582 → TD-TC-016582.json<br>TC-016583 → TD-TC-016583.json<br>TC-016584 → TD-TC-016584.json<br>TC-016585 → TD-TC-016585.json<br>TC-016586 → TD-TC-016586.json<br>TC-016587 → TD-TC-016587.json<br>TC-016588 → TD-TC-016588.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016389.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016390** (BR12_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016390.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5560878923628432`**<br>• **Card Discretionary Block Data** = **`31072017115628472710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`163901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-016390.json line 10](<../../../../30_11_11_full_run/certegy_check/test_data/TD-TC-016390.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-016526 → TD-TC-016526.json<br>TC-016528 → TD-TC-016528.json<br>TC-016529 → TD-TC-016529.json<br>TC-016530 → TD-TC-016530.json<br>TC-016531 → TD-TC-016531.json<br>TC-016533 → TD-TC-016533.json<br>TC-016534 → TD-TC-016534.json<br>TC-016535 → TD-TC-016535.json<br>TC-016536 → TD-TC-016536.json<br>TC-016537 → TD-TC-016537.json<br>TC-016538 → TD-TC-016538.json<br>TC-016539 → TD-TC-016539.step1.purchase.json, TD-TC-016539.step2.totals.json<br>TC-016540 → TD-TC-016540.json<br>TC-016541 → TD-TC-016541.json<br>TC-016545 → TD-TC-016545.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016526** (BR12_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016526.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563189062627301`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`165261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`5UZDABRRAMIH…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`3101686762`**<br>• **Customer Last Name** = **`N43NRMI0OX7T24Q8SS694NQJ`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-016526.json line 41](<../../../../30_11_11_full_run/certegy_check/test_data/TD-TC-016526.json#L41>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-016403 → TD-TC-016403.step1.purchase.json, TD-TC-016403.step2.totals.json<br>TC-016427 → TD-TC-016427.step1.purchase.json, TD-TC-016427.step2.totals.json<br>TC-016448 → TD-TC-016448.step1.purchase.json, TD-TC-016448.step2.totals.json<br>TC-016479 → TD-TC-016479.step1.purchase.json, TD-TC-016479.step2.totals.json<br>TC-016500 → TD-TC-016500.step1.purchase.json, TD-TC-016500.step2.totals.json<br>TC-016520 → TD-TC-016520.step1.purchase.json, TD-TC-016520.step2.totals.json<br>TC-016539 → TD-TC-016539.step1.purchase.json, TD-TC-016539.step2.totals.json<br>TC-016560 → TD-TC-016560.step1.purchase.json, TD-TC-016560.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'CK  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016403** (BR12_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-016403.step1.purchase.json`, `TD-TC-016403.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-016403.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563539245660225`**<br>• **Card Discretionary Block Data** = **`31052016834726987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`164031`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-016403.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`WSDQXLS4`**<br>• **Software Version** = **`ECOR2EB6`**<br>• **Firmware Version** = **`AYDB13FN`**<br>• **Sequence Number** = **`164032`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`CK  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'CK  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `CK  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-016403.step2.totals.json line 20](<../../../../30_11_11_full_run/certegy_check/test_data/TD-TC-016403.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-016459 → TD-TC-016459.json<br>TC-016462 → TD-TC-016462.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016459** (BR12_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-016459.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `041`<br>• **Account Number** = **`5568376101793286`**<br>• **Card Discretionary Block Data** = **`3010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`164591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`EAZCENUS7TT1…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`0071231318`**<br>• **Customer Last Name** = **`NOIUFU95W29HI0KVWQAZZI99`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-016459.json line 23](<../../../../30_11_11_full_run/certegy_check/test_data/TD-TC-016459.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-016590 → TD-TC-016590.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016460.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016590** (BR12_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined"*<br>**Goal:** Check Data Segment (segment 110) omitted where p.244 requires it<br>**File:** `TD-TC-016590.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5564280655830953`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`165901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 168](<../../../../30_11_11_full_run/certegy_check/test_cases/test_cases.jsonl#L168>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-016457 → TD-TC-016457.json<br>TC-016461 → TD-TC-016461.json<br>TC-016462 → TD-TC-016462.json<br>TC-016464 → TD-TC-016464.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016459.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016457** (BR12_TS3_TC19)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-016457.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `041`<br>• **Account Number** = **`5561560568644937`**<br>• **Card Discretionary Block Data** = **`28081010116008103610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`164571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`EAZCENUS7TT1…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`0071231318`**<br>• **Customer Last Name** = **`NOIUFU95W29HI0KVWQAZZI99`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 62](<../../../../30_11_11_full_run/certegy_check/test_cases/test_cases.jsonl#L62>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-016390 → TD-TC-016390.json<br>TC-016396 → TD-TC-016396.json<br>TC-016397 → TD-TC-016397.json<br>TC-016401 → TD-TC-016401.json<br>TC-016413 → TD-TC-016413.json<br>TC-016419 → TD-TC-016419.json<br>TC-016420 → TD-TC-016420.json<br>TC-016424 → TD-TC-016424.json<br>TC-016434 → TD-TC-016434.json<br>TC-016441 → TD-TC-016441.json<br>TC-016445 → TD-TC-016445.json<br>TC-016465 → TD-TC-016465.json<br>TC-016472 → TD-TC-016472.json<br>TC-016476 → TD-TC-016476.json<br>TC-016485 → TD-TC-016485.json<br>TC-016492 → TD-TC-016492.json<br>TC-016497 → TD-TC-016497.json<br>TC-016499 → TD-TC-016499.json<br>TC-016506 → TD-TC-016506.json<br>TC-016513 → TD-TC-016513.json<br>TC-016517 → TD-TC-016517.json<br>TC-016526 → TD-TC-016526.json<br>TC-016533 → TD-TC-016533.json<br>TC-016537 → TD-TC-016537.json<br>TC-016546 → TD-TC-016546.json<br>TC-016553 → TD-TC-016553.json<br>TC-016557 → TD-TC-016557.json<br>TC-016590 → TD-TC-016590.json<br>TC-016592 → TD-TC-016592.json<br>TC-016593 → TD-TC-016593.json<br>TC-016594 → TD-TC-016594.json<br>TC-016597 → TD-TC-016597.json<br>TC-016598 → TD-TC-016598.json<br>TC-016599 → TD-TC-016599.json<br>TC-016601 → TD-TC-016601.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016390** (BR12_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-016390.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560878923628432`**<br>• **Card Discretionary Block Data** = **`31072017115628472710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`163901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/certegy_check/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-016603 → TD-TC-016603.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016603** (BR12_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-016603.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560895770833949`**<br>• **Card Discretionary Block Data** = **`29042014762925313910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`166031`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 177](<../../../../30_11_11_full_run/certegy_check/test_cases/test_cases.jsonl#L177>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-016526`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 039.**<br><br>Worklist main A2 (30-11): Opened TC-016526/016528/016529: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 039 in the response per the rule<br><br>**Recorded review:** `6e3e84d3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016526** (BR12_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016526.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-016526/016528/016529; no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A2 (30-11): Opened TC-016526/016528/016529: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-016526`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 045.**<br><br>Worklist main A3 (30-11): Opened TC-016526/016528/016529: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 045 in the response per the rule<br><br>**Recorded review:** `2286b8c9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016526** (BR12_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016526.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-016526/016528/016529; no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): Opened TC-016526/016528/016529: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-016459`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C5 (30-11): Opened the test case and TD-TC-016459.json: a Purchase Reversal on a Certegy check marked support to confirm, with several acceptable codes and no host setup stated (precedent C-04).<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `e7334a82`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016459** (BR12_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-016459.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response → response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the test case and TD-TC-016459.json: a Purchase Reversal on a Certegy check marked support to confirm, with several acceptable codes and no host setup stated (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-016526`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C6 (30-11): Opened TD-TC-016526.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `7dde3d16`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016526** (BR12_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016526.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0332 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-016526.json and sidecar: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-016458`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened TD-TC-016458.json: Card Type 041 is the Appendix E 2b financial code for Certegy check and U is a valid Appendix G type, so a Certegy check test is right not to send 020 Credit.<br><br>**Conclusion:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `ee24160d`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016458** (BR12_TS3_TC20)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 Certegy Check card (transaction not supported) → declined<br>**File:** `TD-TC-016458.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `U041 (Card Type 041)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened TD-TC-016458.json: Card Type 041 is the Appendix E 2b financial code for Certegy check and U is a valid Appendix G type, so a Certegy check test is right not to send 020 Credit.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-016460`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C2 (30-11): Opened TC-016460 and TD-TC-016460.json; spec-find shows Section 10.8.2 (PDF p.130) lists only Purchase as supported for check processing, so the not-supported premise rests on ATL105 text; the credit-card list the validator cites does not apply.<br><br>**Conclusion:** premise grounded in ATL105<br><br>**Recorded review:** `8588619b`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016460** (BR12_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Certegy Check card (transaction not supported) → declined<br>**File:** `TD-TC-016460.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C041) on a Certegy check → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TC-016460 and TD-TC-016460.json; spec-find shows Section 10.8.2 (PDF p.130) lists only Purchase as supported for check processing, so the not-supported premise rests on ATL105 text; the credit-card list the validator cites does not apply.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-016389`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C3 (30-11): Opened TD-TC-016389.json: Card Type 041 is the Appendix E 2b financial code for Certegy check, so this Certegy test is right not to send 020 Credit.<br><br>**Conclusion:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `244eb1c5`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016389** (BR12_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016389.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0041 (Card Type 041)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened TD-TC-016389.json: Card Type 041 is the Appendix E 2b financial code for Certegy check, so this Certegy test is right not to send 020 Credit.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-016602`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C4 (30-11): Opened TD-TC-016602.json: the negative objective is the omitted Segment 100 (only Segments 111 and 130 are sent), not a different terminal (precedent C-07).<br><br>**Conclusion:** second real terminal<br><br>**Recorded review:** `5d579880`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/certegy_check/Certegy_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016602** (BR12_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-016602.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `None (Segment 100 omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-016602.json: the negative objective is the omitted Segment 100 (only Segments 111 and 130 are sent), not a different terminal (precedent C-07).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal

</td>
</tr>
</tbody>
</table>
