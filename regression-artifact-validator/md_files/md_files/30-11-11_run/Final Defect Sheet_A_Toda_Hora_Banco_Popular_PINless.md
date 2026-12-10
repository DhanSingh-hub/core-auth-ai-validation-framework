# Run Set 30-11-2026: Defect Sheet (A Toda Hora Banco Popular PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-f03f48600e`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `a_toda_hora_banco_popular_pinless_debit:main:20261130-221517-16394f` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md>) · easy-read: [A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md>)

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

11-40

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

41-42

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (29 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-40

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

41-42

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

Generated from the finalized batch(es) `a_toda_hora_banco_popular_pinless_debit@20261130-221517-16394f`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**20 TCs** (Main)<br>TC-027444 → TD-TC-027444.json<br>TC-027475 → TD-TC-027475.json<br>TC-027503 → TD-TC-027503.json<br>TC-027508 → TD-TC-027508.json<br>TC-027510 → TD-TC-027510.json<br>TC-027512 → TD-TC-027512.json<br>TC-027540 → TD-TC-027540.json<br>TC-027568 → TD-TC-027568.json<br>TC-027596 → TD-TC-027596.json<br>TC-027623 → TD-TC-027623.json<br>TC-027652 → TD-TC-027652.json<br>TC-027657 → TD-TC-027657.json<br>TC-027661 → TD-TC-027661.json<br>TC-027664 → TD-TC-027664.json<br>TC-027667 → TD-TC-027667.json<br>TC-027670 → TD-TC-027670.json<br>TC-027673 → TD-TC-027673.json<br>TC-027676 → TD-TC-027676.json<br>TC-027679 → TD-TC-027679.json<br>TC-027719 → TD-TC-027719.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a debit-network card type, not 001<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027444** (BR37_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-027444.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5164312832570873`**<br>• **Card Discretionary Block Data** = **`300120190652133`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274441`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit-network card type, not 001<br><br>**Check by hand:** step 1, [TD-TC-027444.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027444.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-027414 → TD-TC-027414.json<br>TC-027415 → TD-TC-027415.json<br>TC-027416 → TD-TC-027416.json<br>TC-027417 → TD-TC-027417.json<br>TC-027418 → TD-TC-027418.json<br>TC-027419 → TD-TC-027419.json<br>TC-027420 → TD-TC-027420.json<br>TC-027421 → TD-TC-027421.json<br>TC-027422 → TD-TC-027422.json<br>TC-027423 → TD-TC-027423.json<br>TC-027424 → TD-TC-027424.json<br>TC-027425 → TD-TC-027425.json<br>TC-027428 → TD-TC-027428.json<br>TC-027429 → TD-TC-027429.json<br>TC-027430 → TD-TC-027430.json<br>TC-027438 → TD-TC-027438.json<br>TC-027439 → TD-TC-027439.json<br>TC-027440 → TD-TC-027440.json<br>TC-027441 → TD-TC-027441.json<br>TC-027442 → TD-TC-027442.json<br>TC-027443 → TD-TC-027443.json<br>TC-027445 → TD-TC-027445.json<br>TC-027446 → TD-TC-027446.json<br>TC-027447 → TD-TC-027447.json<br>TC-027448 → TD-TC-027448.json<br>TC-027449 → TD-TC-027449.json<br>TC-027450 → TD-TC-027450.json<br>TC-027451 → TD-TC-027451.json<br>TC-027452 → TD-TC-027452.json<br>TC-027453 → TD-TC-027453.json<br>TC-027454 → TD-TC-027454.json<br>TC-027455 → TD-TC-027455.json<br>TC-027456 → TD-TC-027456.json<br>TC-027457 → TD-TC-027457.json<br>TC-027460 → TD-TC-027460.json<br>TC-027461 → TD-TC-027461.json<br>TC-027462 → TD-TC-027462.json<br>TC-027463 → TD-TC-027463.json<br>TC-027471 → TD-TC-027471.json<br>TC-027472 → TD-TC-027472.json<br>TC-027473 → TD-TC-027473.json<br>TC-027474 → TD-TC-027474.json<br>TC-027476 → TD-TC-027476.json<br>TC-027477 → TD-TC-027477.json<br>TC-027479 → TD-TC-027479.json<br>TC-027480 → TD-TC-027480.json<br>TC-027481 → TD-TC-027481.json<br>TC-027482 → TD-TC-027482.json<br>TC-027484 → TD-TC-027484.json<br>TC-027485 → TD-TC-027485.json<br>TC-027486 → TD-TC-027486.json<br>TC-027487 → TD-TC-027487.json<br>TC-027490 → TD-TC-027490.json<br>TC-027492 → TD-TC-027492.json<br>TC-027500 → TD-TC-027500.json<br>TC-027501 → TD-TC-027501.json<br>TC-027502 → TD-TC-027502.json<br>TC-027505 → TD-TC-027505.json<br>TC-027506 → TD-TC-027506.json<br>TC-027507 → TD-TC-027507.json<br>TC-027509 → TD-TC-027509.json<br>TC-027511 → TD-TC-027511.json<br>TC-027513 → TD-TC-027513.json<br>TC-027514 → TD-TC-027514.json<br>TC-027516 → TD-TC-027516.json<br>TC-027517 → TD-TC-027517.json<br>TC-027518 → TD-TC-027518.json<br>TC-027519 → TD-TC-027519.json<br>TC-027521 → TD-TC-027521.json<br>TC-027522 → TD-TC-027522.json<br>TC-027523 → TD-TC-027523.json<br>TC-027524 → TD-TC-027524.json<br>TC-027527 → TD-TC-027527.json<br>TC-027529 → TD-TC-027529.json<br>TC-027537 → TD-TC-027537.json<br>TC-027538 → TD-TC-027538.json<br>TC-027539 → TD-TC-027539.json<br>TC-027542 → TD-TC-027542.json<br>TC-027544 → TD-TC-027544.json<br>TC-027545 → TD-TC-027545.json<br>TC-027546 → TD-TC-027546.json<br>TC-027547 → TD-TC-027547.json<br>TC-027549 → TD-TC-027549.json<br>TC-027550 → TD-TC-027550.json<br>TC-027551 → TD-TC-027551.json<br>TC-027552 → TD-TC-027552.json<br>TC-027555 → TD-TC-027555.json<br>TC-027557 → TD-TC-027557.json<br>TC-027565 → TD-TC-027565.json<br>TC-027566 → TD-TC-027566.json<br>TC-027567 → TD-TC-027567.json<br>TC-027570 → TD-TC-027570.json<br>TC-027572 → TD-TC-027572.json<br>TC-027573 → TD-TC-027573.json<br>TC-027574 → TD-TC-027574.json<br>TC-027575 → TD-TC-027575.json<br>TC-027577 → TD-TC-027577.json<br>TC-027578 → TD-TC-027578.json<br>TC-027579 → TD-TC-027579.json<br>TC-027580 → TD-TC-027580.json<br>TC-027583 → TD-TC-027583.json<br>TC-027585 → TD-TC-027585.json<br>TC-027593 → TD-TC-027593.json<br>TC-027594 → TD-TC-027594.json<br>TC-027595 → TD-TC-027595.json<br>TC-027598 → TD-TC-027598.json<br>TC-027600 → TD-TC-027600.json<br>TC-027601 → TD-TC-027601.json<br>TC-027602 → TD-TC-027602.json<br>TC-027603 → TD-TC-027603.json<br>TC-027605 → TD-TC-027605.json<br>TC-027606 → TD-TC-027606.json<br>TC-027607 → TD-TC-027607.json<br>TC-027608 → TD-TC-027608.json<br>TC-027611 → TD-TC-027611.json<br>TC-027612 → TD-TC-027612.json<br>TC-027620 → TD-TC-027620.json<br>TC-027621 → TD-TC-027621.json<br>TC-027625 → TD-TC-027625.json<br>TC-027626 → TD-TC-027626.json<br>TC-027628 → TD-TC-027628.json<br>TC-027629 → TD-TC-027629.json<br>TC-027630 → TD-TC-027630.json<br>TC-027631 → TD-TC-027631.json<br>TC-027633 → TD-TC-027633.json<br>TC-027634 → TD-TC-027634.json<br>TC-027635 → TD-TC-027635.json<br>TC-027636 → TD-TC-027636.json<br>TC-027639 → TD-TC-027639.json<br>TC-027641 → TD-TC-027641.json<br>TC-027649 → TD-TC-027649.json<br>TC-027650 → TD-TC-027650.json<br>TC-027651 → TD-TC-027651.json<br>TC-027654 → TD-TC-027654.json<br>TC-027656 → TD-TC-027656.json<br>TC-027658 → TD-TC-027658.json<br>TC-027660 → TD-TC-027660.json<br>TC-027662 → TD-TC-027662.json<br>TC-027665 → TD-TC-027665.json<br>TC-027668 → TD-TC-027668.json<br>TC-027671 → TD-TC-027671.json<br>TC-027674 → TD-TC-027674.json<br>TC-027677 → TD-TC-027677.json<br>TC-027680 → TD-TC-027680.json<br>TC-027681 → TD-TC-027681.json<br>TC-027682 → TD-TC-027682.json<br>TC-027683 → TD-TC-027683.json<br>TC-027684 → TD-TC-027684.json<br>TC-027685 → TD-TC-027685.json<br>TC-027686 → TD-TC-027686.json<br>TC-027687 → TD-TC-027687.json<br>TC-027688 → TD-TC-027688.json<br>TC-027689 → TD-TC-027689.json<br>TC-027690 → TD-TC-027690.json<br>TC-027691 → TD-TC-027691.json<br>TC-027692 → TD-TC-027692.json<br>TC-027693 → TD-TC-027693.json<br>TC-027694 → TD-TC-027694.json<br>TC-027695 → TD-TC-027695.json<br>TC-027696 → TD-TC-027696.json<br>TC-027697 → TD-TC-027697.json<br>TC-027698 → TD-TC-027698.json<br>TC-027699 → TD-TC-027699.json<br>TC-027700 → TD-TC-027700.json<br>TC-027701 → TD-TC-027701.json<br>TC-027702 → TD-TC-027702.json<br>TC-027703 → TD-TC-027703.json<br>TC-027704 → TD-TC-027704.json<br>TC-027705 → TD-TC-027705.json<br>TC-027706 → TD-TC-027706.json<br>TC-027707 → TD-TC-027707.json<br>TC-027708 → TD-TC-027708.json<br>TC-027709 → TD-TC-027709.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** a debit-network card type, not 001<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027414** (BR37_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027414.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5562153598635205`**<br>• **Card Discretionary Block Data** = **`28102016081796738912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** a debit-network card type, not 001<br><br>**Check by hand:** step 1, [TD-TC-027414.json line 10](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027414.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**63 TCs** (Main)<br>TC-027427 → TD-TC-027427.step1.purchase.json, TD-TC-027427.step2.timeout-reversal.json<br>TC-027431 → TD-TC-027431.step1.purchase.json, TD-TC-027431.step2.timeout-reversal.json<br>TC-027432 → TD-TC-027432.step1.purchase.json, TD-TC-027432.step2.timeout-reversal.json, TD-TC-027432.step3.timeout-reversal.json<br>TC-027433 → TD-TC-027433.step1.purchase.json, TD-TC-027433.step2.timeout-reversal.json<br>TC-027434 → TD-TC-027434.step1.purchase.json, TD-TC-027434.step2.timeout-reversal.json<br>TC-027435 → TD-TC-027435.step1.purchase.json, TD-TC-027435.step2.timeout-reversal.json<br>TC-027436 → TD-TC-027436.step1.purchase.json, TD-TC-027436.step2.timeout-reversal.json, TD-TC-027436.step3.timeout-reversal.json, TD-TC-027436.step4.timeout-reversal.json<br>TC-027458 → TD-TC-027458.step1.purchase.json, TD-TC-027458.step2.timeout-reversal.json<br>TC-027459 → TD-TC-027459.step1.purchase.json, TD-TC-027459.step2.timeout-reversal.json<br>TC-027464 → TD-TC-027464.step1.purchase.json, TD-TC-027464.step2.timeout-reversal.json<br>TC-027465 → TD-TC-027465.step1.purchase.json, TD-TC-027465.step2.timeout-reversal.json, TD-TC-027465.step3.timeout-reversal.json<br>TC-027466 → TD-TC-027466.step1.purchase.json, TD-TC-027466.step2.timeout-reversal.json<br>TC-027467 → TD-TC-027467.step1.purchase.json, TD-TC-027467.step2.timeout-reversal.json<br>TC-027468 → TD-TC-027468.step1.purchase.json, TD-TC-027468.step2.timeout-reversal.json<br>TC-027469 → TD-TC-027469.step1.purchase.json, TD-TC-027469.step2.timeout-reversal.json, TD-TC-027469.step3.timeout-reversal.json, TD-TC-027469.step4.timeout-reversal.json<br>TC-027488 → TD-TC-027488.step1.purchase.json, TD-TC-027488.step2.timeout-reversal.json<br>TC-027489 → TD-TC-027489.step1.purchase.json, TD-TC-027489.step2.timeout-reversal.json<br>TC-027493 → TD-TC-027493.step1.purchase.json, TD-TC-027493.step2.timeout-reversal.json<br>TC-027494 → TD-TC-027494.step1.purchase.json, TD-TC-027494.step2.timeout-reversal.json, TD-TC-027494.step3.timeout-reversal.json<br>TC-027495 → TD-TC-027495.step1.purchase.json, TD-TC-027495.step2.timeout-reversal.json<br>TC-027496 → TD-TC-027496.step1.purchase.json, TD-TC-027496.step2.timeout-reversal.json<br>TC-027497 → TD-TC-027497.step1.purchase.json, TD-TC-027497.step2.timeout-reversal.json<br>TC-027498 → TD-TC-027498.step1.purchase.json, TD-TC-027498.step2.timeout-reversal.json, TD-TC-027498.step3.timeout-reversal.json, TD-TC-027498.step4.timeout-reversal.json<br>TC-027525 → TD-TC-027525.step1.purchase.json, TD-TC-027525.step2.timeout-reversal.json<br>TC-027526 → TD-TC-027526.step1.purchase.json, TD-TC-027526.step2.timeout-reversal.json<br>TC-027530 → TD-TC-027530.step1.purchase.json, TD-TC-027530.step2.timeout-reversal.json<br>TC-027531 → TD-TC-027531.step1.purchase.json, TD-TC-027531.step2.timeout-reversal.json, TD-TC-027531.step3.timeout-reversal.json<br>TC-027532 → TD-TC-027532.step1.purchase.json, TD-TC-027532.step2.timeout-reversal.json<br>TC-027533 → TD-TC-027533.step1.purchase.json, TD-TC-027533.step2.timeout-reversal.json<br>TC-027534 → TD-TC-027534.step1.purchase.json, TD-TC-027534.step2.timeout-reversal.json<br>TC-027535 → TD-TC-027535.step1.purchase.json, TD-TC-027535.step2.timeout-reversal.json, TD-TC-027535.step3.timeout-reversal.json, TD-TC-027535.step4.timeout-reversal.json<br>TC-027553 → TD-TC-027553.step1.purchase.json, TD-TC-027553.step2.timeout-reversal.json<br>TC-027554 → TD-TC-027554.step1.purchase.json, TD-TC-027554.step2.timeout-reversal.json<br>TC-027558 → TD-TC-027558.step1.purchase.json, TD-TC-027558.step2.timeout-reversal.json<br>TC-027559 → TD-TC-027559.step1.purchase.json, TD-TC-027559.step2.timeout-reversal.json, TD-TC-027559.step3.timeout-reversal.json<br>TC-027560 → TD-TC-027560.step1.purchase.json, TD-TC-027560.step2.timeout-reversal.json<br>TC-027561 → TD-TC-027561.step1.purchase.json, TD-TC-027561.step2.timeout-reversal.json<br>TC-027562 → TD-TC-027562.step1.purchase.json, TD-TC-027562.step2.timeout-reversal.json<br>TC-027563 → TD-TC-027563.step1.purchase.json, TD-TC-027563.step2.timeout-reversal.json, TD-TC-027563.step3.timeout-reversal.json, TD-TC-027563.step4.timeout-reversal.json<br>TC-027581 → TD-TC-027581.step1.purchase.json, TD-TC-027581.step2.timeout-reversal.json<br>TC-027582 → TD-TC-027582.step1.purchase.json, TD-TC-027582.step2.timeout-reversal.json<br>TC-027586 → TD-TC-027586.step1.purchase.json, TD-TC-027586.step2.timeout-reversal.json<br>TC-027587 → TD-TC-027587.step1.purchase.json, TD-TC-027587.step2.timeout-reversal.json, TD-TC-027587.step3.timeout-reversal.json<br>TC-027588 → TD-TC-027588.step1.purchase.json, TD-TC-027588.step2.timeout-reversal.json<br>TC-027589 → TD-TC-027589.step1.purchase.json, TD-TC-027589.step2.timeout-reversal.json<br>TC-027590 → TD-TC-027590.step1.purchase.json, TD-TC-027590.step2.timeout-reversal.json<br>TC-027591 → TD-TC-027591.step1.purchase.json, TD-TC-027591.step2.timeout-reversal.json, TD-TC-027591.step3.timeout-reversal.json, TD-TC-027591.step4.timeout-reversal.json<br>TC-027609 → TD-TC-027609.step1.purchase.json, TD-TC-027609.step2.timeout-reversal.json<br>TC-027610 → TD-TC-027610.step1.purchase.json, TD-TC-027610.step2.timeout-reversal.json<br>TC-027613 → TD-TC-027613.step1.purchase.json, TD-TC-027613.step2.timeout-reversal.json<br>TC-027614 → TD-TC-027614.step1.purchase.json, TD-TC-027614.step2.timeout-reversal.json, TD-TC-027614.step3.timeout-reversal.json<br>TC-027615 → TD-TC-027615.step1.purchase.json, TD-TC-027615.step2.timeout-reversal.json<br>TC-027616 → TD-TC-027616.step1.purchase.json, TD-TC-027616.step2.timeout-reversal.json<br>TC-027617 → TD-TC-027617.step1.purchase.json, TD-TC-027617.step2.timeout-reversal.json<br>TC-027618 → TD-TC-027618.step1.purchase.json, TD-TC-027618.step2.timeout-reversal.json, TD-TC-027618.step3.timeout-reversal.json, TD-TC-027618.step4.timeout-reversal.json<br>TC-027637 → TD-TC-027637.step1.purchase.json, TD-TC-027637.step2.timeout-reversal.json<br>TC-027638 → TD-TC-027638.step1.purchase.json, TD-TC-027638.step2.timeout-reversal.json<br>TC-027642 → TD-TC-027642.step1.purchase.json, TD-TC-027642.step2.timeout-reversal.json<br>TC-027643 → TD-TC-027643.step1.purchase.json, TD-TC-027643.step2.timeout-reversal.json, TD-TC-027643.step3.timeout-reversal.json<br>TC-027644 → TD-TC-027644.step1.purchase.json, TD-TC-027644.step2.timeout-reversal.json<br>TC-027645 → TD-TC-027645.step1.purchase.json, TD-TC-027645.step2.timeout-reversal.json<br>TC-027646 → TD-TC-027646.step1.purchase.json, TD-TC-027646.step2.timeout-reversal.json<br>TC-027647 → TD-TC-027647.step1.purchase.json, TD-TC-027647.step2.timeout-reversal.json, TD-TC-027647.step3.timeout-reversal.json, TD-TC-027647.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0527' (May 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2705'; the file repeats '0527', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-027426.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0527 → 2705).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027427** (BR37_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027427.step1.purchase.json`, `TD-TC-027427.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027427.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569159863518235`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027427.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569159863518235`**<br>• **Card Discretionary Block Data** = **`0527`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0527' (May 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2705'; the file repeats '0527', which read as YYMM is month '27' - not a valid month. ⚠️<br>• **Actual** = `0527` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `2705` - the expiry as YYMM (the original's MMYY `0527` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0527 → 2705).<br><br>**Check by hand:** step 2, [TD-TC-027427.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027427.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-027609 → TD-TC-027609.step1.purchase.json, TD-TC-027609.step2.timeout-reversal.json<br>TC-027610 → TD-TC-027610.step1.purchase.json, TD-TC-027610.step2.timeout-reversal.json<br>TC-027614 → TD-TC-027614.step1.purchase.json, TD-TC-027614.step2.timeout-reversal.json, TD-TC-027614.step3.timeout-reversal.json<br>TC-027615 → TD-TC-027615.step1.purchase.json, TD-TC-027615.step2.timeout-reversal.json<br>TC-027623 → TD-TC-027623.json<br>TC-027676 → TD-TC-027676.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027609** (BR37_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027609.step1.purchase.json`, `TD-TC-027609.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027609.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533287503187088`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`276091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-027609.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533287503187088`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-027609.step1.purchase.json line 27](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027609.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-027427 → TD-TC-027427.step1.purchase.json, TD-TC-027427.step2.timeout-reversal.json<br>TC-027431 → TD-TC-027431.step1.purchase.json, TD-TC-027431.step2.timeout-reversal.json<br>TC-027432 → TD-TC-027432.step1.purchase.json, TD-TC-027432.step2.timeout-reversal.json, TD-TC-027432.step3.timeout-reversal.json<br>TC-027433 → TD-TC-027433.step1.purchase.json, TD-TC-027433.step2.timeout-reversal.json<br>TC-027434 → TD-TC-027434.step1.purchase.json, TD-TC-027434.step2.timeout-reversal.json<br>TC-027435 → TD-TC-027435.step1.purchase.json, TD-TC-027435.step2.timeout-reversal.json<br>TC-027436 → TD-TC-027436.step1.purchase.json, TD-TC-027436.step2.timeout-reversal.json, TD-TC-027436.step3.timeout-reversal.json, TD-TC-027436.step4.timeout-reversal.json<br>TC-027437 → TD-TC-027437.step1.purchase.json, TD-TC-027437.step2.totals.json<br>TC-027458 → TD-TC-027458.step1.purchase.json, TD-TC-027458.step2.timeout-reversal.json<br>TC-027459 → TD-TC-027459.step1.purchase.json, TD-TC-027459.step2.timeout-reversal.json<br>TC-027464 → TD-TC-027464.step1.purchase.json, TD-TC-027464.step2.timeout-reversal.json<br>TC-027465 → TD-TC-027465.step1.purchase.json, TD-TC-027465.step2.timeout-reversal.json, TD-TC-027465.step3.timeout-reversal.json<br>TC-027466 → TD-TC-027466.step1.purchase.json, TD-TC-027466.step2.timeout-reversal.json<br>TC-027467 → TD-TC-027467.step1.purchase.json, TD-TC-027467.step2.timeout-reversal.json<br>TC-027468 → TD-TC-027468.step1.purchase.json, TD-TC-027468.step2.timeout-reversal.json<br>TC-027469 → TD-TC-027469.step1.purchase.json, TD-TC-027469.step2.timeout-reversal.json, TD-TC-027469.step3.timeout-reversal.json, TD-TC-027469.step4.timeout-reversal.json<br>TC-027470 → TD-TC-027470.step1.purchase.json, TD-TC-027470.step2.totals.json<br>TC-027488 → TD-TC-027488.step1.purchase.json, TD-TC-027488.step2.timeout-reversal.json<br>TC-027489 → TD-TC-027489.step1.purchase.json, TD-TC-027489.step2.timeout-reversal.json<br>TC-027493 → TD-TC-027493.step1.purchase.json, TD-TC-027493.step2.timeout-reversal.json<br>TC-027494 → TD-TC-027494.step1.purchase.json, TD-TC-027494.step2.timeout-reversal.json, TD-TC-027494.step3.timeout-reversal.json<br>TC-027495 → TD-TC-027495.step1.purchase.json, TD-TC-027495.step2.timeout-reversal.json<br>TC-027496 → TD-TC-027496.step1.purchase.json, TD-TC-027496.step2.timeout-reversal.json<br>TC-027497 → TD-TC-027497.step1.purchase.json, TD-TC-027497.step2.timeout-reversal.json<br>TC-027498 → TD-TC-027498.step1.purchase.json, TD-TC-027498.step2.timeout-reversal.json, TD-TC-027498.step3.timeout-reversal.json, TD-TC-027498.step4.timeout-reversal.json<br>TC-027499 → TD-TC-027499.step1.purchase.json, TD-TC-027499.step2.totals.json<br>TC-027525 → TD-TC-027525.step1.purchase.json, TD-TC-027525.step2.timeout-reversal.json<br>TC-027526 → TD-TC-027526.step1.purchase.json, TD-TC-027526.step2.timeout-reversal.json<br>TC-027530 → TD-TC-027530.step1.purchase.json, TD-TC-027530.step2.timeout-reversal.json<br>TC-027531 → TD-TC-027531.step1.purchase.json, TD-TC-027531.step2.timeout-reversal.json, TD-TC-027531.step3.timeout-reversal.json<br>TC-027532 → TD-TC-027532.step1.purchase.json, TD-TC-027532.step2.timeout-reversal.json<br>TC-027533 → TD-TC-027533.step1.purchase.json, TD-TC-027533.step2.timeout-reversal.json<br>TC-027534 → TD-TC-027534.step1.purchase.json, TD-TC-027534.step2.timeout-reversal.json<br>TC-027535 → TD-TC-027535.step1.purchase.json, TD-TC-027535.step2.timeout-reversal.json, TD-TC-027535.step3.timeout-reversal.json, TD-TC-027535.step4.timeout-reversal.json<br>TC-027536 → TD-TC-027536.step1.purchase.json, TD-TC-027536.step2.totals.json<br>TC-027637 → TD-TC-027637.step1.purchase.json, TD-TC-027637.step2.timeout-reversal.json<br>TC-027638 → TD-TC-027638.step1.purchase.json, TD-TC-027638.step2.timeout-reversal.json<br>TC-027642 → TD-TC-027642.step1.purchase.json, TD-TC-027642.step2.timeout-reversal.json<br>TC-027643 → TD-TC-027643.step1.purchase.json, TD-TC-027643.step2.timeout-reversal.json, TD-TC-027643.step3.timeout-reversal.json<br>TC-027644 → TD-TC-027644.step1.purchase.json, TD-TC-027644.step2.timeout-reversal.json<br>TC-027645 → TD-TC-027645.step1.purchase.json, TD-TC-027645.step2.timeout-reversal.json<br>TC-027646 → TD-TC-027646.step1.purchase.json, TD-TC-027646.step2.timeout-reversal.json<br>TC-027647 → TD-TC-027647.step1.purchase.json, TD-TC-027647.step2.timeout-reversal.json, TD-TC-027647.step3.timeout-reversal.json, TD-TC-027647.step4.timeout-reversal.json<br>TC-027648 → TD-TC-027648.step1.purchase.json, TD-TC-027648.step2.totals.json<br>TC-027655 → TD-TC-027655.step1.return.json, TD-TC-027655.step2.totals.json<br>TC-027659 → TD-TC-027659.step1.return.json, TD-TC-027659.step2.totals.json<br>TC-027663 → TD-TC-027663.step1.return.json, TD-TC-027663.step2.totals.json<br>TC-027666 → TD-TC-027666.step1.return.json, TD-TC-027666.step2.totals.json<br>TC-027678 → TD-TC-027678.step1.return.json, TD-TC-027678.step2.totals.json<br>TC-027710 → TD-TC-027710.json<br>TC-027711 → TD-TC-027711.json<br>TC-027712 → TD-TC-027712.json<br>TC-027715 → TD-TC-027715.json<br>TC-027716 → TD-TC-027716.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-027426.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027427** (BR37_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027427.step1.purchase.json`, `TD-TC-027427.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027427.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569159863518235`**<br>• **Card Discretionary Block Data** = **`0527`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027427.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569159863518235`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0527' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0527` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-027427.step1.purchase.json line 15](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027427.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-027598 → TD-TC-027598.json<br>TC-027600 → TD-TC-027600.json<br>TC-027601 → TD-TC-027601.json<br>TC-027602 → TD-TC-027602.json<br>TC-027603 → TD-TC-027603.json<br>TC-027605 → TD-TC-027605.json<br>TC-027606 → TD-TC-027606.json<br>TC-027607 → TD-TC-027607.json<br>TC-027608 → TD-TC-027608.json<br>TC-027611 → TD-TC-027611.json<br>TC-027612 → TD-TC-027612.json<br>TC-027613 → TD-TC-027613.step1.purchase.json, TD-TC-027613.step2.timeout-reversal.json<br>TC-027616 → TD-TC-027616.step1.purchase.json, TD-TC-027616.step2.timeout-reversal.json<br>TC-027617 → TD-TC-027617.step1.purchase.json, TD-TC-027617.step2.timeout-reversal.json<br>TC-027618 → TD-TC-027618.step1.purchase.json, TD-TC-027618.step2.timeout-reversal.json, TD-TC-027618.step3.timeout-reversal.json, TD-TC-027618.step4.timeout-reversal.json<br>TC-027619 → TD-TC-027619.step1.purchase.json, TD-TC-027619.step2.totals.json<br>TC-027620 → TD-TC-027620.json<br>TC-027621 → TD-TC-027621.json<br>TC-027625 → TD-TC-027625.json<br>TC-027674 → TD-TC-027674.json<br>TC-027675 → TD-TC-027675.step1.return.json, TD-TC-027675.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567494996678321`**<br>• **Card Discretionary Block Data** = **`0427`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`275981`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-027598.json line 58](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027598.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-027509 → TD-TC-027509.json<br>TC-027511 → TD-TC-027511.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027509** (BR37_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-027509.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560944490769817`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`275091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-027509.json line 23](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-027509.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-027431 → TD-TC-027431.step1.purchase.json, TD-TC-027431.step2.timeout-reversal.json<br>TC-027432 → TD-TC-027432.step1.purchase.json, TD-TC-027432.step2.timeout-reversal.json, TD-TC-027432.step3.timeout-reversal.json<br>TC-027434 → TD-TC-027434.step1.purchase.json, TD-TC-027434.step2.timeout-reversal.json<br>TC-027435 → TD-TC-027435.step1.purchase.json, TD-TC-027435.step2.timeout-reversal.json<br>TC-027436 → TD-TC-027436.step1.purchase.json, TD-TC-027436.step2.timeout-reversal.json, TD-TC-027436.step3.timeout-reversal.json, TD-TC-027436.step4.timeout-reversal.json<br>TC-027464 → TD-TC-027464.step1.purchase.json, TD-TC-027464.step2.timeout-reversal.json<br>TC-027465 → TD-TC-027465.step1.purchase.json, TD-TC-027465.step2.timeout-reversal.json, TD-TC-027465.step3.timeout-reversal.json<br>TC-027467 → TD-TC-027467.step1.purchase.json, TD-TC-027467.step2.timeout-reversal.json<br>TC-027468 → TD-TC-027468.step1.purchase.json, TD-TC-027468.step2.timeout-reversal.json<br>TC-027469 → TD-TC-027469.step1.purchase.json, TD-TC-027469.step2.timeout-reversal.json, TD-TC-027469.step3.timeout-reversal.json, TD-TC-027469.step4.timeout-reversal.json<br>TC-027493 → TD-TC-027493.step1.purchase.json, TD-TC-027493.step2.timeout-reversal.json<br>TC-027494 → TD-TC-027494.step1.purchase.json, TD-TC-027494.step2.timeout-reversal.json, TD-TC-027494.step3.timeout-reversal.json<br>TC-027496 → TD-TC-027496.step1.purchase.json, TD-TC-027496.step2.timeout-reversal.json<br>TC-027497 → TD-TC-027497.step1.purchase.json, TD-TC-027497.step2.timeout-reversal.json<br>TC-027498 → TD-TC-027498.step1.purchase.json, TD-TC-027498.step2.timeout-reversal.json, TD-TC-027498.step3.timeout-reversal.json, TD-TC-027498.step4.timeout-reversal.json<br>TC-027511 → TD-TC-027511.json<br>TC-027513 → TD-TC-027513.json<br>TC-027530 → TD-TC-027530.step1.purchase.json, TD-TC-027530.step2.timeout-reversal.json<br>TC-027531 → TD-TC-027531.step1.purchase.json, TD-TC-027531.step2.timeout-reversal.json, TD-TC-027531.step3.timeout-reversal.json<br>TC-027533 → TD-TC-027533.step1.purchase.json, TD-TC-027533.step2.timeout-reversal.json<br>TC-027534 → TD-TC-027534.step1.purchase.json, TD-TC-027534.step2.timeout-reversal.json<br>TC-027535 → TD-TC-027535.step1.purchase.json, TD-TC-027535.step2.timeout-reversal.json, TD-TC-027535.step3.timeout-reversal.json, TD-TC-027535.step4.timeout-reversal.json<br>TC-027558 → TD-TC-027558.step1.purchase.json, TD-TC-027558.step2.timeout-reversal.json<br>TC-027559 → TD-TC-027559.step1.purchase.json, TD-TC-027559.step2.timeout-reversal.json, TD-TC-027559.step3.timeout-reversal.json<br>TC-027561 → TD-TC-027561.step1.purchase.json, TD-TC-027561.step2.timeout-reversal.json<br>TC-027562 → TD-TC-027562.step1.purchase.json, TD-TC-027562.step2.timeout-reversal.json<br>TC-027563 → TD-TC-027563.step1.purchase.json, TD-TC-027563.step2.timeout-reversal.json, TD-TC-027563.step3.timeout-reversal.json, TD-TC-027563.step4.timeout-reversal.json<br>TC-027586 → TD-TC-027586.step1.purchase.json, TD-TC-027586.step2.timeout-reversal.json<br>TC-027587 → TD-TC-027587.step1.purchase.json, TD-TC-027587.step2.timeout-reversal.json, TD-TC-027587.step3.timeout-reversal.json<br>TC-027589 → TD-TC-027589.step1.purchase.json, TD-TC-027589.step2.timeout-reversal.json<br>TC-027590 → TD-TC-027590.step1.purchase.json, TD-TC-027590.step2.timeout-reversal.json<br>TC-027591 → TD-TC-027591.step1.purchase.json, TD-TC-027591.step2.timeout-reversal.json, TD-TC-027591.step3.timeout-reversal.json, TD-TC-027591.step4.timeout-reversal.json<br>TC-027613 → TD-TC-027613.step1.purchase.json, TD-TC-027613.step2.timeout-reversal.json<br>TC-027614 → TD-TC-027614.step1.purchase.json, TD-TC-027614.step2.timeout-reversal.json, TD-TC-027614.step3.timeout-reversal.json<br>TC-027616 → TD-TC-027616.step1.purchase.json, TD-TC-027616.step2.timeout-reversal.json<br>TC-027617 → TD-TC-027617.step1.purchase.json, TD-TC-027617.step2.timeout-reversal.json<br>TC-027618 → TD-TC-027618.step1.purchase.json, TD-TC-027618.step2.timeout-reversal.json, TD-TC-027618.step3.timeout-reversal.json, TD-TC-027618.step4.timeout-reversal.json<br>TC-027642 → TD-TC-027642.step1.purchase.json, TD-TC-027642.step2.timeout-reversal.json<br>TC-027643 → TD-TC-027643.step1.purchase.json, TD-TC-027643.step2.timeout-reversal.json, TD-TC-027643.step3.timeout-reversal.json<br>TC-027645 → TD-TC-027645.step1.purchase.json, TD-TC-027645.step2.timeout-reversal.json<br>TC-027646 → TD-TC-027646.step1.purchase.json, TD-TC-027646.step2.timeout-reversal.json<br>TC-027647 → TD-TC-027647.step1.purchase.json, TD-TC-027647.step2.timeout-reversal.json, TD-TC-027647.step3.timeout-reversal.json, TD-TC-027647.step4.timeout-reversal.json<br>TC-027654 → TD-TC-027654.json<br>TC-027655 → TD-TC-027655.step1.return.json, TD-TC-027655.step2.totals.json<br>TC-027656 → TD-TC-027656.json<br>TC-027658 → TD-TC-027658.json<br>TC-027659 → TD-TC-027659.step1.return.json, TD-TC-027659.step2.totals.json<br>TC-027660 → TD-TC-027660.json<br>TC-027662 → TD-TC-027662.json<br>TC-027663 → TD-TC-027663.step1.return.json, TD-TC-027663.step2.totals.json<br>TC-027665 → TD-TC-027665.json<br>TC-027666 → TD-TC-027666.step1.return.json, TD-TC-027666.step2.totals.json<br>TC-027668 → TD-TC-027668.json<br>TC-027669 → TD-TC-027669.step1.return.json, TD-TC-027669.step2.totals.json<br>TC-027671 → TD-TC-027671.json<br>TC-027672 → TD-TC-027672.step1.return.json, TD-TC-027672.step2.totals.json<br>TC-027674 → TD-TC-027674.json<br>TC-027675 → TD-TC-027675.step1.return.json, TD-TC-027675.step2.totals.json<br>TC-027677 → TD-TC-027677.json<br>TC-027678 → TD-TC-027678.step1.return.json, TD-TC-027678.step2.totals.json<br>TC-027696 → TD-TC-027696.json<br>TC-027697 → TD-TC-027697.json<br>TC-027698 → TD-TC-027698.json<br>TC-027699 → TD-TC-027699.json<br>TC-027700 → TD-TC-027700.json<br>TC-027701 → TD-TC-027701.json<br>TC-027702 → TD-TC-027702.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-027509.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027431** (BR37_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-027431.step1.purchase.json`, `TD-TC-027431.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-027431.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560966705351123`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274311`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-027431.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560966705351123`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274311`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-027415 → TD-TC-027415.json<br>TC-027421 → TD-TC-027421.json<br>TC-027422 → TD-TC-027422.json<br>TC-027428 → TD-TC-027428.json<br>TC-027447 → TD-TC-027447.json<br>TC-027453 → TD-TC-027453.json<br>TC-027454 → TD-TC-027454.json<br>TC-027460 → TD-TC-027460.json<br>TC-027477 → TD-TC-027477.json<br>TC-027484 → TD-TC-027484.json<br>TC-027490 → TD-TC-027490.json<br>TC-027514 → TD-TC-027514.json<br>TC-027521 → TD-TC-027521.json<br>TC-027527 → TD-TC-027527.json<br>TC-027542 → TD-TC-027542.json<br>TC-027549 → TD-TC-027549.json<br>TC-027555 → TD-TC-027555.json<br>TC-027570 → TD-TC-027570.json<br>TC-027577 → TD-TC-027577.json<br>TC-027583 → TD-TC-027583.json<br>TC-027598 → TD-TC-027598.json<br>TC-027605 → TD-TC-027605.json<br>TC-027611 → TD-TC-027611.json<br>TC-027626 → TD-TC-027626.json<br>TC-027633 → TD-TC-027633.json<br>TC-027639 → TD-TC-027639.json<br>TC-027710 → TD-TC-027710.json<br>TC-027711 → TD-TC-027711.json<br>TC-027712 → TD-TC-027712.json<br>TC-027715 → TD-TC-027715.json<br>TC-027716 → TD-TC-027716.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027415** (BR37_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-027415.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562153598635205`**<br>• **Card Discretionary Block Data** = **`28102016081796738912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`274151`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-027719 → TD-TC-027719.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027719** (BR37_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-027719.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532446788865716`**<br>• **Card Discretionary Block Data** = **`28122014981143085712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`277191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-027414`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 → Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME.<br><br>**Action:** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `de1852e9`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027414** (BR37_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027414.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 product code 400 (General merchandise, non-fuel), unit U; no Table 078 sent` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-027415`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 → Table 078 sub-table 14.**<br><br>Same as TC-027414: Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME.<br><br>**Action:** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `83b9339c`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027415** (BR37_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-027415.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027414: Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-027416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 → Table 078 sub-table 14.**<br><br>Same as TC-027414: Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME.<br><br>**Action:** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `47620b1d`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027416** (BR37_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027414: Worklist main A1 (30-11): opened the test data; Segment 102 sends non-fuel product 400 without Table 078, but the rule does not say Table 078 is mandatory for this A Toda Hora PINless card (it names MasterCard Enhanced Fleet EMV) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Element 243 carried in Table 078 sub-table 14 for non-fuel products (scope stated as especially MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `53f672c7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `924bde94`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `690610fc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A8 (30-11): opened the COF purchase test data; ADDINFO-RULE-046 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `dd868900`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `5eee5eb5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `a880e090`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A9 (30-11): opened the COF purchase test data; ADDINFO-RULE-051 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `8643c520`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `7c9fdfe8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `50489a62`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A10 (30-11): opened the COF purchase test data; ADDINFO-RULE-058 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `9c94462a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `6c30cfa5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `67154aab`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A11 (30-11): opened the COF purchase test data; ADDINFO-RULE-060 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `507168ce`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `a5310cd7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `5f577a6f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A12 (30-11): opened the COF purchase test data; ADDINFO-RULE-061 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `b14d1e79`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `cccd5600`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `f0f9c4fd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A13 (30-11): opened the COF purchase test data; ADDINFO-RULE-062 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `4861552a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**Main**<br>`TC-027600`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `c6cbecec`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027600** (BR37_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-027600.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**Main**<br>`TC-027601`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K) / request Table 049.**<br><br>Same as TC-027598: Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME.<br><br>**Action:** response tables per the rule<br><br>**Recorded review:** `22796c09`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027601** (BR37_TS7_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-027601.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K) / request Table 049`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-027598: Worklist main A14 (30-11): opened the COF purchase test data; ADDINFO-RULE-063 is about data RETURNED in the response, which a request cannot certify (the requests send Table 049 sub-table 02 only) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** response tables per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**Main**<br>`TC-027426`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): opened TC-027426; the validator treats step 1 as a keyed card, but step 1 is an EMV contact chip read (Table 005 = 051) with only '0230' as card data and step 2 is a Time-out Reversal, so the keyed-follow-on premise does not clearly hold - NEEDS_SME.<br><br>**Action:** 3002 (validator)<br><br>**Recorded review:** `32e76444`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027426** (BR37_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027426.step1.purchase.json`, `TD-TC-027426.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 2 time-out reversal)`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-027426; the validator treats step 1 as a keyed card, but step 1 is an EMV contact chip read (Table 005 = 051) with only '0230' as card data and step 2 is a Time-out Reversal, so the keyed-follow-on premise does not clearly hold - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** 3002 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**Main**<br>`TC-027426`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TC-027426; step 1 is a chip read (Table 005 = 051) carrying only an expiry '0230' - precedent G-14 'D-13 expiry-only card data on chip/stripe tests: NEEDS_SME'.<br><br>**Action:** Track 2 data after '=' from the client's test card<br><br>**Recorded review:** `59d8bb22`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027426** (BR37_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-027426.step1.purchase.json`, `TD-TC-027426.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 1)`<br><br>**Step 2: What the test data sends / setup.** `0230` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-027426; step 1 is a chip read (Table 005 = 051) carrying only an expiry '0230' - precedent G-14 'D-13 expiry-only card data on chip/stripe tests: NEEDS_SME'. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' from the client's test card

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**Main**<br>`TC-027509`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-027509; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `c22b3a58`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027509** (BR37_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-027509.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-027509; the test accepts several response codes without a stated host setup - per precedent (G-14) this is a point for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**Main**<br>`TC-027598`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-027598 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME.<br><br>**Action:** expiry format for stored credentials (entry mode 10) - not stated<br><br>**Recorded review:** `fc970ced`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027598** (BR37_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-027598.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0427` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-027598 (Table 005 = 101, COF); the Element 12 rules give MMYY for keyed cards only and no rule states the expiry format for entry mode 10 on this card - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials (entry mode 10) - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**Main**<br>`TC-027655`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TC-027655 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME.<br><br>**Action:** negative net amount representation - not stated<br><br>**Recorded review:** `7c686100`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027655** (BR37_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-027655.step1.return.json`, `TD-TC-027655.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-027655 (Merchandise Return then totals); the return makes the bucket amount negative and ATL105 states no sign representation (the sidecar says so too) - NEEDS_SME. ⚠️<br><br>**Step 4: Action.** negative net amount representation - not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-027459 → TD-TC-027459.step1.purchase.json, TD-TC-027459.step2.timeout-reversal.json<br>TC-027489 → TD-TC-027489.step1.purchase.json, TD-TC-027489.step2.timeout-reversal.json<br>TC-027526 → TD-TC-027526.step1.purchase.json, TD-TC-027526.step2.timeout-reversal.json<br>TC-027554 → TD-TC-027554.step1.purchase.json, TD-TC-027554.step2.timeout-reversal.json<br>TC-027582 → TD-TC-027582.step1.purchase.json, TD-TC-027582.step2.timeout-reversal.json<br>TC-027610 → TD-TC-027610.step1.purchase.json, TD-TC-027610.step2.timeout-reversal.json<br>TC-027638 → TD-TC-027638.step1.purchase.json, TD-TC-027638.step2.timeout-reversal.json<br>TC-027718 → TD-TC-027718.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027459** (BR37_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027459.step1.purchase.json`, `TD-TC-027459.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-027459.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Main**<br>`TC-027510`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-027510 and ATL105 2026-3 PDF p.104; Section 10.3.2 lists the transactions supported for PINless POS Debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `7920f361`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027510** (BR37_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-027510.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-027510 and ATL105 2026-3 PDF p.104; Section 10.3.2 lists the transactions supported for PINless POS Debit card processing and Mail/Phone Reversal is not among them - the validator cited the credit list (10.1.2), so the negative premise is grounded and the finding is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Main**<br>`TC-027427`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TC-027427; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br><br>**Conclusion:** a terminal set up at BUYPASS<br><br>**Recorded review:** `023a6554`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/a_toda_hora_banco_popular_pinless_debit/A_Toda_Hora_Banco_Popular_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-027427** (BR37_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-027427.step1.purchase.json`, `TD-TC-027427.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-027427; step 2 sends generated Terminal Identifier JX41894821002 for the 'different terminal' test - per the recorded part D decision (ba_dev_filter C-07) this is an environment value assigned by BUYPASS for execution, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a terminal set up at BUYPASS

</td>
</tr>
</tbody>
</table>
