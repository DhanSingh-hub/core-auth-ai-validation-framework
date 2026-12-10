# Run Set 30-11-2026: Defect Sheet (LML Check Service Check, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/lml_check_service_check/test_cases/test_cases.jsonl>) (177 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/lml_check_service_check/test_data>) (185 files)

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

**Main:** `atl105-full-generated-430c222f0a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `lml_check_service_check:main:20261130-222415-0ebccb` (status `finalized`)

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

**Main:** [LML_Check_Service_Check_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md>) · easy-read: [LML_Check_Service_Check_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md>)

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

10-18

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

19-22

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

10-18

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

19-22

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `lml_check_service_check@20261130-222415-0ebccb`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**8 TCs** (Main)<br>TC-049484 → TD-TC-049484.json<br>TC-049487 → TD-TC-049487.json<br>TC-049614 → TD-TC-049614.json<br>TC-049616 → TD-TC-049616.json<br>TC-049617 → TD-TC-049617.json<br>TC-049618 → TD-TC-049618.json<br>TC-049625 → TD-TC-049625.json<br>TC-049627 → TD-TC-049627.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>**What the checker reports:** 'C041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-049482.<br><br>**Fix:** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.539** (printed Appendix G-2), Appendix G. Valid Transaction Type Codes: "C Mail/Phone Reversal Mail/Telephone reversal/void" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=539>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049484** (BR92_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 LML Check Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-049484.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `C` + `041` ⚠️<br>• **Account Number** = **`5567034125232028`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494841`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`SPGMWOHMDRB2…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8833748770`**<br>• **Customer Last Name** = **`BGH7FLA8RZJUQZPG79TKVH4M`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** 'C041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `C041` ⚠️<br>• **Expected** = A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049484.json line 10](<../../../../30_11_11_full_run/lml_check_service_check/test_data/TD-TC-049484.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**163 TCs** (Main)<br>TC-049414 → TD-TC-049414.json<br>TC-049415 → TD-TC-049415.json<br>TC-049416 → TD-TC-049416.json<br>TC-049417 → TD-TC-049417.json<br>TC-049418 → TD-TC-049418.json<br>TC-049419 → TD-TC-049419.json<br>TC-049420 → TD-TC-049420.json<br>TC-049421 → TD-TC-049421.json<br>TC-049422 → TD-TC-049422.json<br>TC-049423 → TD-TC-049423.json<br>TC-049424 → TD-TC-049424.json<br>TC-049425 → TD-TC-049425.json<br>TC-049426 → TD-TC-049426.json<br>TC-049427 → TD-TC-049427.step1.purchase.json, TD-TC-049427.step2.totals.json<br>TC-049428 → TD-TC-049428.json<br>TC-049429 → TD-TC-049429.json<br>TC-049430 → TD-TC-049430.json<br>TC-049431 → TD-TC-049431.json<br>TC-049432 → TD-TC-049432.json<br>TC-049433 → TD-TC-049433.json<br>TC-049435 → TD-TC-049435.json<br>TC-049436 → TD-TC-049436.json<br>TC-049437 → TD-TC-049437.json<br>TC-049438 → TD-TC-049438.json<br>TC-049439 → TD-TC-049439.json<br>TC-049440 → TD-TC-049440.json<br>TC-049441 → TD-TC-049441.json<br>TC-049442 → TD-TC-049442.json<br>TC-049443 → TD-TC-049443.json<br>TC-049444 → TD-TC-049444.json<br>TC-049445 → TD-TC-049445.json<br>TC-049446 → TD-TC-049446.json<br>TC-049447 → TD-TC-049447.json<br>TC-049448 → TD-TC-049448.json<br>TC-049449 → TD-TC-049449.json<br>TC-049450 → TD-TC-049450.json<br>TC-049451 → TD-TC-049451.step1.purchase.json, TD-TC-049451.step2.totals.json<br>TC-049452 → TD-TC-049452.json<br>TC-049453 → TD-TC-049453.json<br>TC-049454 → TD-TC-049454.json<br>TC-049455 → TD-TC-049455.json<br>TC-049457 → TD-TC-049457.json<br>TC-049458 → TD-TC-049458.json<br>TC-049460 → TD-TC-049460.json<br>TC-049461 → TD-TC-049461.json<br>TC-049462 → TD-TC-049462.json<br>TC-049463 → TD-TC-049463.json<br>TC-049465 → TD-TC-049465.json<br>TC-049466 → TD-TC-049466.json<br>TC-049467 → TD-TC-049467.json<br>TC-049468 → TD-TC-049468.json<br>TC-049469 → TD-TC-049469.json<br>TC-049471 → TD-TC-049471.json<br>TC-049472 → TD-TC-049472.step1.purchase.json, TD-TC-049472.step2.totals.json<br>TC-049473 → TD-TC-049473.json<br>TC-049474 → TD-TC-049474.json<br>TC-049475 → TD-TC-049475.json<br>TC-049478 → TD-TC-049478.json<br>TC-049479 → TD-TC-049479.json<br>TC-049480 → TD-TC-049480.json<br>TC-049481 → TD-TC-049481.json<br>TC-049483 → TD-TC-049483.json<br>TC-049485 → TD-TC-049485.json<br>TC-049486 → TD-TC-049486.json<br>TC-049488 → TD-TC-049488.json<br>TC-049489 → TD-TC-049489.json<br>TC-049491 → TD-TC-049491.json<br>TC-049492 → TD-TC-049492.json<br>TC-049493 → TD-TC-049493.json<br>TC-049494 → TD-TC-049494.json<br>TC-049496 → TD-TC-049496.json<br>TC-049497 → TD-TC-049497.json<br>TC-049498 → TD-TC-049498.json<br>TC-049499 → TD-TC-049499.json<br>TC-049500 → TD-TC-049500.json<br>TC-049502 → TD-TC-049502.json<br>TC-049503 → TD-TC-049503.step1.purchase.json, TD-TC-049503.step2.totals.json<br>TC-049504 → TD-TC-049504.json<br>TC-049505 → TD-TC-049505.json<br>TC-049506 → TD-TC-049506.json<br>TC-049509 → TD-TC-049509.json<br>TC-049511 → TD-TC-049511.json<br>TC-049512 → TD-TC-049512.json<br>TC-049513 → TD-TC-049513.json<br>TC-049514 → TD-TC-049514.json<br>TC-049516 → TD-TC-049516.json<br>TC-049517 → TD-TC-049517.json<br>TC-049518 → TD-TC-049518.json<br>TC-049519 → TD-TC-049519.json<br>TC-049521 → TD-TC-049521.json<br>TC-049523 → TD-TC-049523.json<br>TC-049524 → TD-TC-049524.step1.purchase.json, TD-TC-049524.step2.totals.json<br>TC-049525 → TD-TC-049525.json<br>TC-049526 → TD-TC-049526.json<br>TC-049527 → TD-TC-049527.json<br>TC-049530 → TD-TC-049530.json<br>TC-049532 → TD-TC-049532.json<br>TC-049533 → TD-TC-049533.json<br>TC-049534 → TD-TC-049534.json<br>TC-049535 → TD-TC-049535.json<br>TC-049537 → TD-TC-049537.json<br>TC-049538 → TD-TC-049538.json<br>TC-049539 → TD-TC-049539.json<br>TC-049540 → TD-TC-049540.json<br>TC-049541 → TD-TC-049541.json<br>TC-049543 → TD-TC-049543.json<br>TC-049544 → TD-TC-049544.step1.purchase.json, TD-TC-049544.step2.totals.json<br>TC-049545 → TD-TC-049545.json<br>TC-049546 → TD-TC-049546.json<br>TC-049547 → TD-TC-049547.json<br>TC-049550 → TD-TC-049550.json<br>TC-049552 → TD-TC-049552.json<br>TC-049553 → TD-TC-049553.json<br>TC-049554 → TD-TC-049554.json<br>TC-049555 → TD-TC-049555.json<br>TC-049557 → TD-TC-049557.json<br>TC-049558 → TD-TC-049558.json<br>TC-049559 → TD-TC-049559.json<br>TC-049560 → TD-TC-049560.json<br>TC-049561 → TD-TC-049561.json<br>TC-049562 → TD-TC-049562.json<br>TC-049563 → TD-TC-049563.step1.purchase.json, TD-TC-049563.step2.totals.json<br>TC-049564 → TD-TC-049564.json<br>TC-049565 → TD-TC-049565.json<br>TC-049569 → TD-TC-049569.json<br>TC-049570 → TD-TC-049570.json<br>TC-049572 → TD-TC-049572.json<br>TC-049573 → TD-TC-049573.json<br>TC-049574 → TD-TC-049574.json<br>TC-049575 → TD-TC-049575.json<br>TC-049577 → TD-TC-049577.json<br>TC-049578 → TD-TC-049578.json<br>TC-049579 → TD-TC-049579.json<br>TC-049580 → TD-TC-049580.json<br>TC-049581 → TD-TC-049581.json<br>TC-049583 → TD-TC-049583.json<br>TC-049584 → TD-TC-049584.step1.purchase.json, TD-TC-049584.step2.totals.json<br>TC-049585 → TD-TC-049585.json<br>TC-049586 → TD-TC-049586.json<br>TC-049587 → TD-TC-049587.json<br>TC-049590 → TD-TC-049590.json<br>TC-049591 → TD-TC-049591.json<br>TC-049592 → TD-TC-049592.json<br>TC-049593 → TD-TC-049593.json<br>TC-049594 → TD-TC-049594.json<br>TC-049595 → TD-TC-049595.json<br>TC-049596 → TD-TC-049596.json<br>TC-049597 → TD-TC-049597.json<br>TC-049598 → TD-TC-049598.json<br>TC-049599 → TD-TC-049599.json<br>TC-049600 → TD-TC-049600.json<br>TC-049601 → TD-TC-049601.json<br>TC-049602 → TD-TC-049602.json<br>TC-049603 → TD-TC-049603.json<br>TC-049604 → TD-TC-049604.json<br>TC-049605 → TD-TC-049605.json<br>TC-049606 → TD-TC-049606.json<br>TC-049607 → TD-TC-049607.json<br>TC-049608 → TD-TC-049608.json<br>TC-049609 → TD-TC-049609.json<br>TC-049610 → TD-TC-049610.json<br>TC-049611 → TD-TC-049611.json<br>TC-049612 → TD-TC-049612.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-049413.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049414** (BR92_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049414.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5563652380405650`**<br>• **Card Discretionary Block Data** = **`29052016266438022210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-049414.json line 10](<../../../../30_11_11_full_run/lml_check_service_check/test_data/TD-TC-049414.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-049550 → TD-TC-049550.json<br>TC-049552 → TD-TC-049552.json<br>TC-049553 → TD-TC-049553.json<br>TC-049554 → TD-TC-049554.json<br>TC-049555 → TD-TC-049555.json<br>TC-049557 → TD-TC-049557.json<br>TC-049558 → TD-TC-049558.json<br>TC-049559 → TD-TC-049559.json<br>TC-049560 → TD-TC-049560.json<br>TC-049561 → TD-TC-049561.json<br>TC-049562 → TD-TC-049562.json<br>TC-049563 → TD-TC-049563.step1.purchase.json, TD-TC-049563.step2.totals.json<br>TC-049564 → TD-TC-049564.json<br>TC-049565 → TD-TC-049565.json<br>TC-049569 → TD-TC-049569.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5569902611621433`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`495501`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`ECV5F5CS0TYQ…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6066377044`**<br>• **Customer Last Name** = **`806W2PUAVM8Q9NMAJBEREIFE`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-049550.json line 41](<../../../../30_11_11_full_run/lml_check_service_check/test_data/TD-TC-049550.json#L41>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-049427 → TD-TC-049427.step1.purchase.json, TD-TC-049427.step2.totals.json<br>TC-049451 → TD-TC-049451.step1.purchase.json, TD-TC-049451.step2.totals.json<br>TC-049472 → TD-TC-049472.step1.purchase.json, TD-TC-049472.step2.totals.json<br>TC-049503 → TD-TC-049503.step1.purchase.json, TD-TC-049503.step2.totals.json<br>TC-049524 → TD-TC-049524.step1.purchase.json, TD-TC-049524.step2.totals.json<br>TC-049544 → TD-TC-049544.step1.purchase.json, TD-TC-049544.step2.totals.json<br>TC-049563 → TD-TC-049563.step1.purchase.json, TD-TC-049563.step2.totals.json<br>TC-049584 → TD-TC-049584.step1.purchase.json, TD-TC-049584.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049427** (BR92_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-049427.step1.purchase.json`, `TD-TC-049427.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-049427.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5568871779383410`**<br>• **Card Discretionary Block Data** = **`32102016218855276810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-049427.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`QAMK9GBA`**<br>• **Software Version** = **`VNR8FH4J`**<br>• **Firmware Version** = **`HFX8KD5M`**<br>• **Sequence Number** = **`494272`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`CK  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'CK  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `CK  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-049427.step2.totals.json line 20](<../../../../30_11_11_full_run/lml_check_service_check/test_data/TD-TC-049427.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-049483 → TD-TC-049483.json<br>TC-049486 → TD-TC-049486.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049483** (BR92_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-049483.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `041`<br>• **Account Number** = **`5565284448850707`**<br>• **Card Discretionary Block Data** = **`2812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494831`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`SPGMWOHMDRB2…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8833748770`**<br>• **Customer Last Name** = **`BGH7FLA8RZJUQZPG79TKVH4M`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-049483.json line 23](<../../../../30_11_11_full_run/lml_check_service_check/test_data/TD-TC-049483.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-049614 → TD-TC-049614.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-049484.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049614** (BR92_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined"*<br>**Goal:** Check Data Segment (segment 110) omitted where p.244 requires it<br>**File:** `TD-TC-049614.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560916677691980`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 168](<../../../../30_11_11_full_run/lml_check_service_check/test_cases/test_cases.jsonl#L168>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-049481 → TD-TC-049481.json<br>TC-049485 → TD-TC-049485.json<br>TC-049486 → TD-TC-049486.json<br>TC-049488 → TD-TC-049488.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-049483.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049481** (BR92_TS3_TC19)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-049481.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `041`<br>• **Account Number** = **`5561700448541172`**<br>• **Card Discretionary Block Data** = **`28011019248090361910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`SPGMWOHMDRB2…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8833748770`**<br>• **Customer Last Name** = **`BGH7FLA8RZJUQZPG79TKVH4M`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 62](<../../../../30_11_11_full_run/lml_check_service_check/test_cases/test_cases.jsonl#L62>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-049414 → TD-TC-049414.json<br>TC-049420 → TD-TC-049420.json<br>TC-049421 → TD-TC-049421.json<br>TC-049425 → TD-TC-049425.json<br>TC-049437 → TD-TC-049437.json<br>TC-049443 → TD-TC-049443.json<br>TC-049444 → TD-TC-049444.json<br>TC-049448 → TD-TC-049448.json<br>TC-049458 → TD-TC-049458.json<br>TC-049465 → TD-TC-049465.json<br>TC-049469 → TD-TC-049469.json<br>TC-049489 → TD-TC-049489.json<br>TC-049496 → TD-TC-049496.json<br>TC-049500 → TD-TC-049500.json<br>TC-049509 → TD-TC-049509.json<br>TC-049516 → TD-TC-049516.json<br>TC-049521 → TD-TC-049521.json<br>TC-049523 → TD-TC-049523.json<br>TC-049530 → TD-TC-049530.json<br>TC-049537 → TD-TC-049537.json<br>TC-049541 → TD-TC-049541.json<br>TC-049550 → TD-TC-049550.json<br>TC-049557 → TD-TC-049557.json<br>TC-049561 → TD-TC-049561.json<br>TC-049570 → TD-TC-049570.json<br>TC-049577 → TD-TC-049577.json<br>TC-049581 → TD-TC-049581.json<br>TC-049614 → TD-TC-049614.json<br>TC-049616 → TD-TC-049616.json<br>TC-049617 → TD-TC-049617.json<br>TC-049618 → TD-TC-049618.json<br>TC-049621 → TD-TC-049621.json<br>TC-049622 → TD-TC-049622.json<br>TC-049623 → TD-TC-049623.json<br>TC-049625 → TD-TC-049625.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049414** (BR92_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-049414.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5563652380405650`**<br>• **Card Discretionary Block Data** = **`29052016266438022210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`494141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/lml_check_service_check/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-049627 → TD-TC-049627.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049627** (BR92_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-049627.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560921970321194`**<br>• **Card Discretionary Block Data** = **`31122018679129180510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`496271`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 177](<../../../../30_11_11_full_run/lml_check_service_check/test_cases/test_cases.jsonl#L177>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A4 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `51aa6b18`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/18); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A5 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `f95fcd24`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/22); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A6 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `fb6876f8`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/26); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A7 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `4f2615e6`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/25); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A8 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `bc0fe752`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/27); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A9 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `71636d8d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/28); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A10 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `36606856`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/30); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD files of TC-049550/049552/049553; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-049483`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C5 (30-11): opened the test case and TD file; several codes accepted without a stated host setup (precedent G-14), and 10.8.2 lists only Purchase for checks.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `51074767`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049483** (BR92_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-049483.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (value null) for a Purchase Reversal 'support to confirm'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened the test case and TD file; several codes accepted without a stated host setup (precedent G-14), and 10.8.2 lists only Purchase for checks. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-049550`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C6 (30-11): opened TD-TC-049550.json (T005=101); the spec does not decide the expiry format for entry mode 10.<br><br>**Action:** MMYY or YYMM - not stated for stored credentials<br><br>**Recorded review:** `7ead852d`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049550** (BR92_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049550.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1132` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-049550.json (T005=101); the spec does not decide the expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** MMYY or YYMM - not stated for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-049482`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-049482.json; the test deliberately sends Void of a Merchandise Return on a check card (10.8.2 supports only Purchase), so U is the intended violation (G-08), and 041 is a valid check card type in Appendix E - not a second broken rule.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `4bc77a46`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049482** (BR92_TS3_TC20)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 LML Check Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-049482.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `U041 (Void of a Merchandise Return, Card Type 041 Certegy check)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-049482.json; the test deliberately sends Void of a Merchandise Return on a check card (10.8.2 supports only Purchase), so U is the intended violation (G-08), and 041 is a valid check card type in Appendix E - not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-049484`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C2 (30-11): opened TD-TC-049484.json and ATL105 10.8.2 ('The following transaction is supported for check processing: Purchase'); the premise is in ATL105, the credit list does not apply.<br><br>**Conclusion:** validator: Mail/Phone Reversal supported (10.1.2 credit list)<br><br>**Recorded review:** `623e3571`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049484** (BR92_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 LML Check Service Check card (transaction not supported) → declined<br>**File:** `TD-TC-049484.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective (Mail/Phone Reversal not supported)`<br><br>**Step 2: What the test data sends / setup.** `Prompt Code C041, Mail/Phone Reversal on a check card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-049484.json and ATL105 10.8.2 ('The following transaction is supported for check processing: Purchase'); the premise is in ATL105, the credit list does not apply.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Mail/Phone Reversal supported (10.1.2 credit list)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-049413`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C3 (30-11): opened TD-TC-049413.json and Appendix E ('041 Certegy (Formerly Telecredit) Check' is a financial prompt card type); 0041 is valid for a check service BR.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `6173831e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049413** (BR92_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-049413.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0041` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-049413.json and Appendix E ('041 Certegy (Formerly Telecredit) Check' is a financial prompt card type); 0041 is valid for a check service BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-049626`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C4 (30-11): opened TD-TC-049626.json (only Segments 111 and 130); the test omits Segment 100 deliberately, so there is no different-terminal step (precedent G-14).<br><br>**Conclusion:** validator: a real 'different terminal'<br><br>**Recorded review:** `86d141dd`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/lml_check_service_check/LML_Check_Service_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-049626** (BR92_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-049626.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 omitted on purpose (objective: required segment 100 omitted); terminal 'None'` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-049626.json (only Segments 111 and 130); the test omits Segment 100 deliberately, so there is no different-terminal step (precedent G-14).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: a real 'different terminal'

</td>
</tr>
</tbody>
</table>
