# Run Set 30-11-2026: Defect Sheet (Shazam PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/shazam_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-c6a5f0a68e`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `shazam_pinless_debit:main:20261201-155307-0cd087` (status `finalized`)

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

**Main:** [Shazam_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md>) · easy-read: [Shazam_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md>)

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

7 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `shazam_pinless_debit@20261201-155307-0cd087`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-038616 → TD-TC-038616.step1.purchase.json, TD-TC-038616.step2.timeout-reversal.json<br>TC-038617 → TD-TC-038617.step1.purchase.json, TD-TC-038617.step2.timeout-reversal.json<br>TC-038621 → TD-TC-038621.step1.purchase.json, TD-TC-038621.step2.timeout-reversal.json<br>TC-038622 → TD-TC-038622.step1.purchase.json, TD-TC-038622.step2.timeout-reversal.json, TD-TC-038622.step3.timeout-reversal.json<br>TC-038623 → TD-TC-038623.step1.purchase.json, TD-TC-038623.step2.timeout-reversal.json<br>TC-038624 → TD-TC-038624.step1.purchase.json, TD-TC-038624.step2.timeout-reversal.json<br>TC-038625 → TD-TC-038625.step1.purchase.json, TD-TC-038625.step2.timeout-reversal.json<br>TC-038626 → TD-TC-038626.step1.purchase.json, TD-TC-038626.step2.timeout-reversal.json, TD-TC-038626.step3.timeout-reversal.json, TD-TC-038626.step4.timeout-reversal.json<br>TC-038648 → TD-TC-038648.step1.purchase.json, TD-TC-038648.step2.timeout-reversal.json<br>TC-038649 → TD-TC-038649.step1.purchase.json, TD-TC-038649.step2.timeout-reversal.json<br>TC-038654 → TD-TC-038654.step1.purchase.json, TD-TC-038654.step2.timeout-reversal.json<br>TC-038655 → TD-TC-038655.step1.purchase.json, TD-TC-038655.step2.timeout-reversal.json, TD-TC-038655.step3.timeout-reversal.json<br>TC-038656 → TD-TC-038656.step1.purchase.json, TD-TC-038656.step2.timeout-reversal.json<br>TC-038657 → TD-TC-038657.step1.purchase.json, TD-TC-038657.step2.timeout-reversal.json<br>TC-038658 → TD-TC-038658.step1.purchase.json, TD-TC-038658.step2.timeout-reversal.json<br>TC-038659 → TD-TC-038659.step1.purchase.json, TD-TC-038659.step2.timeout-reversal.json, TD-TC-038659.step3.timeout-reversal.json, TD-TC-038659.step4.timeout-reversal.json<br>TC-038678 → TD-TC-038678.step1.purchase.json, TD-TC-038678.step2.timeout-reversal.json<br>TC-038679 → TD-TC-038679.step1.purchase.json, TD-TC-038679.step2.timeout-reversal.json<br>TC-038683 → TD-TC-038683.step1.purchase.json, TD-TC-038683.step2.timeout-reversal.json<br>TC-038684 → TD-TC-038684.step1.purchase.json, TD-TC-038684.step2.timeout-reversal.json, TD-TC-038684.step3.timeout-reversal.json<br>TC-038685 → TD-TC-038685.step1.purchase.json, TD-TC-038685.step2.timeout-reversal.json<br>TC-038686 → TD-TC-038686.step1.purchase.json, TD-TC-038686.step2.timeout-reversal.json<br>TC-038687 → TD-TC-038687.step1.purchase.json, TD-TC-038687.step2.timeout-reversal.json<br>TC-038688 → TD-TC-038688.step1.purchase.json, TD-TC-038688.step2.timeout-reversal.json, TD-TC-038688.step3.timeout-reversal.json, TD-TC-038688.step4.timeout-reversal.json<br>TC-038715 → TD-TC-038715.step1.purchase.json, TD-TC-038715.step2.timeout-reversal.json<br>TC-038716 → TD-TC-038716.step1.purchase.json, TD-TC-038716.step2.timeout-reversal.json<br>TC-038720 → TD-TC-038720.step1.purchase.json, TD-TC-038720.step2.timeout-reversal.json<br>TC-038721 → TD-TC-038721.step1.purchase.json, TD-TC-038721.step2.timeout-reversal.json, TD-TC-038721.step3.timeout-reversal.json<br>TC-038722 → TD-TC-038722.step1.purchase.json, TD-TC-038722.step2.timeout-reversal.json<br>TC-038723 → TD-TC-038723.step1.purchase.json, TD-TC-038723.step2.timeout-reversal.json<br>TC-038724 → TD-TC-038724.step1.purchase.json, TD-TC-038724.step2.timeout-reversal.json<br>TC-038725 → TD-TC-038725.step1.purchase.json, TD-TC-038725.step2.timeout-reversal.json, TD-TC-038725.step3.timeout-reversal.json, TD-TC-038725.step4.timeout-reversal.json<br>TC-038743 → TD-TC-038743.step1.purchase.json, TD-TC-038743.step2.timeout-reversal.json<br>TC-038744 → TD-TC-038744.step1.purchase.json, TD-TC-038744.step2.timeout-reversal.json<br>TC-038748 → TD-TC-038748.step1.purchase.json, TD-TC-038748.step2.timeout-reversal.json<br>TC-038749 → TD-TC-038749.step1.purchase.json, TD-TC-038749.step2.timeout-reversal.json, TD-TC-038749.step3.timeout-reversal.json<br>TC-038750 → TD-TC-038750.step1.purchase.json, TD-TC-038750.step2.timeout-reversal.json<br>TC-038751 → TD-TC-038751.step1.purchase.json, TD-TC-038751.step2.timeout-reversal.json<br>TC-038752 → TD-TC-038752.step1.purchase.json, TD-TC-038752.step2.timeout-reversal.json<br>TC-038753 → TD-TC-038753.step1.purchase.json, TD-TC-038753.step2.timeout-reversal.json, TD-TC-038753.step3.timeout-reversal.json, TD-TC-038753.step4.timeout-reversal.json<br>TC-038771 → TD-TC-038771.step1.purchase.json, TD-TC-038771.step2.timeout-reversal.json<br>TC-038772 → TD-TC-038772.step1.purchase.json, TD-TC-038772.step2.timeout-reversal.json<br>TC-038776 → TD-TC-038776.step1.purchase.json, TD-TC-038776.step2.timeout-reversal.json<br>TC-038777 → TD-TC-038777.step1.purchase.json, TD-TC-038777.step2.timeout-reversal.json, TD-TC-038777.step3.timeout-reversal.json<br>TC-038778 → TD-TC-038778.step1.purchase.json, TD-TC-038778.step2.timeout-reversal.json<br>TC-038779 → TD-TC-038779.step1.purchase.json, TD-TC-038779.step2.timeout-reversal.json<br>TC-038780 → TD-TC-038780.step1.purchase.json, TD-TC-038780.step2.timeout-reversal.json<br>TC-038781 → TD-TC-038781.step1.purchase.json, TD-TC-038781.step2.timeout-reversal.json, TD-TC-038781.step3.timeout-reversal.json, TD-TC-038781.step4.timeout-reversal.json<br>TC-038799 → TD-TC-038799.step1.purchase.json, TD-TC-038799.step2.timeout-reversal.json<br>TC-038800 → TD-TC-038800.step1.purchase.json, TD-TC-038800.step2.timeout-reversal.json<br>TC-038803 → TD-TC-038803.step1.purchase.json, TD-TC-038803.step2.timeout-reversal.json<br>TC-038804 → TD-TC-038804.step1.purchase.json, TD-TC-038804.step2.timeout-reversal.json, TD-TC-038804.step3.timeout-reversal.json<br>TC-038805 → TD-TC-038805.step1.purchase.json, TD-TC-038805.step2.timeout-reversal.json<br>TC-038806 → TD-TC-038806.step1.purchase.json, TD-TC-038806.step2.timeout-reversal.json<br>TC-038807 → TD-TC-038807.step1.purchase.json, TD-TC-038807.step2.timeout-reversal.json<br>TC-038808 → TD-TC-038808.step1.purchase.json, TD-TC-038808.step2.timeout-reversal.json, TD-TC-038808.step3.timeout-reversal.json, TD-TC-038808.step4.timeout-reversal.json<br>TC-038827 → TD-TC-038827.step1.purchase.json, TD-TC-038827.step2.timeout-reversal.json<br>TC-038828 → TD-TC-038828.step1.purchase.json, TD-TC-038828.step2.timeout-reversal.json<br>TC-038832 → TD-TC-038832.step1.purchase.json, TD-TC-038832.step2.timeout-reversal.json<br>TC-038833 → TD-TC-038833.step1.purchase.json, TD-TC-038833.step2.timeout-reversal.json, TD-TC-038833.step3.timeout-reversal.json<br>TC-038834 → TD-TC-038834.step1.purchase.json, TD-TC-038834.step2.timeout-reversal.json<br>TC-038835 → TD-TC-038835.step1.purchase.json, TD-TC-038835.step2.timeout-reversal.json<br>TC-038836 → TD-TC-038836.step1.purchase.json, TD-TC-038836.step2.timeout-reversal.json<br>TC-038837 → TD-TC-038837.step1.purchase.json, TD-TC-038837.step2.timeout-reversal.json, TD-TC-038837.step3.timeout-reversal.json, TD-TC-038837.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2807 (expiry as YYMM in the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038616** (BR65_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-038616.step1.purchase.json`, `TD-TC-038616.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038616.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560948851587411`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386161`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038616.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560948851587411`**<br>• **Card Discretionary Block Data** = **`0728`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0728` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2807` - the expiry as YYMM (the original's MMYY `0728` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2807 (expiry as YYMM in the follow-on)<br><br>**Check by hand:** step 2, [TD-TC-038616.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038616.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**20 TCs** (Main)<br>TC-038634 → TD-TC-038634.json<br>TC-038665 → TD-TC-038665.json<br>TC-038693 → TD-TC-038693.json<br>TC-038698 → TD-TC-038698.json<br>TC-038700 → TD-TC-038700.json<br>TC-038702 → TD-TC-038702.json<br>TC-038730 → TD-TC-038730.json<br>TC-038758 → TD-TC-038758.json<br>TC-038786 → TD-TC-038786.json<br>TC-038813 → TD-TC-038813.json<br>TC-038842 → TD-TC-038842.json<br>TC-038847 → TD-TC-038847.json<br>TC-038851 → TD-TC-038851.json<br>TC-038854 → TD-TC-038854.json<br>TC-038857 → TD-TC-038857.json<br>TC-038860 → TD-TC-038860.json<br>TC-038863 → TD-TC-038863.json<br>TC-038866 → TD-TC-038866.json<br>TC-038869 → TD-TC-038869.json<br>TC-038909 → TD-TC-038909.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type of the Shazam PINless debit card (not BUYPASS fleet 001)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038634** (BR65_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-038634.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5119335544029462`**<br>• **Card Discretionary Block Data** = **`280220196169515`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386341`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** Card Type of the Shazam PINless debit card (not BUYPASS fleet 001)<br><br>**Check by hand:** step 1, [TD-TC-038634.json line 10](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038634.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**173 TCs** (Main)<br>TC-038604 → TD-TC-038604.json<br>TC-038605 → TD-TC-038605.json<br>TC-038606 → TD-TC-038606.json<br>TC-038607 → TD-TC-038607.json<br>TC-038608 → TD-TC-038608.json<br>TC-038609 → TD-TC-038609.json<br>TC-038610 → TD-TC-038610.json<br>TC-038611 → TD-TC-038611.json<br>TC-038612 → TD-TC-038612.json<br>TC-038613 → TD-TC-038613.json<br>TC-038614 → TD-TC-038614.json<br>TC-038615 → TD-TC-038615.json<br>TC-038618 → TD-TC-038618.json<br>TC-038619 → TD-TC-038619.json<br>TC-038620 → TD-TC-038620.json<br>TC-038628 → TD-TC-038628.json<br>TC-038629 → TD-TC-038629.json<br>TC-038630 → TD-TC-038630.json<br>TC-038631 → TD-TC-038631.json<br>TC-038632 → TD-TC-038632.json<br>TC-038633 → TD-TC-038633.json<br>TC-038635 → TD-TC-038635.json<br>TC-038636 → TD-TC-038636.json<br>TC-038637 → TD-TC-038637.json<br>TC-038638 → TD-TC-038638.json<br>TC-038639 → TD-TC-038639.json<br>TC-038640 → TD-TC-038640.json<br>TC-038641 → TD-TC-038641.json<br>TC-038642 → TD-TC-038642.json<br>TC-038643 → TD-TC-038643.json<br>TC-038644 → TD-TC-038644.json<br>TC-038645 → TD-TC-038645.json<br>TC-038646 → TD-TC-038646.json<br>TC-038647 → TD-TC-038647.json<br>TC-038650 → TD-TC-038650.json<br>TC-038651 → TD-TC-038651.json<br>TC-038652 → TD-TC-038652.json<br>TC-038653 → TD-TC-038653.json<br>TC-038661 → TD-TC-038661.json<br>TC-038662 → TD-TC-038662.json<br>TC-038663 → TD-TC-038663.json<br>TC-038664 → TD-TC-038664.json<br>TC-038666 → TD-TC-038666.json<br>TC-038667 → TD-TC-038667.json<br>TC-038669 → TD-TC-038669.json<br>TC-038670 → TD-TC-038670.json<br>TC-038671 → TD-TC-038671.json<br>TC-038672 → TD-TC-038672.json<br>TC-038674 → TD-TC-038674.json<br>TC-038675 → TD-TC-038675.json<br>TC-038676 → TD-TC-038676.json<br>TC-038677 → TD-TC-038677.json<br>TC-038680 → TD-TC-038680.json<br>TC-038682 → TD-TC-038682.json<br>TC-038690 → TD-TC-038690.json<br>TC-038691 → TD-TC-038691.json<br>TC-038692 → TD-TC-038692.json<br>TC-038695 → TD-TC-038695.json<br>TC-038696 → TD-TC-038696.json<br>TC-038697 → TD-TC-038697.json<br>TC-038699 → TD-TC-038699.json<br>TC-038701 → TD-TC-038701.json<br>TC-038703 → TD-TC-038703.json<br>TC-038704 → TD-TC-038704.json<br>TC-038706 → TD-TC-038706.json<br>TC-038707 → TD-TC-038707.json<br>TC-038708 → TD-TC-038708.json<br>TC-038709 → TD-TC-038709.json<br>TC-038711 → TD-TC-038711.json<br>TC-038712 → TD-TC-038712.json<br>TC-038713 → TD-TC-038713.json<br>TC-038714 → TD-TC-038714.json<br>TC-038717 → TD-TC-038717.json<br>TC-038719 → TD-TC-038719.json<br>TC-038727 → TD-TC-038727.json<br>TC-038728 → TD-TC-038728.json<br>TC-038729 → TD-TC-038729.json<br>TC-038732 → TD-TC-038732.json<br>TC-038734 → TD-TC-038734.json<br>TC-038735 → TD-TC-038735.json<br>TC-038736 → TD-TC-038736.json<br>TC-038737 → TD-TC-038737.json<br>TC-038739 → TD-TC-038739.json<br>TC-038740 → TD-TC-038740.json<br>TC-038741 → TD-TC-038741.json<br>TC-038742 → TD-TC-038742.json<br>TC-038745 → TD-TC-038745.json<br>TC-038747 → TD-TC-038747.json<br>TC-038755 → TD-TC-038755.json<br>TC-038756 → TD-TC-038756.json<br>TC-038757 → TD-TC-038757.json<br>TC-038760 → TD-TC-038760.json<br>TC-038762 → TD-TC-038762.json<br>TC-038763 → TD-TC-038763.json<br>TC-038764 → TD-TC-038764.json<br>TC-038765 → TD-TC-038765.json<br>TC-038767 → TD-TC-038767.json<br>TC-038768 → TD-TC-038768.json<br>TC-038769 → TD-TC-038769.json<br>TC-038770 → TD-TC-038770.json<br>TC-038773 → TD-TC-038773.json<br>TC-038775 → TD-TC-038775.json<br>TC-038783 → TD-TC-038783.json<br>TC-038784 → TD-TC-038784.json<br>TC-038785 → TD-TC-038785.json<br>TC-038788 → TD-TC-038788.json<br>TC-038790 → TD-TC-038790.json<br>TC-038791 → TD-TC-038791.json<br>TC-038792 → TD-TC-038792.json<br>TC-038793 → TD-TC-038793.json<br>TC-038795 → TD-TC-038795.json<br>TC-038796 → TD-TC-038796.json<br>TC-038797 → TD-TC-038797.json<br>TC-038798 → TD-TC-038798.json<br>TC-038801 → TD-TC-038801.json<br>TC-038802 → TD-TC-038802.json<br>TC-038810 → TD-TC-038810.json<br>TC-038811 → TD-TC-038811.json<br>TC-038815 → TD-TC-038815.json<br>TC-038816 → TD-TC-038816.json<br>TC-038818 → TD-TC-038818.json<br>TC-038819 → TD-TC-038819.json<br>TC-038820 → TD-TC-038820.json<br>TC-038821 → TD-TC-038821.json<br>TC-038823 → TD-TC-038823.json<br>TC-038824 → TD-TC-038824.json<br>TC-038825 → TD-TC-038825.json<br>TC-038826 → TD-TC-038826.json<br>TC-038829 → TD-TC-038829.json<br>TC-038831 → TD-TC-038831.json<br>TC-038839 → TD-TC-038839.json<br>TC-038840 → TD-TC-038840.json<br>TC-038841 → TD-TC-038841.json<br>TC-038844 → TD-TC-038844.json<br>TC-038846 → TD-TC-038846.json<br>TC-038848 → TD-TC-038848.json<br>TC-038850 → TD-TC-038850.json<br>TC-038852 → TD-TC-038852.json<br>TC-038855 → TD-TC-038855.json<br>TC-038858 → TD-TC-038858.json<br>TC-038861 → TD-TC-038861.json<br>TC-038864 → TD-TC-038864.json<br>TC-038867 → TD-TC-038867.json<br>TC-038870 → TD-TC-038870.json<br>TC-038871 → TD-TC-038871.json<br>TC-038872 → TD-TC-038872.json<br>TC-038873 → TD-TC-038873.json<br>TC-038874 → TD-TC-038874.json<br>TC-038875 → TD-TC-038875.json<br>TC-038876 → TD-TC-038876.json<br>TC-038877 → TD-TC-038877.json<br>TC-038878 → TD-TC-038878.json<br>TC-038879 → TD-TC-038879.json<br>TC-038880 → TD-TC-038880.json<br>TC-038881 → TD-TC-038881.json<br>TC-038882 → TD-TC-038882.json<br>TC-038883 → TD-TC-038883.json<br>TC-038884 → TD-TC-038884.json<br>TC-038885 → TD-TC-038885.json<br>TC-038886 → TD-TC-038886.json<br>TC-038887 → TD-TC-038887.json<br>TC-038888 → TD-TC-038888.json<br>TC-038889 → TD-TC-038889.json<br>TC-038890 → TD-TC-038890.json<br>TC-038891 → TD-TC-038891.json<br>TC-038892 → TD-TC-038892.json<br>TC-038893 → TD-TC-038893.json<br>TC-038894 → TD-TC-038894.json<br>TC-038895 → TD-TC-038895.json<br>TC-038896 → TD-TC-038896.json<br>TC-038897 → TD-TC-038897.json<br>TC-038898 → TD-TC-038898.json<br>TC-038899 → TD-TC-038899.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Card Type for a Shazam PINless debit card (validator: 020)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038604** (BR65_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038604.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5532461943351874`**<br>• **Card Discretionary Block Data** = **`29012018227999796212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** Card Type for a Shazam PINless debit card (validator: 020)<br><br>**Check by hand:** step 1, [TD-TC-038604.json line 10](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038604.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-038799 → TD-TC-038799.step1.purchase.json, TD-TC-038799.step2.timeout-reversal.json<br>TC-038800 → TD-TC-038800.step1.purchase.json, TD-TC-038800.step2.timeout-reversal.json<br>TC-038804 → TD-TC-038804.step1.purchase.json, TD-TC-038804.step2.timeout-reversal.json, TD-TC-038804.step3.timeout-reversal.json<br>TC-038805 → TD-TC-038805.step1.purchase.json, TD-TC-038805.step2.timeout-reversal.json<br>TC-038813 → TD-TC-038813.json<br>TC-038866 → TD-TC-038866.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038799** (BR65_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-038799.step1.purchase.json`, `TD-TC-038799.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038799.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560939674241609`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`387991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-038799.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560939674241609`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-038799.step1.purchase.json line 27](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038799.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-038617 → TD-TC-038617.step1.purchase.json, TD-TC-038617.step2.timeout-reversal.json<br>TC-038621 → TD-TC-038621.step1.purchase.json, TD-TC-038621.step2.timeout-reversal.json<br>TC-038622 → TD-TC-038622.step1.purchase.json, TD-TC-038622.step2.timeout-reversal.json, TD-TC-038622.step3.timeout-reversal.json<br>TC-038623 → TD-TC-038623.step1.purchase.json, TD-TC-038623.step2.timeout-reversal.json<br>TC-038624 → TD-TC-038624.step1.purchase.json, TD-TC-038624.step2.timeout-reversal.json<br>TC-038625 → TD-TC-038625.step1.purchase.json, TD-TC-038625.step2.timeout-reversal.json<br>TC-038626 → TD-TC-038626.step1.purchase.json, TD-TC-038626.step2.timeout-reversal.json, TD-TC-038626.step3.timeout-reversal.json, TD-TC-038626.step4.timeout-reversal.json<br>TC-038627 → TD-TC-038627.step1.purchase.json, TD-TC-038627.step2.totals.json<br>TC-038648 → TD-TC-038648.step1.purchase.json, TD-TC-038648.step2.timeout-reversal.json<br>TC-038649 → TD-TC-038649.step1.purchase.json, TD-TC-038649.step2.timeout-reversal.json<br>TC-038654 → TD-TC-038654.step1.purchase.json, TD-TC-038654.step2.timeout-reversal.json<br>TC-038655 → TD-TC-038655.step1.purchase.json, TD-TC-038655.step2.timeout-reversal.json, TD-TC-038655.step3.timeout-reversal.json<br>TC-038656 → TD-TC-038656.step1.purchase.json, TD-TC-038656.step2.timeout-reversal.json<br>TC-038657 → TD-TC-038657.step1.purchase.json, TD-TC-038657.step2.timeout-reversal.json<br>TC-038658 → TD-TC-038658.step1.purchase.json, TD-TC-038658.step2.timeout-reversal.json<br>TC-038659 → TD-TC-038659.step1.purchase.json, TD-TC-038659.step2.timeout-reversal.json, TD-TC-038659.step3.timeout-reversal.json, TD-TC-038659.step4.timeout-reversal.json<br>TC-038660 → TD-TC-038660.step1.purchase.json, TD-TC-038660.step2.totals.json<br>TC-038678 → TD-TC-038678.step1.purchase.json, TD-TC-038678.step2.timeout-reversal.json<br>TC-038679 → TD-TC-038679.step1.purchase.json, TD-TC-038679.step2.timeout-reversal.json<br>TC-038683 → TD-TC-038683.step1.purchase.json, TD-TC-038683.step2.timeout-reversal.json<br>TC-038684 → TD-TC-038684.step1.purchase.json, TD-TC-038684.step2.timeout-reversal.json, TD-TC-038684.step3.timeout-reversal.json<br>TC-038685 → TD-TC-038685.step1.purchase.json, TD-TC-038685.step2.timeout-reversal.json<br>TC-038686 → TD-TC-038686.step1.purchase.json, TD-TC-038686.step2.timeout-reversal.json<br>TC-038687 → TD-TC-038687.step1.purchase.json, TD-TC-038687.step2.timeout-reversal.json<br>TC-038688 → TD-TC-038688.step1.purchase.json, TD-TC-038688.step2.timeout-reversal.json, TD-TC-038688.step3.timeout-reversal.json, TD-TC-038688.step4.timeout-reversal.json<br>TC-038689 → TD-TC-038689.step1.purchase.json, TD-TC-038689.step2.totals.json<br>TC-038715 → TD-TC-038715.step1.purchase.json, TD-TC-038715.step2.timeout-reversal.json<br>TC-038716 → TD-TC-038716.step1.purchase.json, TD-TC-038716.step2.timeout-reversal.json<br>TC-038720 → TD-TC-038720.step1.purchase.json, TD-TC-038720.step2.timeout-reversal.json<br>TC-038721 → TD-TC-038721.step1.purchase.json, TD-TC-038721.step2.timeout-reversal.json, TD-TC-038721.step3.timeout-reversal.json<br>TC-038722 → TD-TC-038722.step1.purchase.json, TD-TC-038722.step2.timeout-reversal.json<br>TC-038723 → TD-TC-038723.step1.purchase.json, TD-TC-038723.step2.timeout-reversal.json<br>TC-038724 → TD-TC-038724.step1.purchase.json, TD-TC-038724.step2.timeout-reversal.json<br>TC-038725 → TD-TC-038725.step1.purchase.json, TD-TC-038725.step2.timeout-reversal.json, TD-TC-038725.step3.timeout-reversal.json, TD-TC-038725.step4.timeout-reversal.json<br>TC-038726 → TD-TC-038726.step1.purchase.json, TD-TC-038726.step2.totals.json<br>TC-038827 → TD-TC-038827.step1.purchase.json, TD-TC-038827.step2.timeout-reversal.json<br>TC-038828 → TD-TC-038828.step1.purchase.json, TD-TC-038828.step2.timeout-reversal.json<br>TC-038832 → TD-TC-038832.step1.purchase.json, TD-TC-038832.step2.timeout-reversal.json<br>TC-038833 → TD-TC-038833.step1.purchase.json, TD-TC-038833.step2.timeout-reversal.json, TD-TC-038833.step3.timeout-reversal.json<br>TC-038834 → TD-TC-038834.step1.purchase.json, TD-TC-038834.step2.timeout-reversal.json<br>TC-038835 → TD-TC-038835.step1.purchase.json, TD-TC-038835.step2.timeout-reversal.json<br>TC-038836 → TD-TC-038836.step1.purchase.json, TD-TC-038836.step2.timeout-reversal.json<br>TC-038837 → TD-TC-038837.step1.purchase.json, TD-TC-038837.step2.timeout-reversal.json, TD-TC-038837.step3.timeout-reversal.json, TD-TC-038837.step4.timeout-reversal.json<br>TC-038838 → TD-TC-038838.step1.purchase.json, TD-TC-038838.step2.totals.json<br>TC-038845 → TD-TC-038845.step1.return.json, TD-TC-038845.step2.totals.json<br>TC-038849 → TD-TC-038849.step1.return.json, TD-TC-038849.step2.totals.json<br>TC-038853 → TD-TC-038853.step1.return.json, TD-TC-038853.step2.totals.json<br>TC-038856 → TD-TC-038856.step1.return.json, TD-TC-038856.step2.totals.json<br>TC-038868 → TD-TC-038868.step1.return.json, TD-TC-038868.step2.totals.json<br>TC-038900 → TD-TC-038900.json<br>TC-038901 → TD-TC-038901.json<br>TC-038902 → TD-TC-038902.json<br>TC-038905 → TD-TC-038905.json<br>TC-038906 → TD-TC-038906.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0331' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-038616.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038617** (BR65_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038617.step1.purchase.json`, `TD-TC-038617.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038617.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533427140027392`**<br>• **Card Discretionary Block Data** = **`0331`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038617.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533427140027392`**<br>• **Card Discretionary Block Data** = **`0331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0331' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0331` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-038617.step1.purchase.json line 15](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038617.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-038788 → TD-TC-038788.json<br>TC-038790 → TD-TC-038790.json<br>TC-038791 → TD-TC-038791.json<br>TC-038792 → TD-TC-038792.json<br>TC-038793 → TD-TC-038793.json<br>TC-038795 → TD-TC-038795.json<br>TC-038796 → TD-TC-038796.json<br>TC-038797 → TD-TC-038797.json<br>TC-038798 → TD-TC-038798.json<br>TC-038801 → TD-TC-038801.json<br>TC-038802 → TD-TC-038802.json<br>TC-038803 → TD-TC-038803.step1.purchase.json, TD-TC-038803.step2.timeout-reversal.json<br>TC-038806 → TD-TC-038806.step1.purchase.json, TD-TC-038806.step2.timeout-reversal.json<br>TC-038807 → TD-TC-038807.step1.purchase.json, TD-TC-038807.step2.timeout-reversal.json<br>TC-038808 → TD-TC-038808.step1.purchase.json, TD-TC-038808.step2.timeout-reversal.json, TD-TC-038808.step3.timeout-reversal.json, TD-TC-038808.step4.timeout-reversal.json<br>TC-038809 → TD-TC-038809.step1.purchase.json, TD-TC-038809.step2.totals.json<br>TC-038810 → TD-TC-038810.json<br>TC-038811 → TD-TC-038811.json<br>TC-038815 → TD-TC-038815.json<br>TC-038864 → TD-TC-038864.json<br>TC-038865 → TD-TC-038865.step1.return.json, TD-TC-038865.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560953637785230`**<br>• **Card Discretionary Block Data** = **`0332`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`387881`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-038788.json line 58](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038788.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-038699 → TD-TC-038699.json<br>TC-038701 → TD-TC-038701.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038699** (BR65_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-038699.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5561893669088310`**<br>• **Card Discretionary Block Data** = **`3208`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-038699.json line 23](<../../../../30_11_11_full_run/shazam_pinless_debit/test_data/TD-TC-038699.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-038621 → TD-TC-038621.step1.purchase.json, TD-TC-038621.step2.timeout-reversal.json<br>TC-038622 → TD-TC-038622.step1.purchase.json, TD-TC-038622.step2.timeout-reversal.json, TD-TC-038622.step3.timeout-reversal.json<br>TC-038624 → TD-TC-038624.step1.purchase.json, TD-TC-038624.step2.timeout-reversal.json<br>TC-038625 → TD-TC-038625.step1.purchase.json, TD-TC-038625.step2.timeout-reversal.json<br>TC-038626 → TD-TC-038626.step1.purchase.json, TD-TC-038626.step2.timeout-reversal.json, TD-TC-038626.step3.timeout-reversal.json, TD-TC-038626.step4.timeout-reversal.json<br>TC-038654 → TD-TC-038654.step1.purchase.json, TD-TC-038654.step2.timeout-reversal.json<br>TC-038655 → TD-TC-038655.step1.purchase.json, TD-TC-038655.step2.timeout-reversal.json, TD-TC-038655.step3.timeout-reversal.json<br>TC-038657 → TD-TC-038657.step1.purchase.json, TD-TC-038657.step2.timeout-reversal.json<br>TC-038658 → TD-TC-038658.step1.purchase.json, TD-TC-038658.step2.timeout-reversal.json<br>TC-038659 → TD-TC-038659.step1.purchase.json, TD-TC-038659.step2.timeout-reversal.json, TD-TC-038659.step3.timeout-reversal.json, TD-TC-038659.step4.timeout-reversal.json<br>TC-038683 → TD-TC-038683.step1.purchase.json, TD-TC-038683.step2.timeout-reversal.json<br>TC-038684 → TD-TC-038684.step1.purchase.json, TD-TC-038684.step2.timeout-reversal.json, TD-TC-038684.step3.timeout-reversal.json<br>TC-038686 → TD-TC-038686.step1.purchase.json, TD-TC-038686.step2.timeout-reversal.json<br>TC-038687 → TD-TC-038687.step1.purchase.json, TD-TC-038687.step2.timeout-reversal.json<br>TC-038688 → TD-TC-038688.step1.purchase.json, TD-TC-038688.step2.timeout-reversal.json, TD-TC-038688.step3.timeout-reversal.json, TD-TC-038688.step4.timeout-reversal.json<br>TC-038701 → TD-TC-038701.json<br>TC-038703 → TD-TC-038703.json<br>TC-038720 → TD-TC-038720.step1.purchase.json, TD-TC-038720.step2.timeout-reversal.json<br>TC-038721 → TD-TC-038721.step1.purchase.json, TD-TC-038721.step2.timeout-reversal.json, TD-TC-038721.step3.timeout-reversal.json<br>TC-038723 → TD-TC-038723.step1.purchase.json, TD-TC-038723.step2.timeout-reversal.json<br>TC-038724 → TD-TC-038724.step1.purchase.json, TD-TC-038724.step2.timeout-reversal.json<br>TC-038725 → TD-TC-038725.step1.purchase.json, TD-TC-038725.step2.timeout-reversal.json, TD-TC-038725.step3.timeout-reversal.json, TD-TC-038725.step4.timeout-reversal.json<br>TC-038748 → TD-TC-038748.step1.purchase.json, TD-TC-038748.step2.timeout-reversal.json<br>TC-038749 → TD-TC-038749.step1.purchase.json, TD-TC-038749.step2.timeout-reversal.json, TD-TC-038749.step3.timeout-reversal.json<br>TC-038751 → TD-TC-038751.step1.purchase.json, TD-TC-038751.step2.timeout-reversal.json<br>TC-038752 → TD-TC-038752.step1.purchase.json, TD-TC-038752.step2.timeout-reversal.json<br>TC-038753 → TD-TC-038753.step1.purchase.json, TD-TC-038753.step2.timeout-reversal.json, TD-TC-038753.step3.timeout-reversal.json, TD-TC-038753.step4.timeout-reversal.json<br>TC-038776 → TD-TC-038776.step1.purchase.json, TD-TC-038776.step2.timeout-reversal.json<br>TC-038777 → TD-TC-038777.step1.purchase.json, TD-TC-038777.step2.timeout-reversal.json, TD-TC-038777.step3.timeout-reversal.json<br>TC-038779 → TD-TC-038779.step1.purchase.json, TD-TC-038779.step2.timeout-reversal.json<br>TC-038780 → TD-TC-038780.step1.purchase.json, TD-TC-038780.step2.timeout-reversal.json<br>TC-038781 → TD-TC-038781.step1.purchase.json, TD-TC-038781.step2.timeout-reversal.json, TD-TC-038781.step3.timeout-reversal.json, TD-TC-038781.step4.timeout-reversal.json<br>TC-038803 → TD-TC-038803.step1.purchase.json, TD-TC-038803.step2.timeout-reversal.json<br>TC-038804 → TD-TC-038804.step1.purchase.json, TD-TC-038804.step2.timeout-reversal.json, TD-TC-038804.step3.timeout-reversal.json<br>TC-038806 → TD-TC-038806.step1.purchase.json, TD-TC-038806.step2.timeout-reversal.json<br>TC-038807 → TD-TC-038807.step1.purchase.json, TD-TC-038807.step2.timeout-reversal.json<br>TC-038808 → TD-TC-038808.step1.purchase.json, TD-TC-038808.step2.timeout-reversal.json, TD-TC-038808.step3.timeout-reversal.json, TD-TC-038808.step4.timeout-reversal.json<br>TC-038832 → TD-TC-038832.step1.purchase.json, TD-TC-038832.step2.timeout-reversal.json<br>TC-038833 → TD-TC-038833.step1.purchase.json, TD-TC-038833.step2.timeout-reversal.json, TD-TC-038833.step3.timeout-reversal.json<br>TC-038835 → TD-TC-038835.step1.purchase.json, TD-TC-038835.step2.timeout-reversal.json<br>TC-038836 → TD-TC-038836.step1.purchase.json, TD-TC-038836.step2.timeout-reversal.json<br>TC-038837 → TD-TC-038837.step1.purchase.json, TD-TC-038837.step2.timeout-reversal.json, TD-TC-038837.step3.timeout-reversal.json, TD-TC-038837.step4.timeout-reversal.json<br>TC-038844 → TD-TC-038844.json<br>TC-038845 → TD-TC-038845.step1.return.json, TD-TC-038845.step2.totals.json<br>TC-038846 → TD-TC-038846.json<br>TC-038848 → TD-TC-038848.json<br>TC-038849 → TD-TC-038849.step1.return.json, TD-TC-038849.step2.totals.json<br>TC-038850 → TD-TC-038850.json<br>TC-038852 → TD-TC-038852.json<br>TC-038853 → TD-TC-038853.step1.return.json, TD-TC-038853.step2.totals.json<br>TC-038855 → TD-TC-038855.json<br>TC-038856 → TD-TC-038856.step1.return.json, TD-TC-038856.step2.totals.json<br>TC-038858 → TD-TC-038858.json<br>TC-038859 → TD-TC-038859.step1.return.json, TD-TC-038859.step2.totals.json<br>TC-038861 → TD-TC-038861.json<br>TC-038862 → TD-TC-038862.step1.return.json, TD-TC-038862.step2.totals.json<br>TC-038864 → TD-TC-038864.json<br>TC-038865 → TD-TC-038865.step1.return.json, TD-TC-038865.step2.totals.json<br>TC-038867 → TD-TC-038867.json<br>TC-038868 → TD-TC-038868.step1.return.json, TD-TC-038868.step2.totals.json<br>TC-038886 → TD-TC-038886.json<br>TC-038887 → TD-TC-038887.json<br>TC-038888 → TD-TC-038888.json<br>TC-038889 → TD-TC-038889.json<br>TC-038890 → TD-TC-038890.json<br>TC-038891 → TD-TC-038891.json<br>TC-038892 → TD-TC-038892.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-038699.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038621** (BR65_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-038621.step1.purchase.json`, `TD-TC-038621.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-038621.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5563697082219891`**<br>• **Card Discretionary Block Data** = **`0628`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-038621.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5563697082219891`**<br>• **Card Discretionary Block Data** = **`0628`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386211`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/shazam_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-038605 → TD-TC-038605.json<br>TC-038611 → TD-TC-038611.json<br>TC-038612 → TD-TC-038612.json<br>TC-038618 → TD-TC-038618.json<br>TC-038637 → TD-TC-038637.json<br>TC-038643 → TD-TC-038643.json<br>TC-038644 → TD-TC-038644.json<br>TC-038650 → TD-TC-038650.json<br>TC-038667 → TD-TC-038667.json<br>TC-038674 → TD-TC-038674.json<br>TC-038680 → TD-TC-038680.json<br>TC-038704 → TD-TC-038704.json<br>TC-038711 → TD-TC-038711.json<br>TC-038717 → TD-TC-038717.json<br>TC-038732 → TD-TC-038732.json<br>TC-038739 → TD-TC-038739.json<br>TC-038745 → TD-TC-038745.json<br>TC-038760 → TD-TC-038760.json<br>TC-038767 → TD-TC-038767.json<br>TC-038773 → TD-TC-038773.json<br>TC-038788 → TD-TC-038788.json<br>TC-038795 → TD-TC-038795.json<br>TC-038801 → TD-TC-038801.json<br>TC-038816 → TD-TC-038816.json<br>TC-038823 → TD-TC-038823.json<br>TC-038829 → TD-TC-038829.json<br>TC-038900 → TD-TC-038900.json<br>TC-038901 → TD-TC-038901.json<br>TC-038902 → TD-TC-038902.json<br>TC-038905 → TD-TC-038905.json<br>TC-038906 → TD-TC-038906.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038605** (BR65_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-038605.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532461943351874`**<br>• **Card Discretionary Block Data** = **`29012018227999796212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`386051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/shazam_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-038909 → TD-TC-038909.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038909** (BR65_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-038909.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560948209072694`**<br>• **Card Discretionary Block Data** = **`30032018202207694012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`389091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/shazam_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 034 (I-049/18).**<br><br>Worklist main A8 (30-11): opened TD-TC-038788/038790/038791.json; the rule is about data returned in the response, which a request cannot certify.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3<br><br>**Recorded review:** `e0831c0d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 034 (I-049/18)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/18` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-038788/038790/038791.json; the rule is about data returned in the response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 038 (I-049/22).**<br><br>Worklist main A9 (30-11): opened TD-TC-038788/038790/038791.json; the rule governs response content, not certifiable from the request.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `e2a85a51`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 038 (I-049/22)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/22` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-038788/038790/038791.json; the rule governs response content, not certifiable from the request. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 039 (I-049/26).**<br><br>Worklist main A10 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 039 returned only when request had I-049/26<br><br>**Recorded review:** `922bcd61`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 039 (I-049/26)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 044 (I-049/25).**<br><br>Worklist main A11 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `b12b0c57`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 044 (I-049/25)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/25` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 045 (I-049/27).**<br><br>Worklist main A12 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `4a805b99`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 045 (I-049/27)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 046 (I-049/28).**<br><br>Worklist main A13 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `002b2e4c`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 046 (I-049/28)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/28` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of response Table 047 (I-049/30).**<br><br>Worklist main A14 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request.<br><br>**Action:** Table 047 returned only for Visa with I-049/30<br><br>**Recorded review:** `e79fa8bc`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `response Table 047 (I-049/30)`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C, no I-049/30; card not Visa` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TD-TC-038788/038790/038791.json; response-side rule, cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-038616`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-038616.step1.purchase.json; chip read (T005 051) carries only an MMYY expiry - precedent: D-13 expiry-only card data on chip/stripe tests is NEEDS_SME.<br><br>**Action:** Track 2 equivalent discretionary data for a chip read<br><br>**Recorded review:** `37a77889`; **NEEDS_SME**; confidence `low`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038616** (BR65_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-038616.step1.purchase.json`, `TD-TC-038616.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728 with Table 005 entry mode 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-038616.step1.purchase.json; chip read (T005 051) carries only an MMYY expiry - precedent: D-13 expiry-only card data on chip/stripe tests is NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Track 2 equivalent discretionary data for a chip read

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-038700`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-038700 and its TD; the premise rests on Mail/Phone Reversal being absent from the PINless POS Debit supported list (as quoted in TC-038699 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME.<br><br>**Action:** a negative premise ATL105 states<br><br>**Recorded review:** `f24b620b`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038700** (BR65_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-038700.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on a Shazam PINless POS Debit card expected declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-038700 and its TD; the premise rests on Mail/Phone Reversal being absent from the PINless POS Debit supported list (as quoted in TC-038699 open items) while the validator cites the credit list - whether omission means decline is for BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** a negative premise ATL105 states

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-038699`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-038699 (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME.<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `7909d221`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038699** (BR65_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-038699.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (value null, tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-038699 (Purchase Reversal, support to confirm); several acceptable codes without a stated host setup - precedent C-04: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-038788`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-038788.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point.<br><br>**Action:** expiry format for stored credentials to confirm<br><br>**Recorded review:** `de595812`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038788** (BR65_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-038788.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0332 with T005 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-038788.json; no compendium rule fixes the expiry format for entry mode 10 (ELEM-A-RULE-036 covers manually keyed cards), so it stays an SME point. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-038845`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-038845 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm.<br><br>**Action:** representation of a negative net after a Merchandise Return<br><br>**Recorded review:** `49a9fcdb`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038845** (BR65_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-038845.step1.return.json`, `TD-TC-038845.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 totals`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000 (declared stand-ins)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-038845 step1/step2 and sidecar; the return makes the net amount negative and ATL105 states no sign for totals amounts, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** representation of a negative net after a Merchandise Return

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-038649 → TD-TC-038649.step1.purchase.json, TD-TC-038649.step2.timeout-reversal.json<br>TC-038679 → TD-TC-038679.step1.purchase.json, TD-TC-038679.step2.timeout-reversal.json<br>TC-038716 → TD-TC-038716.step1.purchase.json, TD-TC-038716.step2.timeout-reversal.json<br>TC-038744 → TD-TC-038744.step1.purchase.json, TD-TC-038744.step2.timeout-reversal.json<br>TC-038772 → TD-TC-038772.step1.purchase.json, TD-TC-038772.step2.timeout-reversal.json<br>TC-038800 → TD-TC-038800.step1.purchase.json, TD-TC-038800.step2.timeout-reversal.json<br>TC-038828 → TD-TC-038828.step1.purchase.json, TD-TC-038828.step2.timeout-reversal.json<br>TC-038908 → TD-TC-038908.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038649** (BR65_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038649.step1.purchase.json`, `TD-TC-038649.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-038649.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-038617`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-038617 step1/step2; the different Terminal Identifier is the deliberate negative value of the test and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br><br>**Conclusion:** a different terminal for the negative test<br><br>**Recorded review:** `26cd6951`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/shazam_pinless_debit/Shazam_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038617** (BR65_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-038617.step1.purchase.json`, `TD-TC-038617.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-038617 step1/step2; the different Terminal Identifier is the deliberate negative value of the test and a generated environment value (part D ba_dev_filter C-07), not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a different terminal for the negative test

</td>
</tr>
</tbody>
</table>
