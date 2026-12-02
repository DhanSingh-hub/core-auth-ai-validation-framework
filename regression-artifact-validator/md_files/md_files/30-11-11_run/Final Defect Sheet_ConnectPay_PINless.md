# Run Set 30-11-2026: Defect Sheet (ConnectPay PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-df89ee97bb`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `connectpay_pinless_debit:main:20261130-222202-59faf7` (status `finalized`)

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

**Main:** [ConnectPay_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md>) · easy-read: [ConnectPay_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md>)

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

8-11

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

12-24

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

25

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

§ Main: all 11 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-11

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

12-24

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 6 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `connectpay_pinless_debit@20261130-222202-59faf7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-031570 → TD-TC-031570.step1.purchase.json, TD-TC-031570.step2.timeout-reversal.json<br>TC-031571 → TD-TC-031571.step1.purchase.json, TD-TC-031571.step2.timeout-reversal.json<br>TC-031575 → TD-TC-031575.step1.purchase.json, TD-TC-031575.step2.timeout-reversal.json<br>TC-031576 → TD-TC-031576.step1.purchase.json, TD-TC-031576.step2.timeout-reversal.json, TD-TC-031576.step3.timeout-reversal.json<br>TC-031577 → TD-TC-031577.step1.purchase.json, TD-TC-031577.step2.timeout-reversal.json<br>TC-031578 → TD-TC-031578.step1.purchase.json, TD-TC-031578.step2.timeout-reversal.json<br>TC-031579 → TD-TC-031579.step1.purchase.json, TD-TC-031579.step2.timeout-reversal.json<br>TC-031580 → TD-TC-031580.step1.purchase.json, TD-TC-031580.step2.timeout-reversal.json, TD-TC-031580.step3.timeout-reversal.json, TD-TC-031580.step4.timeout-reversal.json<br>TC-031602 → TD-TC-031602.step1.purchase.json, TD-TC-031602.step2.timeout-reversal.json<br>TC-031603 → TD-TC-031603.step1.purchase.json, TD-TC-031603.step2.timeout-reversal.json<br>TC-031608 → TD-TC-031608.step1.purchase.json, TD-TC-031608.step2.timeout-reversal.json<br>TC-031609 → TD-TC-031609.step1.purchase.json, TD-TC-031609.step2.timeout-reversal.json, TD-TC-031609.step3.timeout-reversal.json<br>TC-031610 → TD-TC-031610.step1.purchase.json, TD-TC-031610.step2.timeout-reversal.json<br>TC-031611 → TD-TC-031611.step1.purchase.json, TD-TC-031611.step2.timeout-reversal.json<br>TC-031612 → TD-TC-031612.step1.purchase.json, TD-TC-031612.step2.timeout-reversal.json<br>TC-031613 → TD-TC-031613.step1.purchase.json, TD-TC-031613.step2.timeout-reversal.json, TD-TC-031613.step3.timeout-reversal.json, TD-TC-031613.step4.timeout-reversal.json<br>TC-031632 → TD-TC-031632.step1.purchase.json, TD-TC-031632.step2.timeout-reversal.json<br>TC-031633 → TD-TC-031633.step1.purchase.json, TD-TC-031633.step2.timeout-reversal.json<br>TC-031637 → TD-TC-031637.step1.purchase.json, TD-TC-031637.step2.timeout-reversal.json<br>TC-031638 → TD-TC-031638.step1.purchase.json, TD-TC-031638.step2.timeout-reversal.json, TD-TC-031638.step3.timeout-reversal.json<br>TC-031639 → TD-TC-031639.step1.purchase.json, TD-TC-031639.step2.timeout-reversal.json<br>TC-031640 → TD-TC-031640.step1.purchase.json, TD-TC-031640.step2.timeout-reversal.json<br>TC-031641 → TD-TC-031641.step1.purchase.json, TD-TC-031641.step2.timeout-reversal.json<br>TC-031642 → TD-TC-031642.step1.purchase.json, TD-TC-031642.step2.timeout-reversal.json, TD-TC-031642.step3.timeout-reversal.json, TD-TC-031642.step4.timeout-reversal.json<br>TC-031669 → TD-TC-031669.step1.purchase.json, TD-TC-031669.step2.timeout-reversal.json<br>TC-031670 → TD-TC-031670.step1.purchase.json, TD-TC-031670.step2.timeout-reversal.json<br>TC-031674 → TD-TC-031674.step1.purchase.json, TD-TC-031674.step2.timeout-reversal.json<br>TC-031675 → TD-TC-031675.step1.purchase.json, TD-TC-031675.step2.timeout-reversal.json, TD-TC-031675.step3.timeout-reversal.json<br>TC-031676 → TD-TC-031676.step1.purchase.json, TD-TC-031676.step2.timeout-reversal.json<br>TC-031677 → TD-TC-031677.step1.purchase.json, TD-TC-031677.step2.timeout-reversal.json<br>TC-031678 → TD-TC-031678.step1.purchase.json, TD-TC-031678.step2.timeout-reversal.json<br>TC-031679 → TD-TC-031679.step1.purchase.json, TD-TC-031679.step2.timeout-reversal.json, TD-TC-031679.step3.timeout-reversal.json, TD-TC-031679.step4.timeout-reversal.json<br>TC-031697 → TD-TC-031697.step1.purchase.json, TD-TC-031697.step2.timeout-reversal.json<br>TC-031698 → TD-TC-031698.step1.purchase.json, TD-TC-031698.step2.timeout-reversal.json<br>TC-031702 → TD-TC-031702.step1.purchase.json, TD-TC-031702.step2.timeout-reversal.json<br>TC-031703 → TD-TC-031703.step1.purchase.json, TD-TC-031703.step2.timeout-reversal.json, TD-TC-031703.step3.timeout-reversal.json<br>TC-031704 → TD-TC-031704.step1.purchase.json, TD-TC-031704.step2.timeout-reversal.json<br>TC-031705 → TD-TC-031705.step1.purchase.json, TD-TC-031705.step2.timeout-reversal.json<br>TC-031706 → TD-TC-031706.step1.purchase.json, TD-TC-031706.step2.timeout-reversal.json<br>TC-031707 → TD-TC-031707.step1.purchase.json, TD-TC-031707.step2.timeout-reversal.json, TD-TC-031707.step3.timeout-reversal.json, TD-TC-031707.step4.timeout-reversal.json<br>TC-031725 → TD-TC-031725.step1.purchase.json, TD-TC-031725.step2.timeout-reversal.json<br>TC-031726 → TD-TC-031726.step1.purchase.json, TD-TC-031726.step2.timeout-reversal.json<br>TC-031730 → TD-TC-031730.step1.purchase.json, TD-TC-031730.step2.timeout-reversal.json<br>TC-031731 → TD-TC-031731.step1.purchase.json, TD-TC-031731.step2.timeout-reversal.json, TD-TC-031731.step3.timeout-reversal.json<br>TC-031732 → TD-TC-031732.step1.purchase.json, TD-TC-031732.step2.timeout-reversal.json<br>TC-031733 → TD-TC-031733.step1.purchase.json, TD-TC-031733.step2.timeout-reversal.json<br>TC-031734 → TD-TC-031734.step1.purchase.json, TD-TC-031734.step2.timeout-reversal.json<br>TC-031735 → TD-TC-031735.step1.purchase.json, TD-TC-031735.step2.timeout-reversal.json, TD-TC-031735.step3.timeout-reversal.json, TD-TC-031735.step4.timeout-reversal.json<br>TC-031753 → TD-TC-031753.step1.purchase.json, TD-TC-031753.step2.timeout-reversal.json<br>TC-031754 → TD-TC-031754.step1.purchase.json, TD-TC-031754.step2.timeout-reversal.json<br>TC-031757 → TD-TC-031757.step1.purchase.json, TD-TC-031757.step2.timeout-reversal.json<br>TC-031758 → TD-TC-031758.step1.purchase.json, TD-TC-031758.step2.timeout-reversal.json, TD-TC-031758.step3.timeout-reversal.json<br>TC-031759 → TD-TC-031759.step1.purchase.json, TD-TC-031759.step2.timeout-reversal.json<br>TC-031760 → TD-TC-031760.step1.purchase.json, TD-TC-031760.step2.timeout-reversal.json<br>TC-031761 → TD-TC-031761.step1.purchase.json, TD-TC-031761.step2.timeout-reversal.json<br>TC-031762 → TD-TC-031762.step1.purchase.json, TD-TC-031762.step2.timeout-reversal.json, TD-TC-031762.step3.timeout-reversal.json, TD-TC-031762.step4.timeout-reversal.json<br>TC-031781 → TD-TC-031781.step1.purchase.json, TD-TC-031781.step2.timeout-reversal.json<br>TC-031782 → TD-TC-031782.step1.purchase.json, TD-TC-031782.step2.timeout-reversal.json<br>TC-031786 → TD-TC-031786.step1.purchase.json, TD-TC-031786.step2.timeout-reversal.json<br>TC-031787 → TD-TC-031787.step1.purchase.json, TD-TC-031787.step2.timeout-reversal.json, TD-TC-031787.step3.timeout-reversal.json<br>TC-031788 → TD-TC-031788.step1.purchase.json, TD-TC-031788.step2.timeout-reversal.json<br>TC-031789 → TD-TC-031789.step1.purchase.json, TD-TC-031789.step2.timeout-reversal.json<br>TC-031790 → TD-TC-031790.step1.purchase.json, TD-TC-031790.step2.timeout-reversal.json<br>TC-031791 → TD-TC-031791.step1.purchase.json, TD-TC-031791.step2.timeout-reversal.json, TD-TC-031791.step3.timeout-reversal.json, TD-TC-031791.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0530' (May 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3005'; the file repeats '0530', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Expiry as YYMM (3005)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031570** (BR49_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031570.step1.purchase.json`, `TD-TC-031570.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031570.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560862779653561`**<br>• **Card Discretionary Block Data** = **`0530`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315701`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-031570.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560862779653561`**<br>• **Card Discretionary Block Data** = **`0530`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0530' (May 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3005'; the file repeats '0530', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0530` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3005` - the expiry as YYMM (the original's MMYY `0530` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** Expiry as YYMM (3005)<br><br>**Check by hand:** step 2, [TD-TC-031570.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031570.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-031588 → TD-TC-031588.json<br>TC-031619 → TD-TC-031619.json<br>TC-031647 → TD-TC-031647.json<br>TC-031652 → TD-TC-031652.json<br>TC-031654 → TD-TC-031654.json<br>TC-031656 → TD-TC-031656.json<br>TC-031684 → TD-TC-031684.json<br>TC-031712 → TD-TC-031712.json<br>TC-031740 → TD-TC-031740.json<br>TC-031767 → TD-TC-031767.json<br>TC-031796 → TD-TC-031796.json<br>TC-031801 → TD-TC-031801.json<br>TC-031805 → TD-TC-031805.json<br>TC-031808 → TD-TC-031808.json<br>TC-031811 → TD-TC-031811.json<br>TC-031814 → TD-TC-031814.json<br>TC-031817 → TD-TC-031817.json<br>TC-031820 → TD-TC-031820.json<br>TC-031823 → TD-TC-031823.json<br>TC-031863 → TD-TC-031863.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031588** (BR49_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-031588.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5154970915918830`**<br>• **Card Discretionary Block Data** = **`300920107445528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Check by hand:** step 1, [TD-TC-031588.json line 10](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031588.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-031558 → TD-TC-031558.json<br>TC-031559 → TD-TC-031559.json<br>TC-031560 → TD-TC-031560.json<br>TC-031561 → TD-TC-031561.json<br>TC-031562 → TD-TC-031562.json<br>TC-031563 → TD-TC-031563.json<br>TC-031564 → TD-TC-031564.json<br>TC-031565 → TD-TC-031565.json<br>TC-031566 → TD-TC-031566.json<br>TC-031567 → TD-TC-031567.json<br>TC-031568 → TD-TC-031568.json<br>TC-031569 → TD-TC-031569.json<br>TC-031572 → TD-TC-031572.json<br>TC-031573 → TD-TC-031573.json<br>TC-031574 → TD-TC-031574.json<br>TC-031582 → TD-TC-031582.json<br>TC-031583 → TD-TC-031583.json<br>TC-031584 → TD-TC-031584.json<br>TC-031585 → TD-TC-031585.json<br>TC-031586 → TD-TC-031586.json<br>TC-031587 → TD-TC-031587.json<br>TC-031589 → TD-TC-031589.json<br>TC-031590 → TD-TC-031590.json<br>TC-031591 → TD-TC-031591.json<br>TC-031592 → TD-TC-031592.json<br>TC-031593 → TD-TC-031593.json<br>TC-031594 → TD-TC-031594.json<br>TC-031595 → TD-TC-031595.json<br>TC-031596 → TD-TC-031596.json<br>TC-031597 → TD-TC-031597.json<br>TC-031598 → TD-TC-031598.json<br>TC-031599 → TD-TC-031599.json<br>TC-031600 → TD-TC-031600.json<br>TC-031601 → TD-TC-031601.json<br>TC-031604 → TD-TC-031604.json<br>TC-031605 → TD-TC-031605.json<br>TC-031606 → TD-TC-031606.json<br>TC-031607 → TD-TC-031607.json<br>TC-031615 → TD-TC-031615.json<br>TC-031616 → TD-TC-031616.json<br>TC-031617 → TD-TC-031617.json<br>TC-031618 → TD-TC-031618.json<br>TC-031620 → TD-TC-031620.json<br>TC-031621 → TD-TC-031621.json<br>TC-031623 → TD-TC-031623.json<br>TC-031624 → TD-TC-031624.json<br>TC-031625 → TD-TC-031625.json<br>TC-031626 → TD-TC-031626.json<br>TC-031628 → TD-TC-031628.json<br>TC-031629 → TD-TC-031629.json<br>TC-031630 → TD-TC-031630.json<br>TC-031631 → TD-TC-031631.json<br>TC-031634 → TD-TC-031634.json<br>TC-031636 → TD-TC-031636.json<br>TC-031644 → TD-TC-031644.json<br>TC-031645 → TD-TC-031645.json<br>TC-031646 → TD-TC-031646.json<br>TC-031649 → TD-TC-031649.json<br>TC-031650 → TD-TC-031650.json<br>TC-031651 → TD-TC-031651.json<br>TC-031653 → TD-TC-031653.json<br>TC-031655 → TD-TC-031655.json<br>TC-031657 → TD-TC-031657.json<br>TC-031658 → TD-TC-031658.json<br>TC-031660 → TD-TC-031660.json<br>TC-031661 → TD-TC-031661.json<br>TC-031662 → TD-TC-031662.json<br>TC-031663 → TD-TC-031663.json<br>TC-031665 → TD-TC-031665.json<br>TC-031666 → TD-TC-031666.json<br>TC-031667 → TD-TC-031667.json<br>TC-031668 → TD-TC-031668.json<br>TC-031671 → TD-TC-031671.json<br>TC-031673 → TD-TC-031673.json<br>TC-031681 → TD-TC-031681.json<br>TC-031682 → TD-TC-031682.json<br>TC-031683 → TD-TC-031683.json<br>TC-031686 → TD-TC-031686.json<br>TC-031688 → TD-TC-031688.json<br>TC-031689 → TD-TC-031689.json<br>TC-031690 → TD-TC-031690.json<br>TC-031691 → TD-TC-031691.json<br>TC-031693 → TD-TC-031693.json<br>TC-031694 → TD-TC-031694.json<br>TC-031695 → TD-TC-031695.json<br>TC-031696 → TD-TC-031696.json<br>TC-031699 → TD-TC-031699.json<br>TC-031701 → TD-TC-031701.json<br>TC-031709 → TD-TC-031709.json<br>TC-031710 → TD-TC-031710.json<br>TC-031711 → TD-TC-031711.json<br>TC-031714 → TD-TC-031714.json<br>TC-031716 → TD-TC-031716.json<br>TC-031717 → TD-TC-031717.json<br>TC-031718 → TD-TC-031718.json<br>TC-031719 → TD-TC-031719.json<br>TC-031721 → TD-TC-031721.json<br>TC-031722 → TD-TC-031722.json<br>TC-031723 → TD-TC-031723.json<br>TC-031724 → TD-TC-031724.json<br>TC-031727 → TD-TC-031727.json<br>TC-031729 → TD-TC-031729.json<br>TC-031737 → TD-TC-031737.json<br>TC-031738 → TD-TC-031738.json<br>TC-031739 → TD-TC-031739.json<br>TC-031742 → TD-TC-031742.json<br>TC-031744 → TD-TC-031744.json<br>TC-031745 → TD-TC-031745.json<br>TC-031746 → TD-TC-031746.json<br>TC-031747 → TD-TC-031747.json<br>TC-031749 → TD-TC-031749.json<br>TC-031750 → TD-TC-031750.json<br>TC-031751 → TD-TC-031751.json<br>TC-031752 → TD-TC-031752.json<br>TC-031755 → TD-TC-031755.json<br>TC-031756 → TD-TC-031756.json<br>TC-031764 → TD-TC-031764.json<br>TC-031765 → TD-TC-031765.json<br>TC-031769 → TD-TC-031769.json<br>TC-031770 → TD-TC-031770.json<br>TC-031772 → TD-TC-031772.json<br>TC-031773 → TD-TC-031773.json<br>TC-031774 → TD-TC-031774.json<br>TC-031775 → TD-TC-031775.json<br>TC-031777 → TD-TC-031777.json<br>TC-031778 → TD-TC-031778.json<br>TC-031779 → TD-TC-031779.json<br>TC-031780 → TD-TC-031780.json<br>TC-031783 → TD-TC-031783.json<br>TC-031785 → TD-TC-031785.json<br>TC-031793 → TD-TC-031793.json<br>TC-031794 → TD-TC-031794.json<br>TC-031795 → TD-TC-031795.json<br>TC-031798 → TD-TC-031798.json<br>TC-031800 → TD-TC-031800.json<br>TC-031802 → TD-TC-031802.json<br>TC-031804 → TD-TC-031804.json<br>TC-031806 → TD-TC-031806.json<br>TC-031809 → TD-TC-031809.json<br>TC-031812 → TD-TC-031812.json<br>TC-031815 → TD-TC-031815.json<br>TC-031818 → TD-TC-031818.json<br>TC-031821 → TD-TC-031821.json<br>TC-031824 → TD-TC-031824.json<br>TC-031825 → TD-TC-031825.json<br>TC-031826 → TD-TC-031826.json<br>TC-031827 → TD-TC-031827.json<br>TC-031828 → TD-TC-031828.json<br>TC-031829 → TD-TC-031829.json<br>TC-031830 → TD-TC-031830.json<br>TC-031831 → TD-TC-031831.json<br>TC-031832 → TD-TC-031832.json<br>TC-031833 → TD-TC-031833.json<br>TC-031834 → TD-TC-031834.json<br>TC-031835 → TD-TC-031835.json<br>TC-031836 → TD-TC-031836.json<br>TC-031837 → TD-TC-031837.json<br>TC-031838 → TD-TC-031838.json<br>TC-031839 → TD-TC-031839.json<br>TC-031840 → TD-TC-031840.json<br>TC-031841 → TD-TC-031841.json<br>TC-031842 → TD-TC-031842.json<br>TC-031843 → TD-TC-031843.json<br>TC-031844 → TD-TC-031844.json<br>TC-031845 → TD-TC-031845.json<br>TC-031846 → TD-TC-031846.json<br>TC-031847 → TD-TC-031847.json<br>TC-031848 → TD-TC-031848.json<br>TC-031849 → TD-TC-031849.json<br>TC-031850 → TD-TC-031850.json<br>TC-031851 → TD-TC-031851.json<br>TC-031852 → TD-TC-031852.json<br>TC-031853 → TD-TC-031853.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031558** (BR49_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031558.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5568435582507217`**<br>• **Card Discretionary Block Data** = **`31042010588388957712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A Card Type that fits a PINless POS Debit card (debit 011 or credit-presented 020 - to confirm)<br><br>**Check by hand:** step 1, [TD-TC-031558.json line 10](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031558.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-031753 → TD-TC-031753.step1.purchase.json, TD-TC-031753.step2.timeout-reversal.json<br>TC-031754 → TD-TC-031754.step1.purchase.json, TD-TC-031754.step2.timeout-reversal.json<br>TC-031758 → TD-TC-031758.step1.purchase.json, TD-TC-031758.step2.timeout-reversal.json, TD-TC-031758.step3.timeout-reversal.json<br>TC-031759 → TD-TC-031759.step1.purchase.json, TD-TC-031759.step2.timeout-reversal.json<br>TC-031767 → TD-TC-031767.json<br>TC-031820 → TD-TC-031820.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031753** (BR49_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031753.step1.purchase.json`, `TD-TC-031753.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031753.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560996300526258`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`317531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-031753.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560996300526258`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-031753.step1.purchase.json line 27](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031753.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-031571 → TD-TC-031571.step1.purchase.json, TD-TC-031571.step2.timeout-reversal.json<br>TC-031575 → TD-TC-031575.step1.purchase.json, TD-TC-031575.step2.timeout-reversal.json<br>TC-031576 → TD-TC-031576.step1.purchase.json, TD-TC-031576.step2.timeout-reversal.json, TD-TC-031576.step3.timeout-reversal.json<br>TC-031577 → TD-TC-031577.step1.purchase.json, TD-TC-031577.step2.timeout-reversal.json<br>TC-031578 → TD-TC-031578.step1.purchase.json, TD-TC-031578.step2.timeout-reversal.json<br>TC-031579 → TD-TC-031579.step1.purchase.json, TD-TC-031579.step2.timeout-reversal.json<br>TC-031580 → TD-TC-031580.step1.purchase.json, TD-TC-031580.step2.timeout-reversal.json, TD-TC-031580.step3.timeout-reversal.json, TD-TC-031580.step4.timeout-reversal.json<br>TC-031581 → TD-TC-031581.step1.purchase.json, TD-TC-031581.step2.totals.json<br>TC-031602 → TD-TC-031602.step1.purchase.json, TD-TC-031602.step2.timeout-reversal.json<br>TC-031603 → TD-TC-031603.step1.purchase.json, TD-TC-031603.step2.timeout-reversal.json<br>TC-031608 → TD-TC-031608.step1.purchase.json, TD-TC-031608.step2.timeout-reversal.json<br>TC-031609 → TD-TC-031609.step1.purchase.json, TD-TC-031609.step2.timeout-reversal.json, TD-TC-031609.step3.timeout-reversal.json<br>TC-031610 → TD-TC-031610.step1.purchase.json, TD-TC-031610.step2.timeout-reversal.json<br>TC-031611 → TD-TC-031611.step1.purchase.json, TD-TC-031611.step2.timeout-reversal.json<br>TC-031612 → TD-TC-031612.step1.purchase.json, TD-TC-031612.step2.timeout-reversal.json<br>TC-031613 → TD-TC-031613.step1.purchase.json, TD-TC-031613.step2.timeout-reversal.json, TD-TC-031613.step3.timeout-reversal.json, TD-TC-031613.step4.timeout-reversal.json<br>TC-031614 → TD-TC-031614.step1.purchase.json, TD-TC-031614.step2.totals.json<br>TC-031632 → TD-TC-031632.step1.purchase.json, TD-TC-031632.step2.timeout-reversal.json<br>TC-031633 → TD-TC-031633.step1.purchase.json, TD-TC-031633.step2.timeout-reversal.json<br>TC-031637 → TD-TC-031637.step1.purchase.json, TD-TC-031637.step2.timeout-reversal.json<br>TC-031638 → TD-TC-031638.step1.purchase.json, TD-TC-031638.step2.timeout-reversal.json, TD-TC-031638.step3.timeout-reversal.json<br>TC-031639 → TD-TC-031639.step1.purchase.json, TD-TC-031639.step2.timeout-reversal.json<br>TC-031640 → TD-TC-031640.step1.purchase.json, TD-TC-031640.step2.timeout-reversal.json<br>TC-031641 → TD-TC-031641.step1.purchase.json, TD-TC-031641.step2.timeout-reversal.json<br>TC-031642 → TD-TC-031642.step1.purchase.json, TD-TC-031642.step2.timeout-reversal.json, TD-TC-031642.step3.timeout-reversal.json, TD-TC-031642.step4.timeout-reversal.json<br>TC-031643 → TD-TC-031643.step1.purchase.json, TD-TC-031643.step2.totals.json<br>TC-031669 → TD-TC-031669.step1.purchase.json, TD-TC-031669.step2.timeout-reversal.json<br>TC-031670 → TD-TC-031670.step1.purchase.json, TD-TC-031670.step2.timeout-reversal.json<br>TC-031674 → TD-TC-031674.step1.purchase.json, TD-TC-031674.step2.timeout-reversal.json<br>TC-031675 → TD-TC-031675.step1.purchase.json, TD-TC-031675.step2.timeout-reversal.json, TD-TC-031675.step3.timeout-reversal.json<br>TC-031676 → TD-TC-031676.step1.purchase.json, TD-TC-031676.step2.timeout-reversal.json<br>TC-031677 → TD-TC-031677.step1.purchase.json, TD-TC-031677.step2.timeout-reversal.json<br>TC-031678 → TD-TC-031678.step1.purchase.json, TD-TC-031678.step2.timeout-reversal.json<br>TC-031679 → TD-TC-031679.step1.purchase.json, TD-TC-031679.step2.timeout-reversal.json, TD-TC-031679.step3.timeout-reversal.json, TD-TC-031679.step4.timeout-reversal.json<br>TC-031680 → TD-TC-031680.step1.purchase.json, TD-TC-031680.step2.totals.json<br>TC-031781 → TD-TC-031781.step1.purchase.json, TD-TC-031781.step2.timeout-reversal.json<br>TC-031782 → TD-TC-031782.step1.purchase.json, TD-TC-031782.step2.timeout-reversal.json<br>TC-031786 → TD-TC-031786.step1.purchase.json, TD-TC-031786.step2.timeout-reversal.json<br>TC-031787 → TD-TC-031787.step1.purchase.json, TD-TC-031787.step2.timeout-reversal.json, TD-TC-031787.step3.timeout-reversal.json<br>TC-031788 → TD-TC-031788.step1.purchase.json, TD-TC-031788.step2.timeout-reversal.json<br>TC-031789 → TD-TC-031789.step1.purchase.json, TD-TC-031789.step2.timeout-reversal.json<br>TC-031790 → TD-TC-031790.step1.purchase.json, TD-TC-031790.step2.timeout-reversal.json<br>TC-031791 → TD-TC-031791.step1.purchase.json, TD-TC-031791.step2.timeout-reversal.json, TD-TC-031791.step3.timeout-reversal.json, TD-TC-031791.step4.timeout-reversal.json<br>TC-031792 → TD-TC-031792.step1.purchase.json, TD-TC-031792.step2.totals.json<br>TC-031799 → TD-TC-031799.step1.return.json, TD-TC-031799.step2.totals.json<br>TC-031803 → TD-TC-031803.step1.return.json, TD-TC-031803.step2.totals.json<br>TC-031807 → TD-TC-031807.step1.return.json, TD-TC-031807.step2.totals.json<br>TC-031810 → TD-TC-031810.step1.return.json, TD-TC-031810.step2.totals.json<br>TC-031822 → TD-TC-031822.step1.return.json, TD-TC-031822.step2.totals.json<br>TC-031854 → TD-TC-031854.json<br>TC-031855 → TD-TC-031855.json<br>TC-031856 → TD-TC-031856.json<br>TC-031859 → TD-TC-031859.json<br>TC-031860 → TD-TC-031860.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0428' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-031570.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031571** (BR49_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031571.step1.purchase.json`, `TD-TC-031571.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031571.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560982465538346`**<br>• **Card Discretionary Block Data** = **`0428`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-031571.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560982465538346`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0428' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0428` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-031571.step1.purchase.json line 15](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031571.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-031742 → TD-TC-031742.json<br>TC-031744 → TD-TC-031744.json<br>TC-031745 → TD-TC-031745.json<br>TC-031746 → TD-TC-031746.json<br>TC-031747 → TD-TC-031747.json<br>TC-031749 → TD-TC-031749.json<br>TC-031750 → TD-TC-031750.json<br>TC-031751 → TD-TC-031751.json<br>TC-031752 → TD-TC-031752.json<br>TC-031755 → TD-TC-031755.json<br>TC-031756 → TD-TC-031756.json<br>TC-031757 → TD-TC-031757.step1.purchase.json, TD-TC-031757.step2.timeout-reversal.json<br>TC-031760 → TD-TC-031760.step1.purchase.json, TD-TC-031760.step2.timeout-reversal.json<br>TC-031761 → TD-TC-031761.step1.purchase.json, TD-TC-031761.step2.timeout-reversal.json<br>TC-031762 → TD-TC-031762.step1.purchase.json, TD-TC-031762.step2.timeout-reversal.json, TD-TC-031762.step3.timeout-reversal.json, TD-TC-031762.step4.timeout-reversal.json<br>TC-031763 → TD-TC-031763.step1.purchase.json, TD-TC-031763.step2.totals.json<br>TC-031764 → TD-TC-031764.json<br>TC-031765 → TD-TC-031765.json<br>TC-031769 → TD-TC-031769.json<br>TC-031818 → TD-TC-031818.json<br>TC-031819 → TD-TC-031819.step1.return.json, TD-TC-031819.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533398976518541`**<br>• **Card Discretionary Block Data** = **`0232`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`317421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-031742.json line 58](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031742.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-031653 → TD-TC-031653.json<br>TC-031655 → TD-TC-031655.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031653** (BR49_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-031653.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532768004725170`**<br>• **Card Discretionary Block Data** = **`2702`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`316531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-031653.json line 23](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031653.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-031571 → TD-TC-031571.step1.purchase.json, TD-TC-031571.step2.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031571** (BR49_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031571.step1.purchase.json`, `TD-TC-031571.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031571.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560982465538346`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-031571.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560982465538346`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** A second real terminal of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-031571.step2.timeout-reversal.json line 9](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_data/TD-TC-031571.step2.timeout-reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-031575 → TD-TC-031575.step1.purchase.json, TD-TC-031575.step2.timeout-reversal.json<br>TC-031576 → TD-TC-031576.step1.purchase.json, TD-TC-031576.step2.timeout-reversal.json, TD-TC-031576.step3.timeout-reversal.json<br>TC-031578 → TD-TC-031578.step1.purchase.json, TD-TC-031578.step2.timeout-reversal.json<br>TC-031579 → TD-TC-031579.step1.purchase.json, TD-TC-031579.step2.timeout-reversal.json<br>TC-031580 → TD-TC-031580.step1.purchase.json, TD-TC-031580.step2.timeout-reversal.json, TD-TC-031580.step3.timeout-reversal.json, TD-TC-031580.step4.timeout-reversal.json<br>TC-031608 → TD-TC-031608.step1.purchase.json, TD-TC-031608.step2.timeout-reversal.json<br>TC-031609 → TD-TC-031609.step1.purchase.json, TD-TC-031609.step2.timeout-reversal.json, TD-TC-031609.step3.timeout-reversal.json<br>TC-031611 → TD-TC-031611.step1.purchase.json, TD-TC-031611.step2.timeout-reversal.json<br>TC-031612 → TD-TC-031612.step1.purchase.json, TD-TC-031612.step2.timeout-reversal.json<br>TC-031613 → TD-TC-031613.step1.purchase.json, TD-TC-031613.step2.timeout-reversal.json, TD-TC-031613.step3.timeout-reversal.json, TD-TC-031613.step4.timeout-reversal.json<br>TC-031637 → TD-TC-031637.step1.purchase.json, TD-TC-031637.step2.timeout-reversal.json<br>TC-031638 → TD-TC-031638.step1.purchase.json, TD-TC-031638.step2.timeout-reversal.json, TD-TC-031638.step3.timeout-reversal.json<br>TC-031640 → TD-TC-031640.step1.purchase.json, TD-TC-031640.step2.timeout-reversal.json<br>TC-031641 → TD-TC-031641.step1.purchase.json, TD-TC-031641.step2.timeout-reversal.json<br>TC-031642 → TD-TC-031642.step1.purchase.json, TD-TC-031642.step2.timeout-reversal.json, TD-TC-031642.step3.timeout-reversal.json, TD-TC-031642.step4.timeout-reversal.json<br>TC-031655 → TD-TC-031655.json<br>TC-031657 → TD-TC-031657.json<br>TC-031674 → TD-TC-031674.step1.purchase.json, TD-TC-031674.step2.timeout-reversal.json<br>TC-031675 → TD-TC-031675.step1.purchase.json, TD-TC-031675.step2.timeout-reversal.json, TD-TC-031675.step3.timeout-reversal.json<br>TC-031677 → TD-TC-031677.step1.purchase.json, TD-TC-031677.step2.timeout-reversal.json<br>TC-031678 → TD-TC-031678.step1.purchase.json, TD-TC-031678.step2.timeout-reversal.json<br>TC-031679 → TD-TC-031679.step1.purchase.json, TD-TC-031679.step2.timeout-reversal.json, TD-TC-031679.step3.timeout-reversal.json, TD-TC-031679.step4.timeout-reversal.json<br>TC-031702 → TD-TC-031702.step1.purchase.json, TD-TC-031702.step2.timeout-reversal.json<br>TC-031703 → TD-TC-031703.step1.purchase.json, TD-TC-031703.step2.timeout-reversal.json, TD-TC-031703.step3.timeout-reversal.json<br>TC-031705 → TD-TC-031705.step1.purchase.json, TD-TC-031705.step2.timeout-reversal.json<br>TC-031706 → TD-TC-031706.step1.purchase.json, TD-TC-031706.step2.timeout-reversal.json<br>TC-031707 → TD-TC-031707.step1.purchase.json, TD-TC-031707.step2.timeout-reversal.json, TD-TC-031707.step3.timeout-reversal.json, TD-TC-031707.step4.timeout-reversal.json<br>TC-031730 → TD-TC-031730.step1.purchase.json, TD-TC-031730.step2.timeout-reversal.json<br>TC-031731 → TD-TC-031731.step1.purchase.json, TD-TC-031731.step2.timeout-reversal.json, TD-TC-031731.step3.timeout-reversal.json<br>TC-031733 → TD-TC-031733.step1.purchase.json, TD-TC-031733.step2.timeout-reversal.json<br>TC-031734 → TD-TC-031734.step1.purchase.json, TD-TC-031734.step2.timeout-reversal.json<br>TC-031735 → TD-TC-031735.step1.purchase.json, TD-TC-031735.step2.timeout-reversal.json, TD-TC-031735.step3.timeout-reversal.json, TD-TC-031735.step4.timeout-reversal.json<br>TC-031757 → TD-TC-031757.step1.purchase.json, TD-TC-031757.step2.timeout-reversal.json<br>TC-031758 → TD-TC-031758.step1.purchase.json, TD-TC-031758.step2.timeout-reversal.json, TD-TC-031758.step3.timeout-reversal.json<br>TC-031760 → TD-TC-031760.step1.purchase.json, TD-TC-031760.step2.timeout-reversal.json<br>TC-031761 → TD-TC-031761.step1.purchase.json, TD-TC-031761.step2.timeout-reversal.json<br>TC-031762 → TD-TC-031762.step1.purchase.json, TD-TC-031762.step2.timeout-reversal.json, TD-TC-031762.step3.timeout-reversal.json, TD-TC-031762.step4.timeout-reversal.json<br>TC-031786 → TD-TC-031786.step1.purchase.json, TD-TC-031786.step2.timeout-reversal.json<br>TC-031787 → TD-TC-031787.step1.purchase.json, TD-TC-031787.step2.timeout-reversal.json, TD-TC-031787.step3.timeout-reversal.json<br>TC-031789 → TD-TC-031789.step1.purchase.json, TD-TC-031789.step2.timeout-reversal.json<br>TC-031790 → TD-TC-031790.step1.purchase.json, TD-TC-031790.step2.timeout-reversal.json<br>TC-031791 → TD-TC-031791.step1.purchase.json, TD-TC-031791.step2.timeout-reversal.json, TD-TC-031791.step3.timeout-reversal.json, TD-TC-031791.step4.timeout-reversal.json<br>TC-031798 → TD-TC-031798.json<br>TC-031799 → TD-TC-031799.step1.return.json, TD-TC-031799.step2.totals.json<br>TC-031800 → TD-TC-031800.json<br>TC-031802 → TD-TC-031802.json<br>TC-031803 → TD-TC-031803.step1.return.json, TD-TC-031803.step2.totals.json<br>TC-031804 → TD-TC-031804.json<br>TC-031806 → TD-TC-031806.json<br>TC-031807 → TD-TC-031807.step1.return.json, TD-TC-031807.step2.totals.json<br>TC-031809 → TD-TC-031809.json<br>TC-031810 → TD-TC-031810.step1.return.json, TD-TC-031810.step2.totals.json<br>TC-031812 → TD-TC-031812.json<br>TC-031813 → TD-TC-031813.step1.return.json, TD-TC-031813.step2.totals.json<br>TC-031815 → TD-TC-031815.json<br>TC-031816 → TD-TC-031816.step1.return.json, TD-TC-031816.step2.totals.json<br>TC-031818 → TD-TC-031818.json<br>TC-031819 → TD-TC-031819.step1.return.json, TD-TC-031819.step2.totals.json<br>TC-031821 → TD-TC-031821.json<br>TC-031822 → TD-TC-031822.step1.return.json, TD-TC-031822.step2.totals.json<br>TC-031840 → TD-TC-031840.json<br>TC-031841 → TD-TC-031841.json<br>TC-031842 → TD-TC-031842.json<br>TC-031843 → TD-TC-031843.json<br>TC-031844 → TD-TC-031844.json<br>TC-031845 → TD-TC-031845.json<br>TC-031846 → TD-TC-031846.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-031653.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031575** (BR49_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-031575.step1.purchase.json`, `TD-TC-031575.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031575.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569950310939184`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-031575.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569950310939184`**<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315751`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-031559 → TD-TC-031559.json<br>TC-031565 → TD-TC-031565.json<br>TC-031566 → TD-TC-031566.json<br>TC-031572 → TD-TC-031572.json<br>TC-031591 → TD-TC-031591.json<br>TC-031597 → TD-TC-031597.json<br>TC-031598 → TD-TC-031598.json<br>TC-031604 → TD-TC-031604.json<br>TC-031621 → TD-TC-031621.json<br>TC-031628 → TD-TC-031628.json<br>TC-031634 → TD-TC-031634.json<br>TC-031658 → TD-TC-031658.json<br>TC-031665 → TD-TC-031665.json<br>TC-031671 → TD-TC-031671.json<br>TC-031686 → TD-TC-031686.json<br>TC-031693 → TD-TC-031693.json<br>TC-031699 → TD-TC-031699.json<br>TC-031714 → TD-TC-031714.json<br>TC-031721 → TD-TC-031721.json<br>TC-031727 → TD-TC-031727.json<br>TC-031742 → TD-TC-031742.json<br>TC-031749 → TD-TC-031749.json<br>TC-031755 → TD-TC-031755.json<br>TC-031770 → TD-TC-031770.json<br>TC-031777 → TD-TC-031777.json<br>TC-031783 → TD-TC-031783.json<br>TC-031854 → TD-TC-031854.json<br>TC-031855 → TD-TC-031855.json<br>TC-031856 → TD-TC-031856.json<br>TC-031859 → TD-TC-031859.json<br>TC-031860 → TD-TC-031860.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031559** (BR49_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-031559.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568435582507217`**<br>• **Card Discretionary Block Data** = **`31042010588388957712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`315591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-031863 → TD-TC-031863.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031863** (BR49_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-031863.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569481018830475`**<br>• **Card Discretionary Block Data** = **`28112019306323344012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`318631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/connectpay_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-031558`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 → Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): Opened the examples: a Non-Fuel product is sent in DS 102 without Table 078, but the rule targets MasterCard Enhanced Fleet EMV and the card is a PINless debit card; whether it applies is for the SME.<br><br>**Action:** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `ecfc9fca`; **NEEDS_SME**; confidence `low`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031558** (BR49_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031558.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 → Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 Product Code 400 (General merchandise, a Non-Fuel product); no Table 078 sent` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened the examples: a Non-Fuel product is sent in DS 102 without Table 078, but the rule targets MasterCard Enhanced Fleet EMV and the card is a PINless debit card; whether it applies is for the SME. ⚠️<br><br>**Step 4: Action.** Non-Fuel measurement code in Table 078 sub-table 14 (MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049.**<br><br>Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 034 (K-034) returned per the rule's request condition<br><br>**Recorded review:** `3cfb2bcc`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 034 (K-034); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 (K-034) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049.**<br><br>Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 038 (K-038) returned per the rule's request condition<br><br>**Recorded review:** `89b37d4a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 038 (K-038); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 (K-038) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049.**<br><br>Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 039 (K-039) returned per the rule's request condition<br><br>**Recorded review:** `105eeed5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 039 (K-039); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 (K-039) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049.**<br><br>Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 044 (K-044) returned per the rule's request condition<br><br>**Recorded review:** `c6bf0561`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 044 (K-044); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 (K-044) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049.**<br><br>Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 045 (K-045) returned per the rule's request condition<br><br>**Recorded review:** `443c16d4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 045 (K-045); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 (K-045) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049.**<br><br>Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 046 (K-046) returned per the rule's request condition<br><br>**Recorded review:** `7f59b0e5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 046 (K-046); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 (K-046) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049.**<br><br>Worklist main A14 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** Table 047 (K-047) returned per the rule's request condition<br><br>**Recorded review:** `a81e8915`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 response → Table 047 (K-047); request Segment 111 → Table 049`<br><br>**Step 2: What the test data sends / setup.** `Request Table 049 = 021C (sub-table 02 only); the response is not part of the test data` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened the example request: the rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 (K-047) returned per the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-031570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened step 1: EMV chip read (Table 005 = 051) with only a 4-digit expiry; precedent G-14 - expiry-only card data on chip/stripe tests is for the SME.<br><br>**Action:** Track 2 data after '=' for a chip-read card<br><br>**Recorded review:** `ce685030`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031570** (BR49_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031570.step1.purchase.json`, `TD-TC-031570.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 → Segment 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0530` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened step 1: EMV chip read (Table 005 = 051) with only a 4-digit expiry; precedent G-14 - expiry-only card data on chip/stripe tests is for the SME. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' for a chip-read card

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-031653`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME.<br><br>**Action:** One expected Response Code<br><br>**Recorded review:** `58c4061a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031653** (BR49_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-031653.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case: it accepts 0 or 2 with no stated host setup; precedent G-14 - several acceptable codes without a host setup is for the SME. ⚠️<br><br>**Step 4: Action.** One expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-031742`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10.<br><br>**Action:** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS<br><br>**Recorded review:** `8f85c9ef`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031742** (BR49_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031742.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0232` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the Credential on File test data (Table 005 = 101): only a 4-digit expiry is sent and the compendium states no expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** Expiry format for stored credentials (entry mode 10) to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-031799`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values.<br><br>**Action:** Sign of a negative net amount in the Totals Request (not stated by ATL105)<br><br>**Recorded review:** `401877ef`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031799** (BR49_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-031799.step1.return.json`, `TD-TC-031799.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Request → Segment 105 card bucket`<br><br>**Step 2: What the test data sends / setup.** `Merchandise Return 1500, then totals CC count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the return and totals files: a Merchandise Return counts +count/-amount but ATL105 defines no sign for the totals amounts; the sidecar declares the totals as awaited client values. ⚠️<br><br>**Step 4: Action.** Sign of a negative net amount in the Totals Request (not stated by ATL105)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-031603 → TD-TC-031603.step1.purchase.json, TD-TC-031603.step2.timeout-reversal.json<br>TC-031633 → TD-TC-031633.step1.purchase.json, TD-TC-031633.step2.timeout-reversal.json<br>TC-031670 → TD-TC-031670.step1.purchase.json, TD-TC-031670.step2.timeout-reversal.json<br>TC-031698 → TD-TC-031698.step1.purchase.json, TD-TC-031698.step2.timeout-reversal.json<br>TC-031726 → TD-TC-031726.step1.purchase.json, TD-TC-031726.step2.timeout-reversal.json<br>TC-031754 → TD-TC-031754.step1.purchase.json, TD-TC-031754.step2.timeout-reversal.json<br>TC-031782 → TD-TC-031782.step1.purchase.json, TD-TC-031782.step2.timeout-reversal.json<br>TC-031862 → TD-TC-031862.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031603** (BR49_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-031603.step1.purchase.json`, `TD-TC-031603.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-031603.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-031654`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.3.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br><br>**Conclusion:** Negative premise stated in ATL105<br><br>**Recorded review:** `282deee1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/connectpay_pinless_debit/ConnectPay_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031654** (BR49_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ConnectPay PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-031654.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective (Mail/Phone Reversal, Transaction Type C)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal sent on a ConnectPay PINless POS Debit card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened the test case and data; ATL105 Chapter 10 section 10.3.2 (Supported Transaction Types) lists the supported transactions for this card program without Mail/Phone Reversal, so the premise is in ATL105 (outside the compendium, G-09).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Negative premise stated in ATL105

</td>
</tr>
</tbody>
</table>
