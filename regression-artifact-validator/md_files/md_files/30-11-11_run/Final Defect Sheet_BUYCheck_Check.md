# Run Set 30-11-2026: Defect Sheet (BUYCheck Check, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/buycheck_check/test_cases/test_cases.jsonl>) (177 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/buycheck_check/test_data>) (185 files)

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

**Main:** `atl105-full-generated-9e804af83c`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `buycheck_check:main:20261130-222126-4ecb69` (status `finalized`)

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

**Main:** [BUYCheck_Check_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md>) · easy-read: [BUYCheck_Check_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md>)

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

10-32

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

33-36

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (23 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

10-32

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

33-36

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

9 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `buycheck_check@20261130-222126-4ecb69`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**8 TCs** (Main)<br>TC-046492 → TD-TC-046492.json<br>TC-046495 → TD-TC-046495.json<br>TC-046622 → TD-TC-046622.json<br>TC-046624 → TD-TC-046624.json<br>TC-046625 → TD-TC-046625.json<br>TC-046626 → TD-TC-046626.json<br>TC-046633 → TD-TC-046633.json<br>TC-046635 → TD-TC-046635.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>**What the checker reports:** 'C041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046490.<br><br>**Fix:** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.539** (printed Appendix G-2), Appendix G. Valid Transaction Type Codes: "C Mail/Phone Reversal Mail/Telephone reversal/void" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=539>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046492** (BR84_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 BUYCheck Check card (transaction not supported) → declined<br>**File:** `TD-TC-046492.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `C` + `041` ⚠️<br>• **Account Number** = **`5533763052170055`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464921`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`QPUSSIWWRWO0…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`7437736888`**<br>• **Customer Last Name** = **`XLN311USHGLB1FM2FVPEVLXS`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** 'C041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `C041` ⚠️<br>• **Expected** = A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046492.json line 10](<../../../../30_11_11_full_run/buycheck_check/test_data/TD-TC-046492.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**163 TCs** (Main)<br>TC-046422 → TD-TC-046422.json<br>TC-046423 → TD-TC-046423.json<br>TC-046424 → TD-TC-046424.json<br>TC-046425 → TD-TC-046425.json<br>TC-046426 → TD-TC-046426.json<br>TC-046427 → TD-TC-046427.json<br>TC-046428 → TD-TC-046428.json<br>TC-046429 → TD-TC-046429.json<br>TC-046430 → TD-TC-046430.json<br>TC-046431 → TD-TC-046431.json<br>TC-046432 → TD-TC-046432.json<br>TC-046433 → TD-TC-046433.json<br>TC-046434 → TD-TC-046434.json<br>TC-046435 → TD-TC-046435.step1.purchase.json, TD-TC-046435.step2.totals.json<br>TC-046436 → TD-TC-046436.json<br>TC-046437 → TD-TC-046437.json<br>TC-046438 → TD-TC-046438.json<br>TC-046439 → TD-TC-046439.json<br>TC-046440 → TD-TC-046440.json<br>TC-046441 → TD-TC-046441.json<br>TC-046443 → TD-TC-046443.json<br>TC-046444 → TD-TC-046444.json<br>TC-046445 → TD-TC-046445.json<br>TC-046446 → TD-TC-046446.json<br>TC-046447 → TD-TC-046447.json<br>TC-046448 → TD-TC-046448.json<br>TC-046449 → TD-TC-046449.json<br>TC-046450 → TD-TC-046450.json<br>TC-046451 → TD-TC-046451.json<br>TC-046452 → TD-TC-046452.json<br>TC-046453 → TD-TC-046453.json<br>TC-046454 → TD-TC-046454.json<br>TC-046455 → TD-TC-046455.json<br>TC-046456 → TD-TC-046456.json<br>TC-046457 → TD-TC-046457.json<br>TC-046458 → TD-TC-046458.json<br>TC-046459 → TD-TC-046459.step1.purchase.json, TD-TC-046459.step2.totals.json<br>TC-046460 → TD-TC-046460.json<br>TC-046461 → TD-TC-046461.json<br>TC-046462 → TD-TC-046462.json<br>TC-046463 → TD-TC-046463.json<br>TC-046465 → TD-TC-046465.json<br>TC-046466 → TD-TC-046466.json<br>TC-046468 → TD-TC-046468.json<br>TC-046469 → TD-TC-046469.json<br>TC-046470 → TD-TC-046470.json<br>TC-046471 → TD-TC-046471.json<br>TC-046473 → TD-TC-046473.json<br>TC-046474 → TD-TC-046474.json<br>TC-046475 → TD-TC-046475.json<br>TC-046476 → TD-TC-046476.json<br>TC-046477 → TD-TC-046477.json<br>TC-046479 → TD-TC-046479.json<br>TC-046480 → TD-TC-046480.step1.purchase.json, TD-TC-046480.step2.totals.json<br>TC-046481 → TD-TC-046481.json<br>TC-046482 → TD-TC-046482.json<br>TC-046483 → TD-TC-046483.json<br>TC-046486 → TD-TC-046486.json<br>TC-046487 → TD-TC-046487.json<br>TC-046488 → TD-TC-046488.json<br>TC-046489 → TD-TC-046489.json<br>TC-046491 → TD-TC-046491.json<br>TC-046493 → TD-TC-046493.json<br>TC-046494 → TD-TC-046494.json<br>TC-046496 → TD-TC-046496.json<br>TC-046497 → TD-TC-046497.json<br>TC-046499 → TD-TC-046499.json<br>TC-046500 → TD-TC-046500.json<br>TC-046501 → TD-TC-046501.json<br>TC-046502 → TD-TC-046502.json<br>TC-046504 → TD-TC-046504.json<br>TC-046505 → TD-TC-046505.json<br>TC-046506 → TD-TC-046506.json<br>TC-046507 → TD-TC-046507.json<br>TC-046508 → TD-TC-046508.json<br>TC-046510 → TD-TC-046510.json<br>TC-046511 → TD-TC-046511.step1.purchase.json, TD-TC-046511.step2.totals.json<br>TC-046512 → TD-TC-046512.json<br>TC-046513 → TD-TC-046513.json<br>TC-046514 → TD-TC-046514.json<br>TC-046517 → TD-TC-046517.json<br>TC-046519 → TD-TC-046519.json<br>TC-046520 → TD-TC-046520.json<br>TC-046521 → TD-TC-046521.json<br>TC-046522 → TD-TC-046522.json<br>TC-046524 → TD-TC-046524.json<br>TC-046525 → TD-TC-046525.json<br>TC-046526 → TD-TC-046526.json<br>TC-046527 → TD-TC-046527.json<br>TC-046529 → TD-TC-046529.json<br>TC-046531 → TD-TC-046531.json<br>TC-046532 → TD-TC-046532.step1.purchase.json, TD-TC-046532.step2.totals.json<br>TC-046533 → TD-TC-046533.json<br>TC-046534 → TD-TC-046534.json<br>TC-046535 → TD-TC-046535.json<br>TC-046538 → TD-TC-046538.json<br>TC-046540 → TD-TC-046540.json<br>TC-046541 → TD-TC-046541.json<br>TC-046542 → TD-TC-046542.json<br>TC-046543 → TD-TC-046543.json<br>TC-046545 → TD-TC-046545.json<br>TC-046546 → TD-TC-046546.json<br>TC-046547 → TD-TC-046547.json<br>TC-046548 → TD-TC-046548.json<br>TC-046549 → TD-TC-046549.json<br>TC-046551 → TD-TC-046551.json<br>TC-046552 → TD-TC-046552.step1.purchase.json, TD-TC-046552.step2.totals.json<br>TC-046553 → TD-TC-046553.json<br>TC-046554 → TD-TC-046554.json<br>TC-046555 → TD-TC-046555.json<br>TC-046558 → TD-TC-046558.json<br>TC-046560 → TD-TC-046560.json<br>TC-046561 → TD-TC-046561.json<br>TC-046562 → TD-TC-046562.json<br>TC-046563 → TD-TC-046563.json<br>TC-046565 → TD-TC-046565.json<br>TC-046566 → TD-TC-046566.json<br>TC-046567 → TD-TC-046567.json<br>TC-046568 → TD-TC-046568.json<br>TC-046569 → TD-TC-046569.json<br>TC-046570 → TD-TC-046570.json<br>TC-046571 → TD-TC-046571.step1.purchase.json, TD-TC-046571.step2.totals.json<br>TC-046572 → TD-TC-046572.json<br>TC-046573 → TD-TC-046573.json<br>TC-046577 → TD-TC-046577.json<br>TC-046578 → TD-TC-046578.json<br>TC-046580 → TD-TC-046580.json<br>TC-046581 → TD-TC-046581.json<br>TC-046582 → TD-TC-046582.json<br>TC-046583 → TD-TC-046583.json<br>TC-046585 → TD-TC-046585.json<br>TC-046586 → TD-TC-046586.json<br>TC-046587 → TD-TC-046587.json<br>TC-046588 → TD-TC-046588.json<br>TC-046589 → TD-TC-046589.json<br>TC-046591 → TD-TC-046591.json<br>TC-046592 → TD-TC-046592.step1.purchase.json, TD-TC-046592.step2.totals.json<br>TC-046593 → TD-TC-046593.json<br>TC-046594 → TD-TC-046594.json<br>TC-046595 → TD-TC-046595.json<br>TC-046598 → TD-TC-046598.json<br>TC-046599 → TD-TC-046599.json<br>TC-046600 → TD-TC-046600.json<br>TC-046601 → TD-TC-046601.json<br>TC-046602 → TD-TC-046602.json<br>TC-046603 → TD-TC-046603.json<br>TC-046604 → TD-TC-046604.json<br>TC-046605 → TD-TC-046605.json<br>TC-046606 → TD-TC-046606.json<br>TC-046607 → TD-TC-046607.json<br>TC-046608 → TD-TC-046608.json<br>TC-046609 → TD-TC-046609.json<br>TC-046610 → TD-TC-046610.json<br>TC-046611 → TD-TC-046611.json<br>TC-046612 → TD-TC-046612.json<br>TC-046613 → TD-TC-046613.json<br>TC-046614 → TD-TC-046614.json<br>TC-046615 → TD-TC-046615.json<br>TC-046616 → TD-TC-046616.json<br>TC-046617 → TD-TC-046617.json<br>TC-046618 → TD-TC-046618.json<br>TC-046619 → TD-TC-046619.json<br>TC-046620 → TD-TC-046620.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046421.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046422** (BR84_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046422.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5560986206216088`**<br>• **Card Discretionary Block Data** = **`32062018218020770110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046422.json line 10](<../../../../30_11_11_full_run/buycheck_check/test_data/TD-TC-046422.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-046558 → TD-TC-046558.json<br>TC-046560 → TD-TC-046560.json<br>TC-046561 → TD-TC-046561.json<br>TC-046562 → TD-TC-046562.json<br>TC-046563 → TD-TC-046563.json<br>TC-046565 → TD-TC-046565.json<br>TC-046566 → TD-TC-046566.json<br>TC-046567 → TD-TC-046567.json<br>TC-046568 → TD-TC-046568.json<br>TC-046569 → TD-TC-046569.json<br>TC-046570 → TD-TC-046570.json<br>TC-046571 → TD-TC-046571.step1.purchase.json, TD-TC-046571.step2.totals.json<br>TC-046572 → TD-TC-046572.json<br>TC-046573 → TD-TC-046573.json<br>TC-046577 → TD-TC-046577.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560911216419837`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`465581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`F019QSGQERIQ…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`6394372970`**<br>• **Customer Last Name** = **`XUK70R201KMV4YOECYFO68CG`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-046558.json line 41](<../../../../30_11_11_full_run/buycheck_check/test_data/TD-TC-046558.json#L41>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-046435 → TD-TC-046435.step1.purchase.json, TD-TC-046435.step2.totals.json<br>TC-046459 → TD-TC-046459.step1.purchase.json, TD-TC-046459.step2.totals.json<br>TC-046480 → TD-TC-046480.step1.purchase.json, TD-TC-046480.step2.totals.json<br>TC-046511 → TD-TC-046511.step1.purchase.json, TD-TC-046511.step2.totals.json<br>TC-046532 → TD-TC-046532.step1.purchase.json, TD-TC-046532.step2.totals.json<br>TC-046552 → TD-TC-046552.step1.purchase.json, TD-TC-046552.step2.totals.json<br>TC-046571 → TD-TC-046571.step1.purchase.json, TD-TC-046571.step2.totals.json<br>TC-046592 → TD-TC-046592.step1.purchase.json, TD-TC-046592.step2.totals.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046435** (BR84_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-046435.step1.purchase.json`, `TD-TC-046435.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046435.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5569211033955233`**<br>• **Card Discretionary Block Data** = **`32102015801596106710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464351`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-046435.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`A57AJQP8`**<br>• **Software Version** = **`I6Y9AREN`**<br>• **Firmware Version** = **`VVNINUHL`**<br>• **Sequence Number** = **`464352`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`CK  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'CK  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `CK  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-046435.step2.totals.json line 20](<../../../../30_11_11_full_run/buycheck_check/test_data/TD-TC-046435.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-046491 → TD-TC-046491.json<br>TC-046494 → TD-TC-046494.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046491** (BR84_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-046491.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `041`<br>• **Account Number** = **`5565796061814660`**<br>• **Card Discretionary Block Data** = **`3002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464911`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`QPUSSIWWRWO0…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`7437736888`**<br>• **Customer Last Name** = **`XLN311USHGLB1FM2FVPEVLXS`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-046491.json line 23](<../../../../30_11_11_full_run/buycheck_check/test_data/TD-TC-046491.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-046622 → TD-TC-046622.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-046492.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046622** (BR84_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined"*<br>**Goal:** Check Data Segment (segment 110) omitted where p.244 requires it<br>**File:** `TD-TC-046622.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560830494913768`**<br>• **Card Discretionary Block Data** = **`0630`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 168](<../../../../30_11_11_full_run/buycheck_check/test_cases/test_cases.jsonl#L168>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-046489 → TD-TC-046489.json<br>TC-046493 → TD-TC-046493.json<br>TC-046494 → TD-TC-046494.json<br>TC-046496 → TD-TC-046496.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046491.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046489** (BR84_TS3_TC19)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-046489.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `041`<br>• **Account Number** = **`5564060435608493`**<br>• **Card Discretionary Block Data** = **`31041013382106505210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`QPUSSIWWRWO0…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`7437736888`**<br>• **Customer Last Name** = **`XLN311USHGLB1FM2FVPEVLXS`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 62](<../../../../30_11_11_full_run/buycheck_check/test_cases/test_cases.jsonl#L62>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-046422 → TD-TC-046422.json<br>TC-046428 → TD-TC-046428.json<br>TC-046429 → TD-TC-046429.json<br>TC-046433 → TD-TC-046433.json<br>TC-046445 → TD-TC-046445.json<br>TC-046451 → TD-TC-046451.json<br>TC-046452 → TD-TC-046452.json<br>TC-046456 → TD-TC-046456.json<br>TC-046466 → TD-TC-046466.json<br>TC-046473 → TD-TC-046473.json<br>TC-046477 → TD-TC-046477.json<br>TC-046497 → TD-TC-046497.json<br>TC-046504 → TD-TC-046504.json<br>TC-046508 → TD-TC-046508.json<br>TC-046517 → TD-TC-046517.json<br>TC-046524 → TD-TC-046524.json<br>TC-046529 → TD-TC-046529.json<br>TC-046531 → TD-TC-046531.json<br>TC-046538 → TD-TC-046538.json<br>TC-046545 → TD-TC-046545.json<br>TC-046549 → TD-TC-046549.json<br>TC-046558 → TD-TC-046558.json<br>TC-046565 → TD-TC-046565.json<br>TC-046569 → TD-TC-046569.json<br>TC-046578 → TD-TC-046578.json<br>TC-046585 → TD-TC-046585.json<br>TC-046589 → TD-TC-046589.json<br>TC-046622 → TD-TC-046622.json<br>TC-046624 → TD-TC-046624.json<br>TC-046625 → TD-TC-046625.json<br>TC-046626 → TD-TC-046626.json<br>TC-046629 → TD-TC-046629.json<br>TC-046630 → TD-TC-046630.json<br>TC-046631 → TD-TC-046631.json<br>TC-046633 → TD-TC-046633.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046422** (BR84_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046422.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560986206216088`**<br>• **Card Discretionary Block Data** = **`32062018218020770110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`464221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/buycheck_check/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-046635 → TD-TC-046635.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046635** (BR84_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-046635.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5561143995718374`**<br>• **Card Discretionary Block Data** = **`31012010312851281210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466351`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 177](<../../../../30_11_11_full_run/buycheck_check/test_cases/test_cases.jsonl#L177>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `782101b1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `ea8b13ba`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `263abe39`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A4 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-046 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `640efdd8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `7db79bf4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `b712c431`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A5 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-051 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `d15b51ed`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `f2a93cd2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `1915344d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A6 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-058 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `e853c221`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `bd24554e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `85c071d8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A7 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-060 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `281fae83`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `c85ab37d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `9762c58f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A8 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-061 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `87b0dc1e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `c850a22c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `de467b20`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A9 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-062 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `7a564bc8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `requests send Table 049 only as 021C (sub-table 02); no I-049/18/22/25-30 requested` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-046560`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `657b2f17`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046560** (BR84_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-046560.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-046561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 sub-tables (request) / Appendix K response table.**<br><br>Same as TC-046558: Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files.<br><br>**Action:** response-side table per rule<br><br>**Recorded review:** `57a3cd22`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046561** (BR84_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-046561.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 sub-tables (request) / Appendix K response table`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-046558: Worklist main A10 (30-11): opened TC-046558, TC-046560, TC-046561 test data; ADDINFO-RULE-063 governs data RETURNED in the response, which cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** response-side table per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-046491`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C5 (30-11): opened TC-046491; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `970c107f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046491** (BR84_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-046491.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code (step 1)`<br><br>**Step 2: What the test data sends / setup.** `acceptable 0, 2; value null` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-046491; several approval codes accepted without a stated host setup - precedent: C-04 NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-046558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C6 (30-11): opened TD-TC-046558 (Table 005 = 101, CDBD 0728); no rule states the expiry format for stored credentials - S-xx precedent NEEDS_SME.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `1fc01d8c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046558** (BR84_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0728` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-046558 (Table 005 = 101, CDBD 0728); no rule states the expiry format for stored credentials - S-xx precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-046490`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): opened TD-TC-046490; Card Type 041 is a Check card type in Appendix E 2b (compendium p.274) and BUYCheck is authorizer 80, type Check (p.271), so expecting 020 Credit is a false positive.<br><br>**Conclusion:** a check card type<br><br>**Recorded review:** `ff24af7a`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046490** (BR84_TS3_TC20)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 BUYCheck Check card (transaction not supported) → declined<br>**File:** `TD-TC-046490.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `U041` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TD-TC-046490; Card Type 041 is a Check card type in Appendix E 2b (compendium p.274) and BUYCheck is authorizer 80, type Check (p.271), so expecting 020 Credit is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a check card type

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-046492`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C2 (30-11): opened TC-046492; the validator cites the credit list (10.1.2), but ATL105 2026-3 PDF p.130 (10.8.2) states only Purchase is supported for check processing, so the premise has an ATL105 basis (Chapter 10, G-09).<br><br>**Conclusion:** negative premise grounded in ATL105<br><br>**Recorded review:** `fdd0aa33`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046492** (BR84_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 BUYCheck Check card (transaction not supported) → declined<br>**File:** `TD-TC-046492.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C041) on a BUYCheck check → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-046492; the validator cites the credit list (10.1.2), but ATL105 2026-3 PDF p.130 (10.8.2) states only Purchase is supported for check processing, so the premise has an ATL105 basis (Chapter 10, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** negative premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-046421`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C3 (30-11): opened TD-TC-046421; 041 is a Check card type (Appendix E 2b, compendium p.274) matching BUYCheck authorizer 80 type Check (p.271); the 'not 020 Credit' finding is a false positive.<br><br>**Conclusion:** a check card type<br><br>**Recorded review:** `270c4aef`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046421** (BR84_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-046421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0041` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-046421; 041 is a Check card type (Appendix E 2b, compendium p.274) matching BUYCheck authorizer 80 type Check (p.271); the 'not 020 Credit' finding is a false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a check card type

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-046634`<br>Step `1`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C4 (30-11): opened TD-TC-046634; the test deliberately omits Segment 100 (N-C7), so there is no 'different terminal' - precedent: C-07 on Segment 100 omission REJECTED.<br><br>**Conclusion:** no terminal finding on a Segment 100 omission test<br><br>**Recorded review:** `e3ef7977`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buycheck_check/BUYCheck_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046634** (BR84_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-046634.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `None (Segment 100 omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-046634; the test deliberately omits Segment 100 (N-C7), so there is no 'different terminal' - precedent: C-07 on Segment 100 omission REJECTED.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no terminal finding on a Segment 100 omission test

</td>
</tr>
</tbody>
</table>
