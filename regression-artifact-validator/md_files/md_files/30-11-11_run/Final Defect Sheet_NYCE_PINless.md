# Run Set 30-11-2026: Defect Sheet (NYCE PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/nyce_pinless_debit/test_cases/test_cases.jsonl>) (280 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data>) (384 files)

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

**Main:** `atl105-full-generated-dd57f4c244`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `nyce_pinless_debit:main:20261130-222519-cccb10` (status `finalized`)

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

**Main:** [NYCE_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md>) · easy-read: [NYCE_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md>)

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

11-27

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

28-29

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (16 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

28-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `nyce_pinless_debit@20261130-222519-cccb10`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**63 TCs** (Main)<br>TC-023474 → TD-TC-023474.step1.purchase.json, TD-TC-023474.step2.timeout-reversal.json<br>TC-023478 → TD-TC-023478.step1.purchase.json, TD-TC-023478.step2.timeout-reversal.json<br>TC-023479 → TD-TC-023479.step1.purchase.json, TD-TC-023479.step2.timeout-reversal.json, TD-TC-023479.step3.timeout-reversal.json<br>TC-023480 → TD-TC-023480.step1.purchase.json, TD-TC-023480.step2.timeout-reversal.json<br>TC-023481 → TD-TC-023481.step1.purchase.json, TD-TC-023481.step2.timeout-reversal.json<br>TC-023482 → TD-TC-023482.step1.purchase.json, TD-TC-023482.step2.timeout-reversal.json<br>TC-023483 → TD-TC-023483.step1.purchase.json, TD-TC-023483.step2.timeout-reversal.json, TD-TC-023483.step3.timeout-reversal.json, TD-TC-023483.step4.timeout-reversal.json<br>TC-023505 → TD-TC-023505.step1.purchase.json, TD-TC-023505.step2.timeout-reversal.json<br>TC-023506 → TD-TC-023506.step1.purchase.json, TD-TC-023506.step2.timeout-reversal.json<br>TC-023511 → TD-TC-023511.step1.purchase.json, TD-TC-023511.step2.timeout-reversal.json<br>TC-023512 → TD-TC-023512.step1.purchase.json, TD-TC-023512.step2.timeout-reversal.json, TD-TC-023512.step3.timeout-reversal.json<br>TC-023513 → TD-TC-023513.step1.purchase.json, TD-TC-023513.step2.timeout-reversal.json<br>TC-023514 → TD-TC-023514.step1.purchase.json, TD-TC-023514.step2.timeout-reversal.json<br>TC-023515 → TD-TC-023515.step1.purchase.json, TD-TC-023515.step2.timeout-reversal.json<br>TC-023516 → TD-TC-023516.step1.purchase.json, TD-TC-023516.step2.timeout-reversal.json, TD-TC-023516.step3.timeout-reversal.json, TD-TC-023516.step4.timeout-reversal.json<br>TC-023535 → TD-TC-023535.step1.purchase.json, TD-TC-023535.step2.timeout-reversal.json<br>TC-023536 → TD-TC-023536.step1.purchase.json, TD-TC-023536.step2.timeout-reversal.json<br>TC-023540 → TD-TC-023540.step1.purchase.json, TD-TC-023540.step2.timeout-reversal.json<br>TC-023541 → TD-TC-023541.step1.purchase.json, TD-TC-023541.step2.timeout-reversal.json, TD-TC-023541.step3.timeout-reversal.json<br>TC-023542 → TD-TC-023542.step1.purchase.json, TD-TC-023542.step2.timeout-reversal.json<br>TC-023543 → TD-TC-023543.step1.purchase.json, TD-TC-023543.step2.timeout-reversal.json<br>TC-023544 → TD-TC-023544.step1.purchase.json, TD-TC-023544.step2.timeout-reversal.json<br>TC-023545 → TD-TC-023545.step1.purchase.json, TD-TC-023545.step2.timeout-reversal.json, TD-TC-023545.step3.timeout-reversal.json, TD-TC-023545.step4.timeout-reversal.json<br>TC-023572 → TD-TC-023572.step1.purchase.json, TD-TC-023572.step2.timeout-reversal.json<br>TC-023573 → TD-TC-023573.step1.purchase.json, TD-TC-023573.step2.timeout-reversal.json<br>TC-023577 → TD-TC-023577.step1.purchase.json, TD-TC-023577.step2.timeout-reversal.json<br>TC-023578 → TD-TC-023578.step1.purchase.json, TD-TC-023578.step2.timeout-reversal.json, TD-TC-023578.step3.timeout-reversal.json<br>TC-023579 → TD-TC-023579.step1.purchase.json, TD-TC-023579.step2.timeout-reversal.json<br>TC-023580 → TD-TC-023580.step1.purchase.json, TD-TC-023580.step2.timeout-reversal.json<br>TC-023581 → TD-TC-023581.step1.purchase.json, TD-TC-023581.step2.timeout-reversal.json<br>TC-023582 → TD-TC-023582.step1.purchase.json, TD-TC-023582.step2.timeout-reversal.json, TD-TC-023582.step3.timeout-reversal.json, TD-TC-023582.step4.timeout-reversal.json<br>TC-023600 → TD-TC-023600.step1.purchase.json, TD-TC-023600.step2.timeout-reversal.json<br>TC-023601 → TD-TC-023601.step1.purchase.json, TD-TC-023601.step2.timeout-reversal.json<br>TC-023605 → TD-TC-023605.step1.purchase.json, TD-TC-023605.step2.timeout-reversal.json<br>TC-023606 → TD-TC-023606.step1.purchase.json, TD-TC-023606.step2.timeout-reversal.json, TD-TC-023606.step3.timeout-reversal.json<br>TC-023607 → TD-TC-023607.step1.purchase.json, TD-TC-023607.step2.timeout-reversal.json<br>TC-023608 → TD-TC-023608.step1.purchase.json, TD-TC-023608.step2.timeout-reversal.json<br>TC-023609 → TD-TC-023609.step1.purchase.json, TD-TC-023609.step2.timeout-reversal.json<br>TC-023610 → TD-TC-023610.step1.purchase.json, TD-TC-023610.step2.timeout-reversal.json, TD-TC-023610.step3.timeout-reversal.json, TD-TC-023610.step4.timeout-reversal.json<br>TC-023628 → TD-TC-023628.step1.purchase.json, TD-TC-023628.step2.timeout-reversal.json<br>TC-023629 → TD-TC-023629.step1.purchase.json, TD-TC-023629.step2.timeout-reversal.json<br>TC-023633 → TD-TC-023633.step1.purchase.json, TD-TC-023633.step2.timeout-reversal.json<br>TC-023634 → TD-TC-023634.step1.purchase.json, TD-TC-023634.step2.timeout-reversal.json, TD-TC-023634.step3.timeout-reversal.json<br>TC-023635 → TD-TC-023635.step1.purchase.json, TD-TC-023635.step2.timeout-reversal.json<br>TC-023636 → TD-TC-023636.step1.purchase.json, TD-TC-023636.step2.timeout-reversal.json<br>TC-023637 → TD-TC-023637.step1.purchase.json, TD-TC-023637.step2.timeout-reversal.json<br>TC-023638 → TD-TC-023638.step1.purchase.json, TD-TC-023638.step2.timeout-reversal.json, TD-TC-023638.step3.timeout-reversal.json, TD-TC-023638.step4.timeout-reversal.json<br>TC-023656 → TD-TC-023656.step1.purchase.json, TD-TC-023656.step2.timeout-reversal.json<br>TC-023657 → TD-TC-023657.step1.purchase.json, TD-TC-023657.step2.timeout-reversal.json<br>TC-023660 → TD-TC-023660.step1.purchase.json, TD-TC-023660.step2.timeout-reversal.json<br>TC-023661 → TD-TC-023661.step1.purchase.json, TD-TC-023661.step2.timeout-reversal.json, TD-TC-023661.step3.timeout-reversal.json<br>TC-023662 → TD-TC-023662.step1.purchase.json, TD-TC-023662.step2.timeout-reversal.json<br>TC-023663 → TD-TC-023663.step1.purchase.json, TD-TC-023663.step2.timeout-reversal.json<br>TC-023664 → TD-TC-023664.step1.purchase.json, TD-TC-023664.step2.timeout-reversal.json<br>TC-023665 → TD-TC-023665.step1.purchase.json, TD-TC-023665.step2.timeout-reversal.json, TD-TC-023665.step3.timeout-reversal.json, TD-TC-023665.step4.timeout-reversal.json<br>TC-023685 → TD-TC-023685.step1.purchase.json, TD-TC-023685.step2.timeout-reversal.json<br>TC-023686 → TD-TC-023686.step1.purchase.json, TD-TC-023686.step2.timeout-reversal.json<br>TC-023690 → TD-TC-023690.step1.purchase.json, TD-TC-023690.step2.timeout-reversal.json<br>TC-023691 → TD-TC-023691.step1.purchase.json, TD-TC-023691.step2.timeout-reversal.json, TD-TC-023691.step3.timeout-reversal.json<br>TC-023692 → TD-TC-023692.step1.purchase.json, TD-TC-023692.step2.timeout-reversal.json<br>TC-023693 → TD-TC-023693.step1.purchase.json, TD-TC-023693.step2.timeout-reversal.json<br>TC-023694 → TD-TC-023694.step1.purchase.json, TD-TC-023694.step2.timeout-reversal.json<br>TC-023695 → TD-TC-023695.step1.purchase.json, TD-TC-023695.step2.timeout-reversal.json, TD-TC-023695.step3.timeout-reversal.json, TD-TC-023695.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1132' (November 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3211'; the file repeats '1132', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023473.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1132 → 3211).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023474** (BR27_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023474.step1.purchase.json`, `TD-TC-023474.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023474.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533488292785823`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023474.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533488292785823`**<br>• **Card Discretionary Block Data** = **`1132`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '1132' (November 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3211'; the file repeats '1132', which read as YYMM is month '32' - not a valid month. ⚠️<br>• **Actual** = `1132` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1132 → 3211).<br><br>**Check by hand:** step 2, [TD-TC-023474.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023474.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-023522 → TD-TC-023522.json<br>TC-023550 → TD-TC-023550.json<br>TC-023555 → TD-TC-023555.json<br>TC-023557 → TD-TC-023557.json<br>TC-023559 → TD-TC-023559.json<br>TC-023587 → TD-TC-023587.json<br>TC-023615 → TD-TC-023615.json<br>TC-023643 → TD-TC-023643.json<br>TC-023670 → TD-TC-023670.json<br>TC-023700 → TD-TC-023700.json<br>TC-023705 → TD-TC-023705.json<br>TC-023709 → TD-TC-023709.json<br>TC-023712 → TD-TC-023712.json<br>TC-023715 → TD-TC-023715.json<br>TC-023718 → TD-TC-023718.json<br>TC-023721 → TD-TC-023721.json<br>TC-023724 → TD-TC-023724.json<br>TC-023727 → TD-TC-023727.json<br>TC-023767 → TD-TC-023767.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023491.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023522** (BR27_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-023522.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5181538089517709`**<br>• **Card Discretionary Block Data** = **`320220146234787`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`235221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-023522.json line 10](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023522.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-023656 → TD-TC-023656.step1.purchase.json, TD-TC-023656.step2.timeout-reversal.json<br>TC-023657 → TD-TC-023657.step1.purchase.json, TD-TC-023657.step2.timeout-reversal.json<br>TC-023661 → TD-TC-023661.step1.purchase.json, TD-TC-023661.step2.timeout-reversal.json, TD-TC-023661.step3.timeout-reversal.json<br>TC-023662 → TD-TC-023662.step1.purchase.json, TD-TC-023662.step2.timeout-reversal.json<br>TC-023670 → TD-TC-023670.json<br>TC-023724 → TD-TC-023724.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023656** (BR27_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023656.step1.purchase.json`, `TD-TC-023656.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023656.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5565030764994714`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`236561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-023656.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5565030764994714`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-023656.step1.purchase.json line 27](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023656.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-023474 → TD-TC-023474.step1.purchase.json, TD-TC-023474.step2.timeout-reversal.json<br>TC-023478 → TD-TC-023478.step1.purchase.json, TD-TC-023478.step2.timeout-reversal.json<br>TC-023479 → TD-TC-023479.step1.purchase.json, TD-TC-023479.step2.timeout-reversal.json, TD-TC-023479.step3.timeout-reversal.json<br>TC-023480 → TD-TC-023480.step1.purchase.json, TD-TC-023480.step2.timeout-reversal.json<br>TC-023481 → TD-TC-023481.step1.purchase.json, TD-TC-023481.step2.timeout-reversal.json<br>TC-023482 → TD-TC-023482.step1.purchase.json, TD-TC-023482.step2.timeout-reversal.json<br>TC-023483 → TD-TC-023483.step1.purchase.json, TD-TC-023483.step2.timeout-reversal.json, TD-TC-023483.step3.timeout-reversal.json, TD-TC-023483.step4.timeout-reversal.json<br>TC-023484 → TD-TC-023484.step1.purchase.json, TD-TC-023484.step2.totals.json<br>TC-023505 → TD-TC-023505.step1.purchase.json, TD-TC-023505.step2.timeout-reversal.json<br>TC-023506 → TD-TC-023506.step1.purchase.json, TD-TC-023506.step2.timeout-reversal.json<br>TC-023511 → TD-TC-023511.step1.purchase.json, TD-TC-023511.step2.timeout-reversal.json<br>TC-023512 → TD-TC-023512.step1.purchase.json, TD-TC-023512.step2.timeout-reversal.json, TD-TC-023512.step3.timeout-reversal.json<br>TC-023513 → TD-TC-023513.step1.purchase.json, TD-TC-023513.step2.timeout-reversal.json<br>TC-023514 → TD-TC-023514.step1.purchase.json, TD-TC-023514.step2.timeout-reversal.json<br>TC-023515 → TD-TC-023515.step1.purchase.json, TD-TC-023515.step2.timeout-reversal.json<br>TC-023516 → TD-TC-023516.step1.purchase.json, TD-TC-023516.step2.timeout-reversal.json, TD-TC-023516.step3.timeout-reversal.json, TD-TC-023516.step4.timeout-reversal.json<br>TC-023517 → TD-TC-023517.step1.purchase.json, TD-TC-023517.step2.totals.json<br>TC-023535 → TD-TC-023535.step1.purchase.json, TD-TC-023535.step2.timeout-reversal.json<br>TC-023536 → TD-TC-023536.step1.purchase.json, TD-TC-023536.step2.timeout-reversal.json<br>TC-023540 → TD-TC-023540.step1.purchase.json, TD-TC-023540.step2.timeout-reversal.json<br>TC-023541 → TD-TC-023541.step1.purchase.json, TD-TC-023541.step2.timeout-reversal.json, TD-TC-023541.step3.timeout-reversal.json<br>TC-023542 → TD-TC-023542.step1.purchase.json, TD-TC-023542.step2.timeout-reversal.json<br>TC-023543 → TD-TC-023543.step1.purchase.json, TD-TC-023543.step2.timeout-reversal.json<br>TC-023544 → TD-TC-023544.step1.purchase.json, TD-TC-023544.step2.timeout-reversal.json<br>TC-023545 → TD-TC-023545.step1.purchase.json, TD-TC-023545.step2.timeout-reversal.json, TD-TC-023545.step3.timeout-reversal.json, TD-TC-023545.step4.timeout-reversal.json<br>TC-023546 → TD-TC-023546.step1.purchase.json, TD-TC-023546.step2.totals.json<br>TC-023572 → TD-TC-023572.step1.purchase.json, TD-TC-023572.step2.timeout-reversal.json<br>TC-023573 → TD-TC-023573.step1.purchase.json, TD-TC-023573.step2.timeout-reversal.json<br>TC-023577 → TD-TC-023577.step1.purchase.json, TD-TC-023577.step2.timeout-reversal.json<br>TC-023578 → TD-TC-023578.step1.purchase.json, TD-TC-023578.step2.timeout-reversal.json, TD-TC-023578.step3.timeout-reversal.json<br>TC-023579 → TD-TC-023579.step1.purchase.json, TD-TC-023579.step2.timeout-reversal.json<br>TC-023580 → TD-TC-023580.step1.purchase.json, TD-TC-023580.step2.timeout-reversal.json<br>TC-023581 → TD-TC-023581.step1.purchase.json, TD-TC-023581.step2.timeout-reversal.json<br>TC-023582 → TD-TC-023582.step1.purchase.json, TD-TC-023582.step2.timeout-reversal.json, TD-TC-023582.step3.timeout-reversal.json, TD-TC-023582.step4.timeout-reversal.json<br>TC-023583 → TD-TC-023583.step1.purchase.json, TD-TC-023583.step2.totals.json<br>TC-023685 → TD-TC-023685.step1.purchase.json, TD-TC-023685.step2.timeout-reversal.json<br>TC-023686 → TD-TC-023686.step1.purchase.json, TD-TC-023686.step2.timeout-reversal.json<br>TC-023690 → TD-TC-023690.step1.purchase.json, TD-TC-023690.step2.timeout-reversal.json<br>TC-023691 → TD-TC-023691.step1.purchase.json, TD-TC-023691.step2.timeout-reversal.json, TD-TC-023691.step3.timeout-reversal.json<br>TC-023692 → TD-TC-023692.step1.purchase.json, TD-TC-023692.step2.timeout-reversal.json<br>TC-023693 → TD-TC-023693.step1.purchase.json, TD-TC-023693.step2.timeout-reversal.json<br>TC-023694 → TD-TC-023694.step1.purchase.json, TD-TC-023694.step2.timeout-reversal.json<br>TC-023695 → TD-TC-023695.step1.purchase.json, TD-TC-023695.step2.timeout-reversal.json, TD-TC-023695.step3.timeout-reversal.json, TD-TC-023695.step4.timeout-reversal.json<br>TC-023696 → TD-TC-023696.step1.purchase.json, TD-TC-023696.step2.totals.json<br>TC-023703 → TD-TC-023703.step1.return.json, TD-TC-023703.step2.totals.json<br>TC-023707 → TD-TC-023707.step1.return.json, TD-TC-023707.step2.totals.json<br>TC-023711 → TD-TC-023711.step1.return.json, TD-TC-023711.step2.totals.json<br>TC-023714 → TD-TC-023714.step1.return.json, TD-TC-023714.step2.totals.json<br>TC-023726 → TD-TC-023726.step1.return.json, TD-TC-023726.step2.totals.json<br>TC-023758 → TD-TC-023758.json<br>TC-023759 → TD-TC-023759.json<br>TC-023760 → TD-TC-023760.json<br>TC-023763 → TD-TC-023763.json<br>TC-023764 → TD-TC-023764.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1132' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023473.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023474** (BR27_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023474.step1.purchase.json`, `TD-TC-023474.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023474.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533488292785823`**<br>• **Card Discretionary Block Data** = **`1132`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023474.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533488292785823`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1132' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1132` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-023474.step1.purchase.json line 15](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023474.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-023462 → TD-TC-023462.json<br>TC-023463 → TD-TC-023463.json<br>TC-023464 → TD-TC-023464.json<br>TC-023465 → TD-TC-023465.json<br>TC-023466 → TD-TC-023466.json<br>TC-023467 → TD-TC-023467.json<br>TC-023468 → TD-TC-023468.json<br>TC-023469 → TD-TC-023469.json<br>TC-023470 → TD-TC-023470.json<br>TC-023471 → TD-TC-023471.json<br>TC-023472 → TD-TC-023472.json<br>TC-023475 → TD-TC-023475.json<br>TC-023476 → TD-TC-023476.json<br>TC-023477 → TD-TC-023477.json<br>TC-023485 → TD-TC-023485.json<br>TC-023486 → TD-TC-023486.json<br>TC-023487 → TD-TC-023487.json<br>TC-023488 → TD-TC-023488.json<br>TC-023489 → TD-TC-023489.json<br>TC-023490 → TD-TC-023490.json<br>TC-023492 → TD-TC-023492.json<br>TC-023493 → TD-TC-023493.json<br>TC-023494 → TD-TC-023494.json<br>TC-023495 → TD-TC-023495.json<br>TC-023496 → TD-TC-023496.json<br>TC-023497 → TD-TC-023497.json<br>TC-023498 → TD-TC-023498.json<br>TC-023499 → TD-TC-023499.json<br>TC-023500 → TD-TC-023500.json<br>TC-023501 → TD-TC-023501.json<br>TC-023502 → TD-TC-023502.json<br>TC-023503 → TD-TC-023503.json<br>TC-023504 → TD-TC-023504.json<br>TC-023507 → TD-TC-023507.json<br>TC-023508 → TD-TC-023508.json<br>TC-023509 → TD-TC-023509.json<br>TC-023510 → TD-TC-023510.json<br>TC-023518 → TD-TC-023518.json<br>TC-023519 → TD-TC-023519.json<br>TC-023520 → TD-TC-023520.json<br>TC-023521 → TD-TC-023521.json<br>TC-023523 → TD-TC-023523.json<br>TC-023524 → TD-TC-023524.json<br>TC-023526 → TD-TC-023526.json<br>TC-023527 → TD-TC-023527.json<br>TC-023528 → TD-TC-023528.json<br>TC-023529 → TD-TC-023529.json<br>TC-023531 → TD-TC-023531.json<br>TC-023532 → TD-TC-023532.json<br>TC-023533 → TD-TC-023533.json<br>TC-023534 → TD-TC-023534.json<br>TC-023537 → TD-TC-023537.json<br>TC-023539 → TD-TC-023539.json<br>TC-023547 → TD-TC-023547.json<br>TC-023548 → TD-TC-023548.json<br>TC-023549 → TD-TC-023549.json<br>TC-023552 → TD-TC-023552.json<br>TC-023553 → TD-TC-023553.json<br>TC-023554 → TD-TC-023554.json<br>TC-023556 → TD-TC-023556.json<br>TC-023558 → TD-TC-023558.json<br>TC-023560 → TD-TC-023560.json<br>TC-023561 → TD-TC-023561.json<br>TC-023563 → TD-TC-023563.json<br>TC-023564 → TD-TC-023564.json<br>TC-023565 → TD-TC-023565.json<br>TC-023566 → TD-TC-023566.json<br>TC-023568 → TD-TC-023568.json<br>TC-023569 → TD-TC-023569.json<br>TC-023570 → TD-TC-023570.json<br>TC-023571 → TD-TC-023571.json<br>TC-023574 → TD-TC-023574.json<br>TC-023576 → TD-TC-023576.json<br>TC-023584 → TD-TC-023584.json<br>TC-023585 → TD-TC-023585.json<br>TC-023586 → TD-TC-023586.json<br>TC-023589 → TD-TC-023589.json<br>TC-023591 → TD-TC-023591.json<br>TC-023592 → TD-TC-023592.json<br>TC-023593 → TD-TC-023593.json<br>TC-023594 → TD-TC-023594.json<br>TC-023596 → TD-TC-023596.json<br>TC-023597 → TD-TC-023597.json<br>TC-023598 → TD-TC-023598.json<br>TC-023599 → TD-TC-023599.json<br>TC-023602 → TD-TC-023602.json<br>TC-023604 → TD-TC-023604.json<br>TC-023612 → TD-TC-023612.json<br>TC-023613 → TD-TC-023613.json<br>TC-023614 → TD-TC-023614.json<br>TC-023617 → TD-TC-023617.json<br>TC-023619 → TD-TC-023619.json<br>TC-023620 → TD-TC-023620.json<br>TC-023621 → TD-TC-023621.json<br>TC-023622 → TD-TC-023622.json<br>TC-023624 → TD-TC-023624.json<br>TC-023625 → TD-TC-023625.json<br>TC-023626 → TD-TC-023626.json<br>TC-023627 → TD-TC-023627.json<br>TC-023630 → TD-TC-023630.json<br>TC-023632 → TD-TC-023632.json<br>TC-023640 → TD-TC-023640.json<br>TC-023641 → TD-TC-023641.json<br>TC-023642 → TD-TC-023642.json<br>TC-023645 → TD-TC-023645.json<br>TC-023647 → TD-TC-023647.json<br>TC-023648 → TD-TC-023648.json<br>TC-023649 → TD-TC-023649.json<br>TC-023650 → TD-TC-023650.json<br>TC-023652 → TD-TC-023652.json<br>TC-023653 → TD-TC-023653.json<br>TC-023654 → TD-TC-023654.json<br>TC-023655 → TD-TC-023655.json<br>TC-023658 → TD-TC-023658.json<br>TC-023659 → TD-TC-023659.json<br>TC-023667 → TD-TC-023667.json<br>TC-023668 → TD-TC-023668.json<br>TC-023672 → TD-TC-023672.json<br>TC-023673 → TD-TC-023673.json<br>TC-023674 → TD-TC-023674.json<br>TC-023676 → TD-TC-023676.json<br>TC-023677 → TD-TC-023677.json<br>TC-023678 → TD-TC-023678.json<br>TC-023679 → TD-TC-023679.json<br>TC-023681 → TD-TC-023681.json<br>TC-023682 → TD-TC-023682.json<br>TC-023683 → TD-TC-023683.json<br>TC-023684 → TD-TC-023684.json<br>TC-023687 → TD-TC-023687.json<br>TC-023689 → TD-TC-023689.json<br>TC-023697 → TD-TC-023697.json<br>TC-023698 → TD-TC-023698.json<br>TC-023699 → TD-TC-023699.json<br>TC-023702 → TD-TC-023702.json<br>TC-023704 → TD-TC-023704.json<br>TC-023706 → TD-TC-023706.json<br>TC-023708 → TD-TC-023708.json<br>TC-023710 → TD-TC-023710.json<br>TC-023713 → TD-TC-023713.json<br>TC-023716 → TD-TC-023716.json<br>TC-023719 → TD-TC-023719.json<br>TC-023722 → TD-TC-023722.json<br>TC-023725 → TD-TC-023725.json<br>TC-023728 → TD-TC-023728.json<br>TC-023729 → TD-TC-023729.json<br>TC-023730 → TD-TC-023730.json<br>TC-023731 → TD-TC-023731.json<br>TC-023732 → TD-TC-023732.json<br>TC-023733 → TD-TC-023733.json<br>TC-023734 → TD-TC-023734.json<br>TC-023735 → TD-TC-023735.json<br>TC-023736 → TD-TC-023736.json<br>TC-023737 → TD-TC-023737.json<br>TC-023738 → TD-TC-023738.json<br>TC-023739 → TD-TC-023739.json<br>TC-023740 → TD-TC-023740.json<br>TC-023741 → TD-TC-023741.json<br>TC-023742 → TD-TC-023742.json<br>TC-023743 → TD-TC-023743.json<br>TC-023744 → TD-TC-023744.json<br>TC-023745 → TD-TC-023745.json<br>TC-023746 → TD-TC-023746.json<br>TC-023747 → TD-TC-023747.json<br>TC-023748 → TD-TC-023748.json<br>TC-023749 → TD-TC-023749.json<br>TC-023750 → TD-TC-023750.json<br>TC-023751 → TD-TC-023751.json<br>TC-023752 → TD-TC-023752.json<br>TC-023753 → TD-TC-023753.json<br>TC-023754 → TD-TC-023754.json<br>TC-023755 → TD-TC-023755.json<br>TC-023756 → TD-TC-023756.json<br>TC-023757 → TD-TC-023757.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023461.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023462** (BR27_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023462.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560915770441822`**<br>• **Card Discretionary Block Data** = **`32052012607347569212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-023462.json line 10](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023462.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-023645 → TD-TC-023645.json<br>TC-023647 → TD-TC-023647.json<br>TC-023648 → TD-TC-023648.json<br>TC-023649 → TD-TC-023649.json<br>TC-023650 → TD-TC-023650.json<br>TC-023652 → TD-TC-023652.json<br>TC-023653 → TD-TC-023653.json<br>TC-023654 → TD-TC-023654.json<br>TC-023655 → TD-TC-023655.json<br>TC-023658 → TD-TC-023658.json<br>TC-023659 → TD-TC-023659.json<br>TC-023660 → TD-TC-023660.step1.purchase.json, TD-TC-023660.step2.timeout-reversal.json<br>TC-023663 → TD-TC-023663.step1.purchase.json, TD-TC-023663.step2.timeout-reversal.json<br>TC-023664 → TD-TC-023664.step1.purchase.json, TD-TC-023664.step2.timeout-reversal.json<br>TC-023665 → TD-TC-023665.step1.purchase.json, TD-TC-023665.step2.timeout-reversal.json, TD-TC-023665.step3.timeout-reversal.json, TD-TC-023665.step4.timeout-reversal.json<br>TC-023666 → TD-TC-023666.step1.purchase.json, TD-TC-023666.step2.totals.json<br>TC-023667 → TD-TC-023667.json<br>TC-023668 → TD-TC-023668.json<br>TC-023672 → TD-TC-023672.json<br>TC-023673 → TD-TC-023673.json<br>TC-023722 → TD-TC-023722.json<br>TC-023723 → TD-TC-023723.step1.return.json, TD-TC-023723.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565042502128778`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`236451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-023645.json line 58](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023645.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-023556 → TD-TC-023556.json<br>TC-023558 → TD-TC-023558.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023556** (BR27_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-023556.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5569102783169382`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`235561`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-023556.json line 23](<../../../../30_11_11_full_run/nyce_pinless_debit/test_data/TD-TC-023556.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-023478 → TD-TC-023478.step1.purchase.json, TD-TC-023478.step2.timeout-reversal.json<br>TC-023479 → TD-TC-023479.step1.purchase.json, TD-TC-023479.step2.timeout-reversal.json, TD-TC-023479.step3.timeout-reversal.json<br>TC-023481 → TD-TC-023481.step1.purchase.json, TD-TC-023481.step2.timeout-reversal.json<br>TC-023482 → TD-TC-023482.step1.purchase.json, TD-TC-023482.step2.timeout-reversal.json<br>TC-023483 → TD-TC-023483.step1.purchase.json, TD-TC-023483.step2.timeout-reversal.json, TD-TC-023483.step3.timeout-reversal.json, TD-TC-023483.step4.timeout-reversal.json<br>TC-023511 → TD-TC-023511.step1.purchase.json, TD-TC-023511.step2.timeout-reversal.json<br>TC-023512 → TD-TC-023512.step1.purchase.json, TD-TC-023512.step2.timeout-reversal.json, TD-TC-023512.step3.timeout-reversal.json<br>TC-023514 → TD-TC-023514.step1.purchase.json, TD-TC-023514.step2.timeout-reversal.json<br>TC-023515 → TD-TC-023515.step1.purchase.json, TD-TC-023515.step2.timeout-reversal.json<br>TC-023516 → TD-TC-023516.step1.purchase.json, TD-TC-023516.step2.timeout-reversal.json, TD-TC-023516.step3.timeout-reversal.json, TD-TC-023516.step4.timeout-reversal.json<br>TC-023540 → TD-TC-023540.step1.purchase.json, TD-TC-023540.step2.timeout-reversal.json<br>TC-023541 → TD-TC-023541.step1.purchase.json, TD-TC-023541.step2.timeout-reversal.json, TD-TC-023541.step3.timeout-reversal.json<br>TC-023543 → TD-TC-023543.step1.purchase.json, TD-TC-023543.step2.timeout-reversal.json<br>TC-023544 → TD-TC-023544.step1.purchase.json, TD-TC-023544.step2.timeout-reversal.json<br>TC-023545 → TD-TC-023545.step1.purchase.json, TD-TC-023545.step2.timeout-reversal.json, TD-TC-023545.step3.timeout-reversal.json, TD-TC-023545.step4.timeout-reversal.json<br>TC-023558 → TD-TC-023558.json<br>TC-023560 → TD-TC-023560.json<br>TC-023577 → TD-TC-023577.step1.purchase.json, TD-TC-023577.step2.timeout-reversal.json<br>TC-023578 → TD-TC-023578.step1.purchase.json, TD-TC-023578.step2.timeout-reversal.json, TD-TC-023578.step3.timeout-reversal.json<br>TC-023580 → TD-TC-023580.step1.purchase.json, TD-TC-023580.step2.timeout-reversal.json<br>TC-023581 → TD-TC-023581.step1.purchase.json, TD-TC-023581.step2.timeout-reversal.json<br>TC-023582 → TD-TC-023582.step1.purchase.json, TD-TC-023582.step2.timeout-reversal.json, TD-TC-023582.step3.timeout-reversal.json, TD-TC-023582.step4.timeout-reversal.json<br>TC-023605 → TD-TC-023605.step1.purchase.json, TD-TC-023605.step2.timeout-reversal.json<br>TC-023606 → TD-TC-023606.step1.purchase.json, TD-TC-023606.step2.timeout-reversal.json, TD-TC-023606.step3.timeout-reversal.json<br>TC-023608 → TD-TC-023608.step1.purchase.json, TD-TC-023608.step2.timeout-reversal.json<br>TC-023609 → TD-TC-023609.step1.purchase.json, TD-TC-023609.step2.timeout-reversal.json<br>TC-023610 → TD-TC-023610.step1.purchase.json, TD-TC-023610.step2.timeout-reversal.json, TD-TC-023610.step3.timeout-reversal.json, TD-TC-023610.step4.timeout-reversal.json<br>TC-023633 → TD-TC-023633.step1.purchase.json, TD-TC-023633.step2.timeout-reversal.json<br>TC-023634 → TD-TC-023634.step1.purchase.json, TD-TC-023634.step2.timeout-reversal.json, TD-TC-023634.step3.timeout-reversal.json<br>TC-023636 → TD-TC-023636.step1.purchase.json, TD-TC-023636.step2.timeout-reversal.json<br>TC-023637 → TD-TC-023637.step1.purchase.json, TD-TC-023637.step2.timeout-reversal.json<br>TC-023638 → TD-TC-023638.step1.purchase.json, TD-TC-023638.step2.timeout-reversal.json, TD-TC-023638.step3.timeout-reversal.json, TD-TC-023638.step4.timeout-reversal.json<br>TC-023660 → TD-TC-023660.step1.purchase.json, TD-TC-023660.step2.timeout-reversal.json<br>TC-023661 → TD-TC-023661.step1.purchase.json, TD-TC-023661.step2.timeout-reversal.json, TD-TC-023661.step3.timeout-reversal.json<br>TC-023663 → TD-TC-023663.step1.purchase.json, TD-TC-023663.step2.timeout-reversal.json<br>TC-023664 → TD-TC-023664.step1.purchase.json, TD-TC-023664.step2.timeout-reversal.json<br>TC-023665 → TD-TC-023665.step1.purchase.json, TD-TC-023665.step2.timeout-reversal.json, TD-TC-023665.step3.timeout-reversal.json, TD-TC-023665.step4.timeout-reversal.json<br>TC-023690 → TD-TC-023690.step1.purchase.json, TD-TC-023690.step2.timeout-reversal.json<br>TC-023691 → TD-TC-023691.step1.purchase.json, TD-TC-023691.step2.timeout-reversal.json, TD-TC-023691.step3.timeout-reversal.json<br>TC-023693 → TD-TC-023693.step1.purchase.json, TD-TC-023693.step2.timeout-reversal.json<br>TC-023694 → TD-TC-023694.step1.purchase.json, TD-TC-023694.step2.timeout-reversal.json<br>TC-023695 → TD-TC-023695.step1.purchase.json, TD-TC-023695.step2.timeout-reversal.json, TD-TC-023695.step3.timeout-reversal.json, TD-TC-023695.step4.timeout-reversal.json<br>TC-023702 → TD-TC-023702.json<br>TC-023703 → TD-TC-023703.step1.return.json, TD-TC-023703.step2.totals.json<br>TC-023704 → TD-TC-023704.json<br>TC-023706 → TD-TC-023706.json<br>TC-023707 → TD-TC-023707.step1.return.json, TD-TC-023707.step2.totals.json<br>TC-023708 → TD-TC-023708.json<br>TC-023710 → TD-TC-023710.json<br>TC-023711 → TD-TC-023711.step1.return.json, TD-TC-023711.step2.totals.json<br>TC-023713 → TD-TC-023713.json<br>TC-023714 → TD-TC-023714.step1.return.json, TD-TC-023714.step2.totals.json<br>TC-023716 → TD-TC-023716.json<br>TC-023717 → TD-TC-023717.step1.return.json, TD-TC-023717.step2.totals.json<br>TC-023719 → TD-TC-023719.json<br>TC-023720 → TD-TC-023720.step1.return.json, TD-TC-023720.step2.totals.json<br>TC-023722 → TD-TC-023722.json<br>TC-023723 → TD-TC-023723.step1.return.json, TD-TC-023723.step2.totals.json<br>TC-023725 → TD-TC-023725.json<br>TC-023726 → TD-TC-023726.step1.return.json, TD-TC-023726.step2.totals.json<br>TC-023744 → TD-TC-023744.json<br>TC-023745 → TD-TC-023745.json<br>TC-023746 → TD-TC-023746.json<br>TC-023747 → TD-TC-023747.json<br>TC-023748 → TD-TC-023748.json<br>TC-023749 → TD-TC-023749.json<br>TC-023750 → TD-TC-023750.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-023556.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023478** (BR27_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-023478.step1.purchase.json`, `TD-TC-023478.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-023478.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533444083816376`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-023478.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533444083816376`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/nyce_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-023462 → TD-TC-023462.json<br>TC-023468 → TD-TC-023468.json<br>TC-023469 → TD-TC-023469.json<br>TC-023475 → TD-TC-023475.json<br>TC-023494 → TD-TC-023494.json<br>TC-023500 → TD-TC-023500.json<br>TC-023501 → TD-TC-023501.json<br>TC-023507 → TD-TC-023507.json<br>TC-023524 → TD-TC-023524.json<br>TC-023531 → TD-TC-023531.json<br>TC-023537 → TD-TC-023537.json<br>TC-023561 → TD-TC-023561.json<br>TC-023568 → TD-TC-023568.json<br>TC-023574 → TD-TC-023574.json<br>TC-023589 → TD-TC-023589.json<br>TC-023596 → TD-TC-023596.json<br>TC-023602 → TD-TC-023602.json<br>TC-023617 → TD-TC-023617.json<br>TC-023624 → TD-TC-023624.json<br>TC-023630 → TD-TC-023630.json<br>TC-023645 → TD-TC-023645.json<br>TC-023652 → TD-TC-023652.json<br>TC-023658 → TD-TC-023658.json<br>TC-023674 → TD-TC-023674.json<br>TC-023681 → TD-TC-023681.json<br>TC-023687 → TD-TC-023687.json<br>TC-023758 → TD-TC-023758.json<br>TC-023759 → TD-TC-023759.json<br>TC-023760 → TD-TC-023760.json<br>TC-023763 → TD-TC-023763.json<br>TC-023764 → TD-TC-023764.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023462** (BR27_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-023462.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560915770441822`**<br>• **Card Discretionary Block Data** = **`32052012607347569212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`234621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/nyce_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-023767 → TD-TC-023767.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023767** (BR27_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-023767.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568070067308359`**<br>• **Card Discretionary Block Data** = **`29062014316019913412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`237671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 280](<../../../../30_11_11_full_run/nyce_pinless_debit/test_cases/test_cases.jsonl#L280>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-023461`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segments 102/111 → non-fuel product measurement code.**<br><br>Worklist main A1 (30-11): Opened TD-TC-023461.json: Segment 102 carries non-fuel product 400 ('code F 400' = General merchandise) and Segment 111 has no Table 078. The rule names MasterCard Enhanced Fleet EMV and does not say whether the measurement code is mandatory for this PINless debit card.<br><br>**Action:** Clarify whether Table 078 sub-table 14 is required outside MasterCard Enhanced Fleet EMV<br><br>**Recorded review:** `8c7fd438`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023461** (BR27_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023461.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segments 102/111 → non-fuel product measurement code`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 ProductCode=400 (General merchandise); no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TD-TC-023461.json: Segment 102 carries non-fuel product 400 ('code F 400' = General merchandise) and Segment 111 has no Table 078. The rule names MasterCard Enhanced Fleet EMV and does not say whether the measurement code is mandatory for this PINless debit card. ⚠️<br><br>**Step 4: Action.** Clarify whether Table 078 sub-table 14 is required outside MasterCard Enhanced Fleet EMV

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-023477`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A5 (30-11): Opened TD-TC-023477.json: Table 082 = 7047 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request.<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `5bf2f549`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023477** (BR27_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-023477.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `7047 on a single original request` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-023477.json: Table 082 = 7047 on a single 'incremental = original' request with no subsequent IA legs; uniqueness per terminal and retention across a series cannot be shown from one request. ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A8 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-034 against its request gate<br><br>**Recorded review:** `15fd1c39`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A9 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-038 against its request gate<br><br>**Recorded review:** `94128a1c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A10 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-039 against its request gate<br><br>**Recorded review:** `4980dbe7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; response K-044.**<br><br>Worklist main A11 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-044 against its request gate<br><br>**Recorded review:** `198f3351`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 25 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-044 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A12 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-045 against its request gate<br><br>**Recorded review:** `50e7590e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; response K-046.**<br><br>Worklist main A13 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-046 against its request gate<br><br>**Recorded review:** `caebfdf2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 28 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-046 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; response K-047.**<br><br>Worklist main A14 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-047 against its request gate<br><br>**Recorded review:** `150a69e2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 30 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-023645.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-047 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-023473`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): Opened both legs: step 1 is an EMV chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 0432. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what a TOR repeats.<br><br>**Action:** Resolve the card data a Time-out Reversal must repeat<br><br>**Recorded review:** `bbb5992d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023473** (BR27_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023473.step1.purchase.json`, `TD-TC-023473.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0432 (step 1 chip entry 051 also 0432)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened both legs: step 1 is an EMV chip purchase (Table 005 = 051), not a keyed card, and step 2 is a Time-out Reversal repeating 0432. The finding's keyed-MMYY premise does not hold and no rule in the worklist decides what a TOR repeats. ⚠️<br><br>**Step 4: Action.** Resolve the card data a Time-out Reversal must repeat

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-023491`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit NYCE PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for NYCE PINless POS Debit<br><br>**Recorded review:** `6c42834f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023491** (BR27_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-023491.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit NYCE PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for NYCE PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-023473`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1 and its sidecar: chip entry with a 4-digit block 0432. Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout.<br><br>**Action:** Track 2 data after '=' from the client's test card, or a keyed entry mode<br><br>**Recorded review:** `6cb7a0c0`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023473** (BR27_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-023473.step1.purchase.json`, `TD-TC-023473.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0432; Table 005 = 051` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1 and its sidecar: chip entry with a 4-digit block 0432. Expiry-only card data on chip/stripe tests is an open point (precedent); the cited rule covers track parsing, not this chip layout. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' from the client's test card, or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-023461`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit NYCE PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for NYCE PINless POS Debit<br><br>**Recorded review:** `5aab4922`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023461** (BR27_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023461.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the request: Prompt Code 0001; the finding's basis (not 020 Credit) does not fit NYCE PINless POS Debit, but Card Type 001 is 'BUYPASS fleet' (code E-2b) and Section 10.3 (PDF p.104) states no card type for PINless; other legs of this BR use 020. The right card type needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for NYCE PINless POS Debit

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-023556`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (not in the PINless supported list) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `33a448eb`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023556** (BR27_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-023556.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (not in the PINless supported list) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-023645`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-023645.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout.<br><br>**Action:** Clarify expiry format for stored credentials<br><br>**Recorded review:** `e65fc6ba`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023645** (BR27_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-023645.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1027; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-023645.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-023703`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `7c1071ae`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023703** (BR27_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-023703.step1.return.json`, `TD-TC-023703.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001; amount/grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened both legs: a 1500 Merchandise Return reduces the amount, giving a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-023506 → TD-TC-023506.step1.purchase.json, TD-TC-023506.step2.timeout-reversal.json<br>TC-023536 → TD-TC-023536.step1.purchase.json, TD-TC-023536.step2.timeout-reversal.json<br>TC-023573 → TD-TC-023573.step1.purchase.json, TD-TC-023573.step2.timeout-reversal.json<br>TC-023601 → TD-TC-023601.step1.purchase.json, TD-TC-023601.step2.timeout-reversal.json<br>TC-023629 → TD-TC-023629.step1.purchase.json, TD-TC-023629.step2.timeout-reversal.json<br>TC-023657 → TD-TC-023657.step1.purchase.json, TD-TC-023657.step2.timeout-reversal.json<br>TC-023686 → TD-TC-023686.step1.purchase.json, TD-TC-023686.step2.timeout-reversal.json<br>TC-023766 → TD-TC-023766.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023506** (BR27_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023506.step1.purchase.json`, `TD-TC-023506.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-023506.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-023557`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and TD-TC-023557.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.3.2 (PINless POS Debit, PDF p.104: Purchase, Merchandise Return\Refund, Time-out Reversal) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `11b6f9a3`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023557** (BR27_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-023557.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and TD-TC-023557.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.3.2 (PINless POS Debit, PDF p.104: Purchase, Merchandise Return\Refund, Time-out Reversal) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-023474`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both legs of TC-023474: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** Environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `28881265`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/nyce_pinless_debit/NYCE_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-023474** (BR27_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-023474.step1.purchase.json`, `TD-TC-023474.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs of TC-023474: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
